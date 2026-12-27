HarvestIQ — Phase 1 Dashboard

Client: Tunga Valley Areca Growers' Cooperative Society Ltd., Shivamogga

Project: Arecanut Procurement and Tender Analytics

1. Project Overview

HarvestIQ is a data analytics project designed to organize arecanut procurement and tender sales information and support cooperative-level reporting and market analysis.

The Phase 1 project uses twelve monthly client ledger exports covering December 2025 to November 2026.

2. Data Summary

Metric| Reported Count
Raw ledger rows| 3,578
Cleaned supply rows| 3,045
Cleaned tender rows| 466
Total cleaned rows| 3,511
Quarantined rows| 67

Counts are reported in the project documentation and require verification against the reconciliation report.

3. Project Files

File| Description
"app.py"| Streamlit dashboard application
"design.md"| HarvestIQ design and technical specifications
"DECISION_LOG.md"| Confirmed decisions and pending client clarifications
"DATA_QUALITY_NOTE.md"| Data cleaning, validation and quality documentation
"requirements.txt"| Python dependencies

4. Technologies

- Python
- Streamlit
- Pandas
- DuckDB
- Parquet
- Pandera

5. Running the Dashboard Locally

Clone the repository and open the project directory.

Install dependencies:

pip install -r requirements.txt

Run the Streamlit application:

streamlit run app.py

6. Data Privacy

Raw client files contain potentially sensitive information and must not be committed to a public Git repository.

Processed outputs must exclude direct personal identifiers. Coded identifiers must also be protected through appropriate access controls.

7. Current Project Status

Status: Phase 1 documentation updated; data validation and dashboard verification remain pending.

Public APMC data integration and final analytical validation are subject to data availability and verification.

8. Documentation

Refer to the following project documents:

- "Design Document" (design.md)
- "Decision Log" (DECISION_LOG.md)
- "Data Quality Note" (DATA_QUALITY_NOTE.md)

---

HarvestIQ — Phase 1
Tunga Valley Areca Growers' Cooperative Society Ltd.
