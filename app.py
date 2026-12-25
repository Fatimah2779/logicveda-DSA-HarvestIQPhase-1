import streamlit as st
import pandas as pd
import numpy as np
from pathlib import Path

st.set_page_config(page_title="HarvestIQ — Phase 1 Dashboard", layout="wide")

st.title("HarvestIQ — Tunga Valley Areca Growers' Cooperative")
st.caption("Phase 1 Procurement, Tender Margin & Member Drift Dashboard | Zero PII")

# Load cleaned datasets
@st.cache_data
def load_data():
    supply = pd.read_csv("clean_member_supply.csv", parse_dates=["TXN_DATE_STD", "PAY_DATE_STD", "tender_week_start"])
    tenders = pd.read_csv("clean_tender_sales.csv", parse_dates=["TXN_DATE_STD", "PAY_DATE_STD", "tender_week_start"])
    quarantine = pd.read_csv("quarantine_rows.csv")
    recon = pd.read_csv("reconciliation_report.csv")
    
    # Optional APMC market prices file
    apmc_path = Path("apmc_prices.csv")
    apmc = pd.read_csv(apmc_path) if apmc_path.exists() else None
    return supply, tenders, quarantine, recon, apmc

supply_df, tender_df, quarantine_df, recon_df, apmc_df = load_data()

# Sidebar Filters
st.sidebar.header("Filters")
varieties = sorted(supply_df["VARIETY"].dropna().unique().tolist())
selected_varieties = st.sidebar.multiselect("Variety", varieties, default=varieties)

crop_years = sorted(supply_df["crop_year"].dropna().unique().tolist())
selected_crops = st.sidebar.multiselect("Crop Year", crop_years, default=crop_years)

member_statuses = sorted(supply_df["member_status"].dropna().unique().tolist())
selected_status = st.sidebar.multiselect("Member Status", member_statuses, default=member_statuses)

filtered_supply = supply_df[
    supply_df["VARIETY"].isin(selected_varieties) &
    supply_df["crop_year"].isin(selected_crops) &
    supply_df["member_status"].isin(selected_status)
].copy()

# Top KPIs
col1, col2, col3, col4 = st.columns(4)
col1.metric("Valid Supply Rows", f"{len(filtered_supply):,}")
col2.metric("Total Volume (Qtl)", f"{filtered_supply['qty_qtl'].sum():,.2f}")
col3.metric("Avg Rate (₹ / Qtl)", f"{filtered_supply['rate_per_qtl'].mean():,.0f}" if len(filtered_supply) else "N/A")
col4.metric("Avg Days to Pay", f"{filtered_supply['days_to_pay'].mean():.1f} days" if filtered_supply['days_to_pay'].notna().any() else "N/A")

if apmc_df is None:
    st.info(
        "ℹ️ **Public APMC Market Prices (`apmc_prices.csv`) not found yet.** "
        "Showing internal cooperative supply, tender sales, and reconciliation analytics. "
        "Once `apmc_prices.csv` is placed in this folder, market comparison metrics will load automatically."
    )

st.divider()

# Tabs
tab1, tab2, tab3, tab4 = st.tabs([
    "Supply & Pricing",
    "Weekly Tenders & Margin",
    "Drifting Members (≥50% Drop)",
    "Data Quality & Reconciliation"
])

with tab1:
    st.subheader("Monthly Supply Volume (Qtl) & Average Rate (₹/Qtl)")
    if len(filtered_supply):
        filtered_supply["month"] = filtered_supply["TXN_DATE_STD"].dt.to_period("M").astype(str)
        monthly = filtered_supply.groupby("month").agg(
            total_qtl=("qty_qtl", "sum"),
            avg_rate=("rate_per_qtl", "mean"),
            txns=("TXN_NO", "count")
        ).reset_index()
        c1, c2 = st.columns(2)
        with c1:
            st.bar_chart(monthly.set_index("month")["total_qtl"])
        with c2:
            st.line_chart(monthly.set_index("month")["avg_rate"])
        
        st.subheader("Breakdown by Variety & Crop Year")
        by_var = filtered_supply.groupby(["VARIETY", "crop_year"]).agg(
            txns=("TXN_NO", "count"),
            total_qtl=("qty_qtl", "sum"),
            avg_rate_qtl=("rate_per_qtl", "mean"),
            avg_days_to_pay=("days_to_pay", "mean")
        ).reset_index()
        st.dataframe(by_var, use_container_width=True)
    else:
        st.warning("No data matches the selected filters.")

with tab2:
    st.subheader("Weekly Tender Margin (Thursday – Wednesday)")
    wk_supply = supply_df.groupby("tender_week_id").agg(
        supply_qtl=("qty_qtl", "sum"),
        avg_buy_rate=("rate_per_qtl", "mean")
    ).reset_index()
    wk_tender = tender_df.groupby("tender_week_id").agg(
        tender_qtl=("qty_qtl", "sum"),
        avg_sell_rate=("rate_per_qtl", "mean")
    ).reset_index()
    margin_df = pd.merge(wk_supply, wk_tender, on="tender_week_id", how="outer").sort_values("tender_week_id")
    margin_df["margin_per_qtl"] = margin_df["avg_sell_rate"] - margin_df["avg_buy_rate"]
    st.dataframe(margin_df, use_container_width=True)
    st.line_chart(margin_df.set_index("tender_week_id")["margin_per_qtl"].dropna())

with tab3:
    st.subheader("Member Drift Detection (First Half vs Second Half — Codes Only)")
    mem_only = supply_df[supply_df["member_status"] == "MEMBER"].copy()
    if len(mem_only):
        midpoint = mem_only["TXN_DATE_STD"].min() + (mem_only["TXN_DATE_STD"].max() - mem_only["TXN_DATE_STD"].min()) / 2
        mem_only["half"] = np.where(mem_only["TXN_DATE_STD"] <= midpoint, "H1", "H2")
        piv = mem_only.pivot_table(index="member_code", columns="half", values="qty_qtl", aggfunc="sum", fill_value=0).reset_index()
        piv["pct_change"] = np.where(piv["H1"] > 0, ((piv["H2"] - piv["H1"]) / piv["H1"]) * 100, np.nan)
        drifting = piv[(piv["H1"] > 0) & (piv["pct_change"] <= -50)].sort_values("pct_change")
        st.metric("Members with ≥50% Volume Drop", len(drifting))
        st.dataframe(drifting, use_container_width=True)
    else:
        st.info("No confirmed member records available.")

with tab4:
    st.subheader("Monthly Row Reconciliation (12 Ledger Files)")
    st.dataframe(recon_df, use_container_width=True)
    st.subheader(f"Quarantined Rows ({len(quarantine_df)} total)")
    st.dataframe(quarantine_df, use_container_width=True)
