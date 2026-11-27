import streamlit as st
import sqlite3
import pandas as pd
import plotly.express as px


DB_NAME = "security.db"


st.set_page_config(
    page_title="Cloud Security Dashboard",
    page_icon="🛡️",
    layout="wide"
)


def load_alerts():

    connection = sqlite3.connect(DB_NAME)

    query = """
    SELECT *
    FROM alerts
    ORDER BY id DESC
    """

    dataframe = pd.read_sql_query(
        query,
        connection
    )

    connection.close()

    return dataframe


st.title("🛡️ Cloud-Based Security Monitoring Dashboard")

st.markdown(
    "### Python Security Log Monitoring & Threat Detection System"
)


df = load_alerts()


if df.empty:

    st.warning(
        "No security alerts found. "
        "Run the Flask application and detector first."
    )

    st.stop()


# -----------------------------
# Statistics
# -----------------------------

total_alerts = len(df)

critical_alerts = len(
    df[df["severity"] == "CRITICAL"]
)

high_alerts = len(
    df[df["severity"] == "HIGH"]
)

medium_alerts = len(
    df[df["severity"] == "MEDIUM"]
)

unique_ips = df["ip"].nunique()


col1, col2, col3, col4, col5 = st.columns(5)


col1.metric(
    "Total Alerts",
    total_alerts
)

col2.metric(
    "Critical",
    critical_alerts
)

col3.metric(
    "High",
    high_alerts
)

col4.metric(
    "Medium",
    medium_alerts
)

col5.metric(
    "Unique IPs",
    unique_ips
)


st.divider()


# -----------------------------
# Threat Distribution
# -----------------------------

st.subheader("🚨 Threat Distribution")


threat_count = (
    df["threat"]
    .value_counts()
    .reset_index()
)

threat_count.columns = [
    "Threat",
    "Count"
]


fig1 = px.bar(
    threat_count,
    x="Threat",
    y="Count",
    title="Detected Threats"
)

st.plotly_chart(
    fig1,
    use_container_width=True
)


# -----------------------------
# Severity Distribution
# -----------------------------

st.subheader("⚠️ Severity Distribution")


severity_count = (
    df["severity"]
    .value_counts()
    .reset_index()
)

severity_count.columns = [
    "Severity",
    "Count"
]


fig2 = px.pie(
    severity_count,
    names="Severity",
    values="Count",
    title="Alert Severity"
)

st.plotly_chart(
    fig2,
    use_container_width=True
)


# -----------------------------
# IP Analysis
# -----------------------------

st.subheader("🌐 IP Address Analysis")


ip_count = (
    df["ip"]
    .value_counts()
    .reset_index()
)

ip_count.columns = [
    "IP Address",
    "Alerts"
]


fig3 = px.bar(
    ip_count,
    x="IP Address",
    y="Alerts",
    title="Alerts by IP Address"
)

st.plotly_chart(
    fig3,
    use_container_width=True
)


# -----------------------------
# Recent Alerts
# -----------------------------

st.subheader("🔴 Recent Security Alerts")


display_columns = [
    "timestamp",
    "ip",
    "event",
    "threat",
    "severity",
    "risk_score",
    "status"
]


st.dataframe(
    df[display_columns],
    use_container_width=True,
    hide_index=True
)


# -----------------------------
# Filters
# -----------------------------

st.subheader("🔎 Filter Alerts")


severity_filter = st.selectbox(
    "Select Severity",
    [
        "ALL",
        "LOW",
        "MEDIUM",
        "HIGH",
        "CRITICAL"
    ]
)


if severity_filter != "ALL":

    filtered_df = df[
        df["severity"] == severity_filter
    ]

else:

    filtered_df = df


st.dataframe(
    filtered_df,
    use_container_width=True,
    hide_index=True
)


# -----------------------------
# Risk Score
# -----------------------------

st.subheader("📊 Risk Score Analysis")


fig4 = px.histogram(
    df,
    x="risk_score",
    nbins=10,
    title="Risk Score Distribution"
)

st.plotly_chart(
    fig4,
    use_container_width=True
)