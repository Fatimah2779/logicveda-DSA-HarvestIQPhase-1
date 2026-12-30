Data Quality Note — HarvestIQ Phase 1

**Client:** Tunga Valley Areca Growers' Cooperative Society Ltd., Shivamogga  
**Project:** Arecanut Procurement and Tender Analytics  
**Date:** 26 December 2026  
**Status:** Revised Draft — Pending Verification and Client Review

---

## 1. Ledger Data Summary (December 2025 – November 2026)

The project uses twelve monthly CSV ledger exports provided by the client.

| Metric | Reported Count |
|---|---:|
| Total raw rows | 3,578 |
| Cleaned member/non-member supply rows | 3,045 |
| Cleaned tender sale rows | 466 |
| Total cleaned rows | 3,511 |
| Exact duplicate rows quarantined | 48 |
| Test rows quarantined | 19 |
| Total quarantined rows | 67 |

### Row Reconciliation

The reported reconciliation is:

`3,578 raw rows = 3,511 cleaned rows + 67 quarantined rows`

The reported reconciliation status is 100% across all twelve monthly files.

These counts must be checked against the actual CSV outputs and row-level reconciliation report before final client acceptance.

## 2. Cleaning and Standardization Rules Applied

The following rules are documented for the processing workflow:

### 2.1 Privacy and Identifiers

- Direct identifiers such as `PARTY_NAME`, `MOBILE` and `VILLAGE` are excluded from processed analytical outputs.
- Coded identifiers such as `PARTY_CODE` and `MEMBER_NO` are retained for analytical purposes.
- Coded identifiers must be protected through appropriate access controls because they may still be linkable to individuals.
- Raw source files must remain restricted and must not be exposed in public repositories.

**`PARTY_CODE` Audit & Handling (across all 3,578 raw rows, pre-quarantine):**

- **Original `PARTY_CODE` retained:** 3,414 rows (`PARTY_CODE_SOURCE = original`).
- **Missing `PARTY_CODE` recovered via 1-to-1 `MOBILE` mapping:** 134 rows (`recovered_by_mobile`). Verification showed zero conflicts (`PARTY_CODE`s with >1 `MOBILE`: 0; `MOBILE`s with >1 `PARTY_CODE`: 0).
- **Missing both `PARTY_CODE` and `MOBILE`:** 30 rows assigned non-overlapping synthetic codes `F_NEW_###` / `B_NEW_###` (`assigned_new`).
- **Why matching by `PARTY_NAME` was avoided:** 114 of 123 unique names map to multiple `PARTY_CODE`s with different phone numbers (e.g., `F1271` and `F1050`), so name-based grouping would wrongly merge distinct people. (23 `PARTY_CODE`s also show minor name spelling variations.)
- **Free-text check (`REMARKS`):** Only 4 non-identifying labels found across all 12 files (`advance adj`, `chali`, `fungus`, `moisture`).
- **Standalone verification:** Searching the cleaned 12-file outputs against all raw `PARTY_NAME` and `MOBILE` values returned 0 leaked names and 0 leaked phones.
- **Repository-wide PII search (13 files in `main`):** Automated scan against all 123 raw `PARTY_NAME`, 419 `MOBILE`, and 10 `VILLAGE`/`ADDRESS` values found **0 phone numbers** and **0 PII column headers**. Remaining alerts were verified as non-PII false positives: the word `test` (`.gitignore`, `DATA_QUALITY_NOTE.md`, `design.md`, and `test_row` in `quarantine_rows.csv` — 19 rows alongside 48 `exact_duplicate` rows), a 4-letter substring inside `demonstration` (`design.md`, line 405), and values matching the public `MARKET` column (`DECISION_LOG.md`, `design.md`, and `clean_member_supply.csv`).

### 2.2 Quantity Standardization

All quantities are standardized to quintals (Qtl).

| Original Unit | Conversion | Raw Rows Affected (pre-quarantine) |
|---|---|---:|
| Bag | 1 bag = 65 kg = 0.65 Qtl | 698 |
| Kg | 1 kg = 0.01 Qtl | 687 |
| Qtl | 1 Qtl = 1 Qtl | 2,193 |
| **Total** | | **3,578** |

Converted values are rounded to 4 decimal places to remove binary floating-point artifacts (e.g., `1.0010000000000001` → `1.001`). Note: these row counts cover all 3,578 raw rows prior to quarantining the 67 duplicate/test rows reported in Section 1.

### 2.3 Rate Normalization

The documented rate conversion rule is:

- Rates below ₹1,000 are treated as per kg.
- Such rates are multiplied by 100 to convert them to ₹/Qtl.
- Rates of ₹1,000 or above are treated as already quoted per quintal.

The existing Data Quality Note reports that 1,197 rows were rate-corrected and flagged using `rate_corrected_flag = True`.

This count should be verified against the cleaned supply dataset.

### 2.4 Dates and Tender Weeks

- Mixed date formats are standardized to ISO format (`YYYY-MM-DD`).
- Tender weeks run from Thursday to Wednesday.
- Each transaction is assigned to the appropriate tender week.

### 2.5 Crop Year Standardization

Crop year values are standardized into:

- `New`: New / Hosa / Current.
- `Old`: Old / Hale / Previous year.

Original source values should remain traceable.

## 3. Open Assumptions — As Recorded in DECISION_LOG.md

The following points remain open or subject to data availability.

| ID | Open Point | Current Treatment | Status |
|---|---|---|---|
| OP-01 | Blank member numbers | Kept separately as `BLANK_PENDING`, distinct from NM records | Pending client confirmation |
| OP-02 | Missing or unclear quantity, unit or rate | Kept in a separate quarantine list | Pending client confirmation |
| OP-03 | Variety spelling variations | Preserved as recorded in the original ledgers without silent renaming | Pending client confirmation |
| OP-04 | Meaning of Tender Accepted column | No unconfirmed interpretation applied | Pending clarification |
| OP-05 | Missing historical weekly tender reports | Analysis restricted to the twelve monthly ledger files provided | Historical data unavailable |

No unresolved business rule should be presented as a confirmed client decision.

## 4. Public APMC Market Data Availability

### 4.1 Sources Attempted

The existing retrieval note records the following attempts on 25 December 2026.

**CEDA Agri Market Data**
- Source: `agmarknet.ceda.ashoka.edu.in`
- The retrieval attempt returned "No Data Available" for the required arecanut observations for Karnataka/Shivamogga over December 2025–November 2026.

**Agmarknet**
- Source: `agmarknet.gov.in`
- The existing note records that retrieval was unavailable or failed during the attempt.

**data.gov.in**
- Dataset: Variety-wise Daily Market Prices Data of Commodity.
- The existing note reports 1,447 Shimoga records found.
- Download required account login and SMS OTP verification, which could not be completed during the retrieval attempt.

The 1,447 records must not be treated as successfully downloaded or loaded into the analytical dataset without verification.

### 4.2 Impact on Analysis

- The cleaned cooperative ledger dataset remains the primary source for procurement and tender analysis.
- Public market comparisons depend on obtaining and validating the required APMC observations.
- Missing APMC prices must not be invented or silently imputed.
- Missing market dates must be explicitly documented.
- Comparisons requiring unavailable market observations must be marked as `no market data`.

### 4.3 APMC Data Integration

The existing project note reports that `app.py` is configured to load `apmc_prices.csv` from the repository root when available.

This integration should be verified by testing the dashboard with a valid APMC dataset.

Until verified market observations are available, APMC-dependent calculations must remain unavailable.

## 5. Data Quality Validation Checks

The following checks are required for the analytical dataset.

| Check | Validation Requirement |
|---|---|
| Row reconciliation | Raw rows must equal cleaned rows plus quarantined rows |
| Schema validation | Required columns must be present |
| Date validation | Dates must be successfully parsed and standardized |
| Quantity validation | Quantities must use valid units and positive values |
| Rate validation | Rates must be positive and follow documented normalization rules |
| Duplicate validation | Exact duplicates must be identified and documented |
| Test record validation | Test rows must be separated from valid transactions |
| Variety validation | Original variety names must be preserved until approved mappings exist |
| APMC validation | One record per market, variety and date; minimum price must not exceed modal price, and modal price must not exceed maximum price |
| Privacy validation | Direct identifiers must not appear in processed analytical outputs |
| Reproducibility | Repeated processing of identical inputs should produce consistent outputs |

## 6. Known Limitations

1. Public APMC data for the complete required period has not yet been successfully downloaded and validated.
2. Historical weekly tender reports beyond the twelve monthly ledger files are unavailable.
3. Blank member numbers remain subject to client clarification.
4. Records with missing or unclear quantity, unit or rate require separate handling.
5. Variety spelling standardization remains pending client confirmation.
6. The meaning of the Tender Accepted column remains unconfirmed.
7. Coded member and party identifiers are retained and require appropriate privacy controls.

## 7. Recommended Next Actions

1. Verify all reported row counts against the actual reconciliation report.
2. Verify the 1,197 rate-corrected rows against the cleaned dataset.
3. Confirm that all five open points match the Decision Log.
4. Review access controls for raw files and coded identifiers.
5. Continue efforts to obtain usable public APMC data.
6. Test APMC integration in the dashboard.
7. Document any remaining data limitations in the final Findings Report.

## 8. Overall Data Quality Status

The current project documentation reports that the twelve monthly ledger files have been processed and that all 3,578 reported source rows have been accounted for.

However, final acceptance remains dependent on verification of the row counts, cleaning outputs, privacy controls and dashboard calculations.

Public APMC data retrieval remains incomplete, and the related market comparisons must not be represented as completed until verified data is available.

**Overall Status:** Revised documentation — pending verification and client review.

**Client Approval:** Pending.
