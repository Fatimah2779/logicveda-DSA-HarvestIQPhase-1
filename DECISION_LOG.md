# Decision Log — HarvestIQ Release 1.0
**Client:** Tunga Valley Areca Growers' Cooperative Society Ltd., Shivamogga  
**Last Updated:** 25 December 2026

## Confirmed Decisions (Agreed with Shwetha Hegde — 24 Dec 2026)
| ID | Topic | Decision | Status |
| :--- | :--- | :--- | :--- |
| D-01 | Saraku & Gorabalu comparison | Include both types. Compare only where APMC has at least **10 days** of prices in the month; otherwise mark `"no market data"`. | Confirmed |
| D-02 | Chali classification | Treat **Chali** as **Rashi**. | Confirmed |
| D-03 | Advance-only rows (no supply) | Set aside with reason `"advance only"`. | Confirmed |
| D-04 | Data scope | Use **only** the 12 monthly ledger files provided and public APMC prices (Agmarknet / CEDA). Nothing beyond this. | Confirmed |

## Open Points (Separate Tracking List — Pending Client Decision)
| ID | Open Point | Temporary Handling Until Decided | Status |
| :--- | :--- | :--- | :--- |
| OP-01 | Blank member numbers | Kept in a separate list (`quarantine_rows`) distinct from `NM`. | Pending |
| OP-02 | Missing or unclear quantity, unit, or rate | Kept in a separate list (`quarantine_rows`) until confirmed. | Pending |
| OP-03 | Variety spelling variations (e.g., Rashi/Rasi, Bette/Betta) | Used strictly as spelled in the ledgers without silent renaming. | Pending |
| OP-04 | Tender "Accepted" column & missing historical tender sheets | Working strictly with the 12 ledger files provided. | Pending |
