# HarvestIQ Release 1.0 — Design Document

**Client:** Tunga Valley Areca Growers' Cooperative Society Ltd., Shivamogga  
**Project:** Arecanut Procurement and Tender Analytics  
**Version:** 1.1 — Revised Draft for Client Approval  
**Date:** 27 December 2026

**Status:** First Data-Processing Slice Approved — Remaining Scope Pending

**Standard Quantity Unit (BRD):** Qtl (Quintal = 100 kg)

**Other Units Found in Monthly Files:** Kg (`QTY / 100` → Qtl; 687 rows), Bag (`QTY * 0.65` → Qtl, since 1 Bag = 65 kg; 698 rows). Rows already in Qtl: 2,193. Total raw rows checked: 3,578. All converted values rounded to 4 decimal places.

---

## 1. Project Overview

HarvestIQ Release 1.0 is designed to analyse arecanut procurement and tender sales data from Tunga Valley Areca Growers' Cooperative Society Ltd.

The project aims to provide reliable information about:

- Member and non-member procurement.
- Arecanut varieties and grades.
- Tender sales and selling prices.
- Member payment periods.
- Public APMC market price comparisons.
- Changes in member supply.
- Data quality and transaction reconciliation.

The analysis uses the twelve monthly ledger files provided by the client, covering December 2025 to November 2026, and public APMC market data for Shivamogga and Sagar.

No additional historical tender records will be assumed or invented.

## 2. Data Sources

The project uses the following data sources:

### 2.1 Client Data
- Twelve monthly ledger files provided by Tunga Valley Areca Growers' Cooperative Society Ltd.
- Coverage: December 2025 to November 2026.
- Original files will be preserved without manual modification.
- Each source row will be tracked using its original filename and row number.

### 2.2 Public APMC Market Data
- **Primary source:** Government of India Agmarknet (https://agmarknet.gov.in/).
- **Additional access:** Variety-wise Daily Market Prices dataset available through data.gov.in.
- Required markets: Shivamogga and Sagar.
- Required information: Daily modal prices and arrivals for arecanut.
- Required period: 1 December 2025 to the latest available date within the project period.

The team will record the source, download date, market, commodity, selected filters, date range, and original downloaded filename.

Public market data will not be manually edited. Missing dates or unavailable records will be documented rather than estimated or fabricated.

## 3. Data Processing and Flow

The proposed processing flow is:

1. Load the twelve original monthly ledger files.
2. Record the source filename and original row number.
3. Validate required columns and data types.
4. Identify duplicates, test records and invalid transactions.
5. Standardize dates, quantities, units and rates.
6. Separate advance adjustments from supply rates.
7. Apply confirmed client decisions.
8. Keep unresolved records in separate quarantine categories.
9. Generate cleaned analytical tables.
10. Generate reconciliation reports and data quality summaries.
11. Use the verified analytical data for dashboard reporting.

### Data flow

Raw monthly files → Validation → Cleaning → Row reconciliation → Analytical tables → Dashboard and reports.

### 3.1 Technology Stack

The project will use the following technologies as specified in the BRD:

- Python 3.11 or later for data processing.
- DuckDB for analytical data storage and querying.
- Parquet for storing processed data.
- Polars or pandas for data manipulation.
- Pandera or Great Expectations for data validation.
- Streamlit for the dashboard.
- Docker for environment consistency.
- GitHub Actions for automated testing and validation.

The final implementation will follow the agreed project requirements.

### 3.2 Reproducibility and Development Practices

- The complete pipeline should rebuild the analytical outputs using one documented command.
- Processing must use the original client files as received and public market data as downloaded.
- Original raw files must never be manually modified.
- All corrections must be implemented through documented code rules with reasons.
- The pipeline must be tested by running it twice on a clean environment and checking that the outputs and row counts are consistent.
- Code changes will be maintained in the project GitHub repository and submitted through reviewed pull requests.
- Automated tests must run for every pull request.

## 4. Row Accounting and Reconciliation

Every original source row must be accounted for exactly once.

Each source row should contain:

- Source filename.
- Source row number.
- Row hash.
- Final processing status.
- Correction details, if applicable.
- Quarantine reason, if applicable.

Each row must have one of the following statuses:

| Status | Description |
|---|---|
| Loaded | Accepted without correction |
| Corrected and loaded | Accepted after a documented correction |
| Quarantined | Excluded from the main analytical tables with a recorded reason |

The reconciliation formula is:

`Raw Rows = Loaded Rows + Corrected-and-Loaded Rows + Quarantined Rows`

A corrected row must not be counted as an additional row.

The current Data Quality Note reports 3,578 raw rows, 3,511 cleaned rows and 67 quarantined rows. These figures must be verified against the row-level reconciliation output before final acceptance.

Exact duplicate records and test records will be set aside with their original source details and documented reasons. They will remain traceable through the row reconciliation process and will not be silently deleted.

## 5. Proposed Analytical Tables

The following tables describe the proposed logical data design. They should not be interpreted as confirmation that every table has already been implemented.

| Table | Purpose | Record Level |
|---|---|---|
| dim_member | Stores coded member and non-member information | One row per member code or pending identity |
| dim_variety | Stores original variety names and grades | One row per variety/grade combination |
| dim_calendar | Stores dates, months and tender weeks | One row per calendar date |
| fact_member_supply | Stores member and non-member supply transactions | One row per supply transaction |
| fact_tender_sales | Stores tender sale transactions | One row per tender sale |
| fact_apmc_prices | Stores public market prices and arrivals | One row per market, variety and date |
| quarantine_rows | Stores excluded or pending records | One row per quarantined source record |
| row_reconciliation | Tracks every source row and its final status | One row per source record |
| dim_buyer | Stores coded buyer information without exposing personal details | One row per buyer code |
| dim_branch | Stores coded branch information | One row per branch code |

### 5.1 How the Tables Are Built

**dim_buyer**

Created using available buyer identifiers from the source records. Buyer information will be represented using codes, and direct personal details will not be included in analytical outputs.

**dim_member**

Created using available coded member identifiers. NM records are kept separate from blank member numbers.

**dim_variety**

Stores the original ledger variety spelling and grade. Approved classifications are maintained separately so original information is not lost.

**dim_calendar**

Generated for the reporting period. Each date is assigned to its corresponding month and Thursday–Wednesday tender week.

**fact_member_supply**

Created from records classified as member or non-member supply transactions after validation.

**fact_tender_sales**

Created from records classified as tender sales after validation.

**fact_apmc_prices**

Created from verified public market price and arrivals observations. Each record includes market, date, variety and source details.

**quarantine_rows**

Stores records excluded from main analytical tables, along with their source information and reason.

**row_reconciliation**

Connects the original input records to their final processing status and makes sure that every row is accounted for.

### 5.2 Relationships

- Tender sales records link to the buyer table using coded buyer identifiers, where available.
- Member supply records link to the member, variety and calendar tables.
- Tender sales link to the variety and calendar tables.
- APMC records link to the calendar and variety information.
- All source transactions retain their original source-row identifiers for traceability.
- Member supply records will link to the branch table only where a reliable branch identifier is available in the source data. Missing or unclear branch identifiers will be documented and handled separately.

## 6. Data Cleaning and Business Rules

| Item | Business Rule |
|---|---|
| Bag conversion | 1 bag = 65 kg = 0.65 quintal |
| Kilogram conversion | 100 kg = 1 quintal |
| Quantity standardization | Convert quantities to quintals |
| Rate conversion | Rate below ₹1,000 is treated as per kg and multiplied by 100; otherwise it is treated as per quintal |
| Effective member rate | Calculate using the amount before any advance adjustment is deducted, divided by quantity in quintals. All rate comparisons must use this pre-advance-adjustment rate. |
| Advance-only records | Set aside any lot with an advance but no corresponding supply transaction, using the reason `advance only`. |
| Chali | Treat Chali as Rashi. |
| Saraku and Gorabalu | Compare APMC prices only when at least 10 days of price observations are available for the respective variety in that month. Otherwise, mark the comparison as `no market data`. |
| Insufficient APMC data | Mark as `no market data` |
| Blank member numbers | Keep separate from NM records pending client confirmation |
| Missing or unclear quantity, unit or rate | Keep in a separate quarantine list |
| Variety spelling differences | Preserve original ledger names until client confirmation |

No member rate comparison will be calculated using an amount after advance deduction.

**Old Crop 8% Price Adjustment — Processing Steps**

1. Check whether a published Old crop price is available.
2. If available, use the published Old crop price as the reference.
3. If unavailable, identify the reference price to be used and obtain client confirmation.
4. Calculate the adjusted price using:

   Adjusted Price = Reference Price × (1 ± 0.08)

5. The client must confirm whether 8% should be added or deducted and which reference price should be used.
6. Record the reference price, adjustment percentage, direction and calculated result for traceability.

**Pending Assumption:** The calculation direction and reference-price basis are not yet confirmed. Do not apply the adjustment until written client confirmation is received.

## 7. Measures and Calculations

All measures must be defined once and reused consistently.

| Measure | Calculation |
|---|---|
| Quantity in quintals | Bag × 0.65; Kg ÷ 100; Qtl × 1 |
| Normalized rate | Rate × 100 if rate is below 1,000; otherwise unchanged |
| Effective member rate | Amount before advance adjustment ÷ quantity in quintals |
| Member rate vs market | Compare the effective member purchase rate with the Shivamogga APMC modal price for the same arecanut type on the same day. |
| Tender price vs APMC | Compare the tender sale price with the APMC modal price for the same arecanut type during the same tender week. |
| Tender margin | Tender sale rate − average effective member rate for the same type in the previous four weeks |
| Days to pay | Payment date − supply date |
| Member supply reduction | Identify coded members whose total supply in the second six-month period is 50% or less of their total supply in the first six-month period. |
| Member supply by branch | Calculate total supply by coded member and branch over the reporting year |

**Proposed comparison period assumption:**

- First period: December 2025 to May 2026.
- Second period: June 2026 to November 2026.
- Compare the total supply of each coded member across these two equal six-month periods.
- Identify members whose second-period supply is 50% or less of their first-period supply.

**Status:** Until written confirmation is received, the member supply reduction measure will remain pending and will not be finalised.

Tender weeks run from Thursday to Wednesday.

The tender margin must use the average effective member rate for the same type in the previous four weeks. If the required historical data is unavailable, the measure must be marked unavailable rather than calculated using a different formula.


## 8. Data Quality Checks

The following checks will be applied during every pipeline run:

1. **Row reconciliation:** Confirm that every raw row has exactly one final status: Loaded, Corrected and loaded, or Quarantined.
2. **Schema validation:** Check every required column for its presence, expected data type and valid values on every run. If a required check fails, stop processing and display a clear error message.
3. **Date validation:** Identify invalid or unparseable dates and record affected rows.
4. **Quantity validation:** Check positive quantities and valid units. Verify all quantity conversions to quintals.
5. **Rate validation:** Check positive rates and apply only documented rate conversions.
6. **Duplicate validation:** Identify exact duplicate records, set them aside and list them with their source details and reason.
7. **Test record validation:** Identify test records, set them aside and list them with their source details and reason.
8. **Transaction validation:** Distinguish supply transactions, tender sales and advance-only records.
9. **APMC validation:** Check duplicate market/date/variety records and verify minimum, modal and maximum price relationships.
10. **Missing market days:** List missing days separately for each market and variety. Do not silently fill missing values.
11. **Privacy validation:** Ensure direct personal details such as names and mobile numbers do not appear in analytical outputs.
12. **Repeatability:** Repeated processing of the same inputs should produce consistent row counts and analytical results.
13. **Source file protection:** Ensure original client files are never manually modified or committed to the GitHub repository.
14. **Automated testing:** Run tests for every validation rule and analytical measure whenever changes are submitted through a pull request.

## 9. Public Market Data Collection

### 9.1 Required Data
The project requires daily wholesale modal prices and arrivals for arecanut from the following markets:
- Shivamogga APMC
- Sagar APMC

The required period is 1 December 2025 to 30 November 2026, subject to the latest data available from the official source.

### 9.2 Data Source
The required public market data will be obtained from:
- Agmarknet (Government of India): https://agmarknet.gov.in/
- data.gov.in – Variety-wise Daily Market Prices dataset.

### 9.3 Data Collection and Tracking
For every downloaded dataset, the team will record:
- Source website and dataset details.
- Download date.
- Market and commodity selected.
- Date range and filters used.
- Original downloaded filename.

### 9.4 Missing or Unavailable Data
- Public market data will not be manually edited or fabricated.
- Missing dates and unavailable market records will be documented.
- Comparisons will only be performed when verified market data is available for the required market, date, and arecanut type.
- If sufficient verified data is unavailable, the corresponding comparison will be marked as unavailable, with the reason documented.
- Original downloaded public market data will also be preserved without manual modification. Any cleaning or transformation will be performed through documented processing rules.

### 9.5 Data Validation
Downloaded data will be checked for:
- Valid market names.
- Correct commodity and variety.
- Valid dates.
- Available modal prices and arrivals.
- Duplicate records and missing values.

All data collection limitations will be included in the Data Quality Note.

## 10. Client Decisions and Open Assumptions

### 10.1 Confirmed Decisions

**D-01 — Project Scope**

Use the twelve monthly ledger files and public APMC data for Shivamogga and Sagar only.

**D-02 — Saraku and Gorabalu**

Include both varieties in comparisons only where at least ten days of APMC prices are available in the month. Otherwise, mark as `no market data`.

**D-03 — Chali**

Treat Chali as Rashi.

**D-04 — Advance-only Records**

Set aside advance records without a supply transaction using the reason `advance only`.

**D-05 — Rate Comparison Before Advance Adjustment**

Calculate the effective member rate using the amount before any advance is deducted. All rate comparisons must use this pre-advance-adjustment rate.

### 10.2 Open Points

**OP-01 — Blank Member Numbers**

Assumption: Keep blank member numbers in a separate list, distinct from NM records, until the client confirms the treatment.

**OP-02 — Missing or Unclear Quantity, Unit or Rate**

Assumption: Keep affected records in a separate quarantine list and exclude them from the main analytical tables until clarified.

**OP-03 — Variety Spelling Differences**

Assumption: Preserve original ledger names without silent renaming until the client confirms the mapping.

**OP-04 — Meaning of Tender "Accepted" Column**

The meaning of the Accepted column in the tender report format remains unconfirmed. Its interpretation will not be treated as a confirmed business rule.

**OP-05 — Missing Historical Weekly Tender Reports**

Assumption: Use only the twelve monthly ledger files provided by the client. Do not invent missing weekly tender reports or historical records.

**OP-06 — Member Supply Reduction Comparison Period**

**Proposed Assumption:** Compare each coded member's total supply during December 2025 to May 2026 with June 2026 to November 2026.

**Reason:** The available dataset covers twelve months. Comparing two equal six-month periods provides a consistent basis for identifying members whose supply has fallen by 50% or more.

**Status:** Proposed Assumption / Pending Client Confirmation.

**OP-07 — Old Crop 8% Price Adjustment**

**Processing Assumption:**
1. Use the published Old crop price wherever available.
2. If unavailable, identify the reference price and obtain client confirmation.
3. Calculate the adjusted price using:

   Adjusted Price = Reference Price × (1 ± 0.08)

4. Record the reference price, adjustment percentage, direction and calculated result.
5. Do not apply the adjustment until the client confirms the reference-price basis and whether 8% should be added or deducted.

**Status:** Pending Client Confirmation.

## 11. Risks and Mitigation

| Risk | Possible Impact | Mitigation |
|---|---|---|
| Public APMC data unavailable | Market comparison cannot be completed | Document missing data and mark affected measures unavailable |
| Blank member numbers | Incorrect member identification | Keep separate from NM records |
| Missing or unclear transaction values | Incorrect quantities and rates | Quarantine affected records |
| Variety spelling inconsistencies | Incorrect grouping and comparison | Preserve original names until confirmation |
| Unclear Accepted column | Incorrect tender interpretation | Record as an open point |
| Missing historical tender reports | Incomplete weekly analysis | Use only available source records |
| Personal information in raw ledgers | Privacy exposure | Restrict raw files and remove direct identifiers from analytical outputs |
| Incorrect unit or rate conversion | Incorrect financial measures | Apply documented rules and verify sample calculations |
| Incomplete row reconciliation | Missing or double-counted transactions | Enforce source-row-level reconciliation |

## 12. Deliverables and Acceptance Criteria

### Planned Deliverables

1. Cleaned and traceable analytical tables.
2. Row reconciliation report.
3. Data Quality Note.
4. Streamlit dashboard.
5. Findings report of no more than six pages.
6. Documented processing and calculation rules.
7. Pipeline run logs for all twelve monthly files.
8. Documented release notes and tagged source code.
9. Dashboard access details and a project demonstration video.

### Acceptance Criteria

- Every source row is accounted for.
- Corrections and quarantine reasons are documented.
- Quantity and rate conversions follow the BRD.
- Tender margin matches a manual calculation for a test case.
- Member supply reductions can be traced to coded records.
- No direct farmer names or mobile numbers appear in analytical outputs.
- The dashboard and reports can be reproduced from the documented inputs.
- The pipeline can rebuild all outputs using one documented command.
- The pipeline produces consistent results when run twice in a clean environment.
- Member supply can be analysed by coded member and branch over the reporting year.
- Original raw client files are excluded from version control.
- All twelve monthly files have corresponding processing and reconciliation results.
- Raw client files must remain outside the GitHub repository and must be handled securely.
- The project must include automated tests for the required validation rules and analytical calculations.

## 13. Approval and Build Boundary

**Current Status:** The first agreed data-processing slice has been approved by the client.

The team is authorized to proceed only with the first approved data-processing slice. Work beyond this approved slice must remain paused until further written client approval is received.

**Submitted Date:** 26 December 2026
**Client Approval:** First agreed data-processing slice approved by Shwetha Hegde.
**Approval Date:** 27 December 2026

**Pending Client Confirmations:**
- OP-06: Member supply reduction comparison period.
- OP-07: Old Crop 8% adjustment reference-price basis and calculation direction.
