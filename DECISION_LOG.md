# Decision Log — HarvestIQ Release 1.0
**Client:** Tunga Valley Areca Growers' Cooperative Society Ltd., Shivamogga  
**Last Updated:** 25 December 2026

## 1. Confirmed Scope & Decisions (Shwetha Hegde — 24–25 Dec 2026)
| ID | Topic | Confirmed Decision | Status |
| :--- | :--- | :--- | :--- |
| D-01 | Data sources & scope | Use **only** the 12 monthly ledger files provided and public APMC prices for Shivamogga and Sagar (CEDA / Agmarknet). Nothing beyond these. | Confirmed |
| D-02 | Saraku & Gorabalu | Include both types. Compare **only** where APMC has at least **10 days** of prices in the month; otherwise mark `"no market data"`. | Confirmed |
| D-03 | Chali classification | Treat **Chali** as **Rashi**. | Confirmed |
| D-04 | Advance-only rows | Set aside any advance with no supply transaction, with reason `"advance only"`. | Confirmed |

## 2. Open Points (Tracked as Separate Assumptions — Pending Final Client Decision)
| ID | Open Point | Assumption Recorded (Per Client Reply on 24 Dec 2026) | Status |
| :--- | :--- | :--- | :--- |
| OP-01 | Blank member numbers | **Assumption:** Until decided, keep these rows in a separate quarantine list, distinct from non-member (`NM`) records. | Open / Pending |
| OP-02 | Missing or unclear qty, unit, or rate | **Assumption:** Until decided, keep these rows in a separate quarantine list and do not load them into main analytics tables. | Open / Pending |
| OP-03 | Variety spelling variations (Rashi/Rasi, Bette/Betta, etc.) | **Assumption:** Until decided, use the variety names strictly as they appear in the ledgers with no silent renaming. | Open / Pending |
| OP-04 | Tender "Accepted" column & missing historical tender sheets | **Assumption:** Until decided, work strictly with the 12 monthly ledger files provided and do not invent or assume missing tender history. | Open / Pending |
