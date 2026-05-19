import streamlit as st
import pandas as pd
import plotly.express as px

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="YATRAPATHA: Temple Crowd Management Dashboard",
    layout="wide"
)

# ---------------- TITLE ----------------
st.title("🛕 YATRAPATHA: Temple Crowd Management Dashboard")

# ---------------- LOAD DATA ----------------
@st.cache_data
def load_data():
    return pd.read_csv("ai_output.csv")

try:
    df = load_data()
except Exception as e:
    st.error(f"Error loading CSV: {e}")
    st.stop()

# ---------------- SIDEBAR FILTERS ----------------
st.sidebar.header("🔍 Filters")

temple_filter = st.sidebar.multiselect(
    "Select Temple",
    df["temple"].unique(),
    default=df["temple"].unique()
)

risk_filter = st.sidebar.multiselect(
    "Select Risk Level",
    df["risk"].unique(),
    default=df["risk"].unique()
)

filtered_df = df[
    (df["temple"].isin(temple_filter)) &
    (df["risk"].isin(risk_filter))
]

# ---------------- ALERT SECTION ----------------
st.subheader("🚨 High & Critical Risk Alerts")

alerts = filtered_df[filtered_df["risk"].isin(["High", "Critical"])]

if not alerts.empty:
    for _, row in alerts.iterrows():

        st.markdown(f"""
### 🚨 {row['temple']} - {row['slot']}

- **👥 People:** {row['total_people']}  
- **🏛 Capacity:** {row['capacity']}  
- **⚠ Risk Level:** {row['risk']}  

**🤖 AI Crowd Control Plan:**
{row['ai_suggestion']}
""")
        st.divider()

else:
    st.success("✅ No High or Critical Risk detected")

# ---------------- METRICS ----------------
col1, col2, col3 = st.columns(3)

col1.metric("Total Records", len(filtered_df))
col2.metric("Total People", int(filtered_df["total_people"].sum()))
col3.metric("Critical Cases", len(filtered_df[filtered_df["risk"] == "Critical"]))

# ---------------- GRAPH 1 ----------------
st.subheader("📊 Temple vs Total Crowd")

temple_data = filtered_df.groupby("temple")["total_people"].sum().reset_index()

fig1 = px.bar(
    temple_data,
    x="temple",
    y="total_people",
    color="temple"
)

st.plotly_chart(fig1, use_container_width=True)

# ---------------- GRAPH 2 ----------------
st.subheader("📊 Temple + Slot Crowd Distribution")

slot_data = filtered_df.groupby(["temple", "slot"])["total_people"].sum().reset_index()

fig2 = px.bar(
    slot_data,
    x="temple",
    y="total_people",
    color="slot",
    barmode="group"
)

st.plotly_chart(fig2, use_container_width=True)

# ---------------- TABLE ----------------
st.subheader("📋 Detailed Data View")

clean_df = filtered_df.drop(columns=["ai_suggestion","alert"], errors="ignore")

st.dataframe(clean_df, use_container_width=True)