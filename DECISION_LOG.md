Decision Log — HarvestIQ Release 1.0

Client: Tunga Valley Areca Growers' Cooperative Society Ltd., Shivamogga  
Project: Arecanut Procurement and Tender Analytics  
Last Updated: 27 December 2026



1.Confirmed Scope and Decisions

The following decisions are based on written responses from Shwetha Hegde, Chief Executive, on 24 December 2026.

| ID | Topic | Confirmed Decision | Status |
|---|---|---|---|
| D-01 | Data sources and scope | Use only the twelve monthly ledger files provided and public APMC prices for Shivamogga and Sagar from Agmarknet and data.gov.in. No additional data sources or records will be assumed. | Confirmed |
| D-02 | Saraku and Gorabalu | Include both types in APMC comparisons only when at least 10 days of prices are available in the month. Otherwise, mark as "no market data". | Confirmed |
| D-03 | Chali classification | Treat Chali as Rashi. | Confirmed |
| D-04 | Advance-only records | Set aside advances without a supply transaction with the reason "advance only". | Confirmed |



2.Open Points and Assumptions

The following points remain open. The assumptions below are recorded for Release 1.0 until the client provides a final decision.

OP-01 — Blank Member Numbers

Question:How should records with blank member numbers be handled?

**Assumption:** Keep records with blank member numbers separate from records marked as NM (non-member). Do not treat blank member numbers as NM. Their final treatment in the analytical tables remains pending client confirmation.

Status:Open / Pending Client Confirmation

OP-02 — Missing or Unclear Quantity, Unit or Rate

Question:How should records with missing or unclear quantity, unit or rate be handled?

Assumption:Keep affected records in a separate quarantine list and exclude them from the main analytical tables until clarified.

Status:Open / Pending Client Confirmation

OP-03 — Variety Spelling Variations

Question:Should spelling variations such as Rashi/Rasi and Bette/Betta be standardized?

Assumption:Preserve original variety names exactly as they appear in the ledgers. Do not silently rename or merge spelling variations until the client confirms the mapping.

Status:Open / Pending Client Confirmation

OP-04 — Meaning of the Tender "Accepted" Column

Question:What does the "Accepted" column in the tender report format represent?

Assumption:The meaning of this column is not yet confirmed. Do not interpret it as the final accepted selling price or use it as a confirmed measure without clarification.

Status:Open / Pending Client Confirmation

OP-05 — Missing Historical Weekly Tender Reports

Question:Can additional historical weekly tender reports be provided?

Client Response:No additional weekly historical tender sheets are available.

Assumption:Work strictly with the twelve monthly ledger files provided. Do not invent missing weekly tender reports or historical tender records.

Status:Closed — Client confirmed no additional historical weekly tender reports are available.

**OP-06 — Member Supply Reduction Comparison Period**

**Question:** What comparison period should be used to identify members whose supply has fallen by 50% or more?

**Assumption:** Do not finalise the member supply reduction calculation until the client confirms the comparison period.

**Status:** Open / Pending Client Confirmation

**OP-07 — Old Crop 8% Price Adjustment**

**Question:** How should the 8% adjustment for Old crop be calculated, and in which direction should it be applied?

**Assumption:** Apply the 8% adjustment only after the client confirms the calculation method and direction. Until then, do not apply this adjustment.

**Status:** Open / Pending Client Confirmation


3.Scope Restrictions

1. Use only the twelve monthly client ledger files and the agreed public APMC data sources.
2. Do not invent missing transactions, prices or historical tender reports.
3. Preserve original ledger values wherever a mapping has not been approved.
4. Keep unresolved records separate from the main analytical tables.
5. Document all assumptions and their impact on the analysis.
6. Do not proceed beyond the first agreed data-processing slice until written client approval is received.


4.Change History

| Date | Change | Reason |
| 24 December 2026 | Recorded confirmed client decisions D-01 to D-04 and open assumptions OP-01 to OP-05. | Written client clarification |
| 26 December 2026 | Separated the Tender "Accepted" column and missing historical weekly tender reports into OP-04 and OP-05. | Each open point must have its own section, as requested by the client |
| 27 December 2026 | Added OP-06 and OP-07 and aligned OP-01 with the design document. | Improved consistency and documented pending clarifications. |


5.Approval Status

Current Status:Open points documented; final client confirmation pending.

Client:Shwetha Hegde  
Role:Chief Executive, Tunga Valley Areca Growers' Cooperative Society Ltd.

Approval Date:Pending

