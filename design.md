# HarvestIQ Release 1.0 — Design Document
**Client:** Tunga Valley Areca Growers' Cooperative Society Ltd., Shivamogga  
**Project:** Arecanut Procurement and Tender Analytics  
**Document Version:** 1.0 (Draft for Client Approval)  
**Date:** December 25, 2026  

---

## 1. Data flow
- **Input files:** Twelve monthly client ledger exports (`TVAG_arecanut_Dec25_Nov26.zip`, CSV format, Dec 2025 – Nov 2026, unedited as received) plus public daily wholesale market prices and arrivals for Arecanut at **Shivamogga** and **Sagar** APMCs downloaded from **CEDA Agri Market Data** (`agmarknet.ceda.ashoka.edu.in`) as the primary source, supplemented by `agmarknet.gov.in` only for any missing recent weeks.
- **Cleaning steps:** Schema and column validation via `pandera` (halting on critical failures); quarantining exact duplicates, test rows, and invalid records with explicit reasons; PII removal/pseudonymization (`PARTY_NAME` and `MOBILE` stripped outside raw storage, replaced by member/buyer codes); unit standardization to **Quintals** (`1 Bag = 65 kg`, `Kg -> Qtl`); rate normalization (rate `< 1,000` treated as per kg and multiplied by `100`, otherwise per quintal); separating advance adjustments before calculating member rates; mapping `Chali` to `Rashi`; and tagging missing APMC trading days without silent filling.
- **Output tables:** Processed **Parquet** files queried through **DuckDB** clean SQL views and dimensional/fact tables (`dim_member`, `dim_variety`, `dim_calendar`, `fact_member_supply`, `fact_tender_sales`, `fact_apmc_prices`, and `quarantine_rows`) serving the **Streamlit** board dashboard, Data Quality Note, and Findings Report.

*One-command rebuild:* All steps run deterministically via a single reproducible command (`python -m src.run_pipeline` / Docker container) with raw files excluded from Git version control.

---

## 2. Tables (DuckDB Schema)

| Table Name | Type | Description | Key Columns |
| :--- | :--- | :--- | :--- |
| `dim_member` | Dimension | Coded member and non-member entities (no PII). | `member_code`, `is_member` (`M` / `NM` / `BLANK_PENDING`) |
| `dim_variety` | Dimension | Arecanut types and standardized mapping per client rules. | `variety_raw`, `variety_group` (`Chali -> Rashi`), `grade_raw`, `crop_year` (`New` / `Old`) |
| `dim_calendar` | Dimension | Daily calendar for Dec 2025 – Nov 2026 with cooperative tender weeks. | `date`, `month`, `tender_week_id` (Thu–Wed), `is_trading_day` |
| `fact_member_supply` | Fact | Validated member/non-member procurement transactions. | `txn_no`, `txn_date`, `member_code`, `variety_group`, `crop_year`, `qty_qtl`, `rate_per_qtl_pre_adv`, `advance_adj`, `days_to_pay`, `branch` |
| `fact_tender_sales` | Fact | Weekly tender sales transactions. | `txn_no`, `tender_date`, `tender_week_id`, `variety_group`, `crop_year`, `qty_qtl`, `sale_rate_per_qtl`, `buyer_code` |
| `fact_apmc_prices` | Fact | Daily public market prices & arrivals (Shivamogga & Sagar). | `date`, `market_name`, `variety_apmc`, `min_price_qtl`, `modal_price_qtl`, `max_price_qtl`, `arrivals_qtl`, `source_name`, `download_date` |
| `quarantine_rows` | Audit | Rows excluded or held pending clarification with reason codes. | `source_file`, `txn_no`, `row_hash`, `quarantine_reason` (e.g., `duplicate`, `test_row`, `advance_only`, `blank_member_pending`) |

---

## 3. Measures (Defined Once in SQL)

| Measure | Definition / Formula | BRD Rule |
| :--- | :--- | :--- |
| **Quantity (Quintals)** | `Bag * 0.65`, `Kg / 100`, `Qtl * 1` | Rule 1 |
| **Rate per Quintal (Normalized)** | If `rate < 1,000` then `rate * 100`, else `rate` | Rule 2 |
| **Effective Member Rate** | `(Total Amount Before Advance Adjustment) / qty_qtl` | Rule 4 |
| **Benchmark APMC Price** | Shivamogga APMC daily modal price for same type & crop year. For **Old crop**, use published `"old"` price where available, else `modal_price * 1.08`. Compare only if APMC has **≥ 10 days** of prices in that month; else `"no market data"`. | Rule 3 & Dec 24 Client Reply |
| **Member Gain / Loss vs. Market** | `Effective Member Rate - Benchmark APMC Price` (per quintal & total) | R12 |
| **Tender Price vs. APMC** | Weekly tender sale price compared against Shivamogga APMC average modal price in the same **Thursday–Wednesday** tender week. | Rule 6 / R13 |
| **Tender Margin** | `Tender Sale Rate - Avg(Effective Member Rate for same type in prior 4 weeks)` | R16 |
| **Days to Pay** | `Payment Date - Supply Date` (in days) | R14 |
| **At-Risk / Drifting Members** | Coded members whose annual supply dropped by **≥ 50%** compared to baseline period. | R18 |

---

## 4. Checks (Validation Rules via `pandera` & SQL Reconciliation)

1. **Row Reconciliation:** For every monthly file, `Raw Rows = Loaded Valid Rows + Loaded With Stated Correction + Quarantined Rows`. Any mismatch halts the pipeline.
2. **Schema & Type Checks:** Mandatory columns present, dates parsed cleanly across multiple formats, numeric values positive (`qty_qtl > 0`, `rate > 0`).
3. **Duplicates & Test Rows:** Exact duplicates and test entries flagged, set aside into `quarantine_rows`, and listed in the Data Quality Note.
4. **Public Market Data Checks:** One row per market/variety/day; `min_price <= modal_price <= max_price`; missing market days explicitly listed (never silently imputed).
5. **Privacy (PII) Check:** Automated assertion verifying zero raw `PARTY_NAME` or `MOBILE` values exist in Parquet outputs, DuckDB tables, logs, or Streamlit exports.
6. **Non-Functional Targets:** Dashboard loads in **< 5 seconds** on a standard laptop; responsive layout for both projector and mobile screens; pipeline run twice on a clean machine yields identical row counts and tables.

---

## 5. Assumptions & Client Clarifications (Decision Log — 24 Dec 2026)

Based on written responses from **Shwetha Hegde** (Chief Executive) on 24 December 2026:
1. **Saraku & Gorabalu:** Included in APMC comparison **only** where APMC has at least **10 days** of prices in the month; otherwise marked `"no market data"`.
2. **Chali:** Treated as **Rashi**.
3. **Advance-only rows (no supply):** Set aside in `quarantine_rows` with reason `"advance only"`.
4. **Blank member numbers & missing/unclear qty/unit/rate (Pending Decision):** Kept in a separate quarantine list until client decides.
5. **Variety spelling variations (Pending Decision):** Kept as they appear in the ledgers until client confirms standardization mapping.
6. **Tender "Accepted" column & missing historical tender sheets (Pending Decision):** Working strictly with the 12 monthly ledger files provided.

---

## 6. Approval Sign-off
- **Status:** Submitted for client approval — *Build paused beyond first data slice until written OK is received.*
- **Submitted Date:** `[Insert Date Sent]`
- **Approved By:** Shwetha Hegde (Chief Executive, Tunga Valley Areca Growers' Cooperative Society Ltd.)
- **Approval Date:** `[Pending]`
