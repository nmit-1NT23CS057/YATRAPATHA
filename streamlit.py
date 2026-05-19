import streamlit as st
import pandas as pd

# Page config
st.set_page_config(page_title="Temple Crowd Management", layout="wide")

st.title("🛕 Temple Crowd Management Dashboard")

# Load data
df = pd.read_csv("ai_output.csv")

# Sidebar filters
st.sidebar.header("🔍 Filters")

temple_filter = st.sidebar.multiselect(
    "Select Temple",
    options=df["temple"].unique(),
    default=df["temple"].unique()
)

risk_filter = st.sidebar.multiselect(
    "Select Risk Level",
    options=df["risk"].unique(),
    default=df["risk"].unique()
)

# Apply filters
filtered_df = df[
    (df["temple"].isin(temple_filter)) &
    (df["risk"].isin(risk_filter))
]

# 🚨 Alerts Section
st.subheader("🚨 Critical & High Risk Alerts")

alerts_df = filtered_df[filtered_df["risk"].isin(["High", "Critical"])]

if not alerts_df.empty:
    for _, row in alerts_df.iterrows():
        st.error(f"""
        🚨 {row['temple']} - {row['slot']}  
        Crowd: {row['total_people']} / Capacity: {row['capacity']}  
        Risk: {row['risk']}  

        👉 {row['ai_suggestion']}
        """)
else:
    st.success("✅ No high-risk crowd currently")

# 📊 Summary Metrics
st.subheader("📊 Overview")

col1, col2, col3 = st.columns(3)

col1.metric("Total Entries", len(filtered_df))
col2.metric("Total People", int(filtered_df["total_people"].sum()))
col3.metric("Critical Cases", len(filtered_df[filtered_df["risk"] == "Critical"]))

# 📈 Crowd Visualization
st.subheader("📈 Crowd Distribution")

chart_data = filtered_df.groupby("temple")["total_people"].sum()
st.bar_chart(chart_data)

# 📋 Data Table
st.subheader("📋 Detailed Data")

def highlight_risk(val):
    if val == "Critical":
        return "background-color: red; color: white"
    elif val == "High":
        return "background-color: orange"
    elif val == "Medium":
        return "background-color: yellow"
    else:
        return ""

styled_df = filtered_df.style.applymap(highlight_risk, subset=["risk"])

st.dataframe(styled_df, use_container_width=True)

# 🧠 AI Suggestions Section
st.subheader("🤖 AI Crowd Routing Suggestions")

for _, row in filtered_df.iterrows():
    if row["risk"] in ["Medium", "High", "Critical"]:
        with st.expander(f"{row['temple']} - {row['slot']} ({row['risk']})"):
            st.write(row["ai_suggestion"])