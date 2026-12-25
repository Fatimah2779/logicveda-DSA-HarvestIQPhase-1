# HarvestIQ — Phase 1 Dashboard

- **Data:** 12 monthly files (3,578 raw rows → 3,511 clean, 67 quarantined). Zero PII.
- **Dashboard:** `app.py` (Streamlit).
- **Docs:** See `DATA_QUALITY_NOTE.md` for cleaning rules and APMC market data status.

## Run Locally
pip install -r requirements.txt
python -m streamlit run app.py
