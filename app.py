import streamlit as st

st.title("Threat Intelligence Dashboard")

st.metric("Total Alerts", 12)
st.metric("High Risk Alerts", 4)

st.success("System Running")

import streamlit as st

from collector.collector import collect_data
from detector.detector import detect
from reports.report_generator import export_report

st.set_page_config(
    page_title="Dark Web Monitoring Dashboard",
    layout="wide"
)

st.title("Dark Web Monitoring & Threat Intelligence System")

data = collect_data()

alerts = detect(data)

export_report(alerts)

total_alerts = len(alerts)

high_risk = len([
    a for a in alerts
    if a["severity"] == "High"
])

medium_risk = len([
    a for a in alerts
    if a["severity"] == "Medium"
])

col1, col2, col3 = st.columns(3)

col1.metric(
    "Total Alerts",
    total_alerts
)

col2.metric(
    "High Risk",
    high_risk
)

col3.metric(
    "Medium Risk",
    medium_risk
)

st.subheader("Detected Alerts")

st.dataframe(alerts)

st.success("Monitoring Active")
