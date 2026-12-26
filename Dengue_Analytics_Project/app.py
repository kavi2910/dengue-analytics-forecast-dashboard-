import streamlit as st
import pandas as pd
import plotly.express as px
from src.pipeline import load_and_clean, make_forecast, evaluate_model

st.set_page_config(page_title="Dengue Analytics & Forecast Dashboard", layout="wide")
st.title("Dengue Analytics & Forecast Dashboard")
st.caption("Learning project using synthetic sample data only — not for medical or public-health decisions.")

data_path = "data/dengue_monthly_sample.csv"
try:
    raw, clean, audit = load_and_clean(data_path)
except Exception as e:
    st.error(f"Could not load data: {e}")
    st.stop()

st.sidebar.header("Dashboard filters")
districts = sorted(clean["district"].unique().tolist())
selected = st.sidebar.selectbox("Select district", districts)
view = clean[clean["district"] == selected].copy()

c1, c2, c3, c4 = st.columns(4)
c1.metric("Clean records", f"{len(clean):,}")
c2.metric("Districts", len(districts))
c3.metric("Total sample cases", f"{int(clean['cases'].sum()):,}")
c4.metric("Selected district cases", f"{int(view['cases'].sum()):,}")

st.subheader(f"Monthly reported sample cases — {selected}")
fig = px.line(view, x="month", y="cases", markers=True, title="Monthly cases (synthetic sample)")
st.plotly_chart(fig, use_container_width=True)

left, right = st.columns(2)
with left:
    st.subheader("District comparison")
    totals = clean.groupby("district", as_index=False)["cases"].sum().sort_values("cases", ascending=False)
    st.plotly_chart(px.bar(totals, x="district", y="cases", title="Total sample cases by district"), use_container_width=True)
with right:
    st.subheader("Data quality audit")
    audit_df = pd.DataFrame({"Check": list(audit.keys()), "Result": list(audit.values())})
    st.dataframe(audit_df, use_container_width=True, hide_index=True)

st.subheader("Next-month forecast (learning demonstration)")
st.write("A simple lag-feature Random Forest model is trained on earlier months and tested on later months. Forecasts are illustrative.")
try:
    metrics = evaluate_model(clean, selected)
    forecast = make_forecast(clean, selected)
    m1, m2, m3 = st.columns(3)
    m1.metric("Test RMSE", f"{metrics['rmse']:.2f}")
    m2.metric("Test MAPE", f"{metrics['mape']:.2f}%")
    m3.metric("Next month estimate", f"{forecast:,} cases")
except ValueError as e:
    st.warning(str(e))

with st.expander("View cleaned dataset"):
    st.dataframe(clean, use_container_width=True, hide_index=True)
with st.expander("View raw data"):
    st.dataframe(raw, use_container_width=True, hide_index=True)

st.info("Important: the dataset is synthetic and generated for learning. Real disease forecasting needs verified official data, sufficient history, careful validation, and public-health expert review.")
