**Decision Log** — HarvestIQ Release 1.0

**Client**: Tunga Valley Areca Growers' Cooperative Society Ltd., Shivamogga  
**Project**: Arecanut Procurement and Tender Analytics  
**Last Updated**: 1 January 2027



## 1. Confirmed Scope and Decisions

D-01 to D-04 are based on written client responses received on 24 December 2026. D-05 was confirmed through the subsequent client clarification received on 27 December 2026.

| ID | Topic | Confirmed Decision | Status |
|---|---|---|---|
| D-01 | Data sources and scope | Use only the twelve monthly ledger files provided and public APMC prices for Shivamogga and Sagar from Agmarknet and data.gov.in. No additional data sources or records will be assumed. | Confirmed |
| D-02 | Saraku and Gorabalu | Include both types in APMC comparisons only when at least 10 days of prices are available in the month. Otherwise, mark as "no market data". | Confirmed |
| D-03 | Chali classification | Treat Chali as Rashi. | Confirmed |
| D-04 | Advance-only records | Set aside advances without a supply transaction with the reason "advance only". | Confirmed |
| D-05 | Rate comparison before advance adjustment | Calculate and compare effective member rates before deducting any advance. | Confirmed |


## 2. Open Points and Assumptions

The following points remain open. The assumptions below are recorded for Release 1.0 until the client provides a final decision.

**OP-01 — Blank Member Numbers**

**Question**: How should records with blank member numbers be handled?

**Assumption:** Keep records with blank member numbers separate from records marked as NM (non-member). Do not treat blank member numbers as NM. Their final treatment in the analytical tables remains pending client confirmation.

**Status**: Open / Pending Client Confirmation

**OP-02 — Missing or Unclear Quantity, Unit or Rate**

**Question**: How should records with missing or unclear quantity, unit or rate be handled?

**Assumption**: Keep affected records in a separate quarantine list and exclude them from the main analytical tables until clarified.

**Status**: Open / Pending Client Confirmation

**OP-03 — Variety Spelling Variations**

**Question**: Should spelling variations such as Rashi/Rasi and Bette/Betta be standardized?

**Assumption**: Preserve original variety names exactly as they appear in the ledgers. Do not silently rename or merge spelling variations until the client confirms the mapping.

**Status**: Open / Pending Client Confirmation

**OP-04 — Meaning of the Tender "Accepted" Column**

**Question**: What does the "Accepted" column in the tender report format represent?

**Assumption**: The meaning of this column is not yet confirmed. Do not interpret it as the final accepted selling price or use it as a confirmed measure without clarification.

**Status**: Open / Pending Client Confirmation

**OP-05 — Missing Historical Weekly Tender Reports**

**Question**: Can additional historical weekly tender reports be provided?

**Client Response**: No additional weekly historical tender sheets are available.

**Assumption**: Work strictly with the twelve monthly ledger files provided. Do not invent missing weekly tender reports or historical tender records.

**Status**: Closed — Client confirmed no additional historical weekly tender reports are available.

**OP-06 — Member Supply Reduction Comparison Period**

**Proposed Assumption:** Compare each coded member's total supply during December 2025 to May 2026 with June 2026 to November 2026.

**Reason:** The available dataset covers twelve months. Comparing two equal six-month periods provides a consistent basis for identifying a 50% or greater reduction.

**Status:** Proposed Assumption / Pending Client Confirmation.

**OP-07 — Old Crop 8% Price Adjustment**

**Processing Assumption:**
1. Use the published Old crop price wherever available.
2. If unavailable, identify the applicable reference price and obtain client confirmation.
3. Calculate the adjusted price using:

   Adjusted Price = Reference Price × (1 ± 0.08)
4. Record the reference price, adjustment percentage, calculation direction and adjusted result.
5. Do not apply the 8% adjustment until the client confirms the reference-price basis and whether the adjustment should be added or deducted.

**Status:** Pending Client Confirmation.


## 3. Scope Restrictions

1. Use only the twelve monthly client ledger files and the agreed public APMC data sources.
2. Do not invent missing transactions, prices or historical tender reports.
3. Preserve original ledger values wherever a mapping has not been approved.
4. Keep unresolved records separate from the main analytical tables.
5. Document all assumptions and their impact on the analysis.
6. Proceed only with the first client-approved data-processing slice. Do not begin work beyond this slice until further written client approval is received.

## 4. Change History

| Date | Change | Reason |
|---|---|---|
| 24 December 2026 | Recorded confirmed client decisions D-01 to D-04 and open assumptions OP-01 to OP-05. | Written client clarification |
| 26 December 2026 | Separated the Tender "Accepted" column and missing historical weekly tender reports into OP-04 and OP-05. | Each open point must have its own section, as requested by the client |
| 27 December 2026 | Documented the pre-advance rate comparison rule, proposed six-month supply comparison periods, and Old crop adjustment steps. | Incorporated client review feedback. |
| 27 December 2026 | Recorded client approval for the first agreed data-processing slice. | Client approval received from Shwetha Hegde. |
| 31 December 2026 | Recorded the client decision to retain non-member records separately and exclude them from member averages and APMC comparisons. | Client clarification from Shwetha Hegde. |


## 5. Approval Status

**Current Status**: The first agreed data-processing slice has been approved by the client. OP-06 and OP-07 remain pending client confirmation. Work beyond the approved first slice is not yet authorized.

**Client**: Shwetha Hegde  
**Role**: Chief Executive, Tunga Valley Areca Growers' Cooperative Society Ltd.

**Approval Date**: 27 December 2026 (First data-processing slice)


## Decision: Non-Member Records (31 December 2026)

**Client clarification:** Shwetha Hegde confirmed that non-member records must not be dropped from reports.

**Final decision:**
- Retain non-member records in the reports.
- Display non-member records separately.
- Do not mix non-member figures with member figures.
- Exclude non-members from member average calculations.
- Exclude non-member records from APMC comparisons.

**Reason:** To allow the board to see both member and non-member figures separately without affecting member averages or APMC comparisons.

**Status:** Approved by client.


## Proposed Release Schedule and AGM Statements

**Date:** 1 January 2027

**Status:** Proposed planning assumptions.

### Release 1.0 Schedule

The following individual delivery dates are estimated from the overall Week 4 period (11–21 January 2027):

| Deliverable | Proposed Date |
|---|---|
| Streamlit dashboard development | 15 January 2027 |
| Dashboard testing and validation | 18 January 2027 |
| Data quality and row reconciliation report | 19 January 2027 |
| Findings report (maximum 6 pages) | 20 January 2027 |
| Final release packaging, documentation and demo video | 21 January 2027 |

These dates are team planning assumptions because the detailed Week 4 task schedule is inaccessible.

### AGM Member Statements — Next Release

- AGM member-wise statements are excluded from Release 1.0.
- Proposed additional effort: 7 person-days.
- The 7 person-days include APMC data availability checks and matching, member-wise calculations, statement generation and validation.
- Proposed start date: 22 January 2027.
- Missing APMC averages will be displayed as "No market data available".
- Member supply and society rates will remain visible when APMC data is unavailable.

**Status:** Acknowledged by client; pending board consideration



