# Data Quality Note — HarvestIQ Phase 1
**Client:** Tunga Valley Areca Growers' Cooperative Society Ltd., Shivamogga  
**Date:** 25 December 2026  

## 1. Ledger Data Summary (Dec 2025 – Nov 2026)
- **Source files processed:** 12 monthly CSV files (`TVAG_areca_2025_12.csv` to `TVAG_areca_2026_11.csv`).
- **Total raw rows:** 3,578
- **Valid cleaned rows:** 3,511 (3,045 member/non-member supply rows + 466 tender sale rows).
- **Quarantined rows:** 67 (48 exact duplicates + 19 test rows).
- **Reconciliation status:** 100% reconciled across all 12 files (`raw = clean + quarantined`).

## 2. Cleaning & Standardization Rules Applied
- **Zero PII:** `PARTY_NAME`, `MOBILE`, and `VILLAGE` were stripped from all processed outputs. Only coded identifiers (`PARTY_CODE`, `MEMBER_NO`) are retained.
- **Units normalized to Quintals (Qtl):** `Bag = 65 kg = 0.65 Qtl`, `Kg = 0.01 Qtl`, `Qtl = 1.0 Qtl`.
- **Rate normalization:** 1,197 rows with `RATE < 1,000` (quoted per kg) were multiplied by 100 to convert to ₹/Qtl and flagged with `rate_corrected_flag = True`.
- **Dates & Tender Weeks:** Mixed date formats standardized to ISO `YYYY-MM-DD`; weekly tender buckets assigned Thursday–Wednesday.
- **Crop Year:** Standardized into `New` (`New`/`Hosa`/`Current`) and `Old` (`Old`/`Hale`/`Previous year`).

## 3. Open Assumptions (Per `DECISION_LOG.md`)
- **OP-01 (Blank `MEMBER_NO`):** Kept distinct as `BLANK_PENDING`, separate from non-member (`NM`) records.
- **OP-03 (Variety spellings):** Preserved as recorded in the ledgers without silent renaming pending final sign-off.

## 4. Public APMC Market Data Availability (CEDA / Agmarknet / data.gov.in)
- **Attempted sources (25 Dec 2026):**
  - `agmarknet.ceda.ashoka.edu.in`: Returned *"No Data Available"* for Arecanut (Karnataka / Shivamogga, Dec 2025 – Nov 2026).
  - `agmarknet.gov.in`: Unavailable / failed to return data during retrieval attempt.
  - `data.gov.in`: Dataset *Variety-wise Daily Market Prices Data of Commodity* (1,447 Shimoga records found), but file download requires account login and SMS OTP verification that could not be completed outside India.
- **Impact:** The dashboard (`app.py`) runs completely on the cleaned 12-month cooperative dataset and is pre-wired to automatically load `apmc_prices.csv` once placed in the repository root.
