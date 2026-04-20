import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots

st.set_page_config(page_title="Shopping Trends Dashboard", page_icon="🛍️", layout="wide")

# Custom CSS
st.markdown("""
<style>
    .metric-card {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 20px;
        border-radius: 12px;
        color: white;
        text-align: center;
    }
    .stMetric > div {
        background-color: #f8f9fa;
        border-radius: 10px;
        padding: 15px;
        border-left: 4px solid #667eea;
    }
    h1 { color: #2d3748; }
    .sidebar .sidebar-content { background: #f7fafc; }
</style>
""", unsafe_allow_html=True)

@st.cache_data
def load_data():
    df = pd.read_excel("shopping_trends.xlsx", sheet_name="shopping_trends")
    return df

df = load_data()

# Sidebar Filters
st.sidebar.title("🔍 Filters")
st.sidebar.markdown("---")

gender_filter = st.sidebar.multiselect("Gender", options=df["Gender"].unique(), default=df["Gender"].unique())
season_filter = st.sidebar.multiselect("Season", options=df["Season"].unique(), default=df["Season"].unique())
category_filter = st.sidebar.multiselect("Category", options=df["Category"].unique(), default=df["Category"].unique())
age_group_filter = st.sidebar.multiselect("Age Group", options=df["Age Group"].unique(), default=df["Age Group"].unique())
subscription_filter = st.sidebar.multiselect("Subscription", options=df["Subscription Status"].unique(), default=df["Subscription Status"].unique())

filtered_df = df[
    df["Gender"].isin(gender_filter) &
    df["Season"].isin(season_filter) &
    df["Category"].isin(category_filter) &
    df["Age Group"].isin(age_group_filter) &
    df["Subscription Status"].isin(subscription_filter)
]

# Title
st.title("🛍️ Shopping Trends Analytics Dashboard")
st.markdown("*Interactive insights from 3,900 customer transactions*")
st.markdown("---")

# KPI Cards
col1, col2, col3, col4 = st.columns(4)
with col1:
    st.metric("👥 Total Customers", f"{len(filtered_df):,}", delta=f"{len(filtered_df) - len(df)} vs total")
with col2:
    st.metric("💰 Total Revenue", f"${filtered_df['Purchase_Amount'].sum():,.0f}")
with col3:
    st.metric("🛒 Avg Purchase", f"${filtered_df['Purchase_Amount'].mean():.2f}")
with col4:
    st.metric("⭐ Avg Rating", f"{filtered_df['Rating'].mean():.2f} / 5.0")

st.markdown("---")

# Row 1: Category + Gender
col1, col2 = st.columns(2)

with col1:
    st.subheader("📦 Revenue by Category")
    cat_data = filtered_df.groupby("Category")["Purchase_Amount"].sum().reset_index()
    fig = px.pie(cat_data, values="Purchase_Amount", names="Category",
                 color_discrete_sequence=px.colors.qualitative.Pastel,
                 hole=0.45)
    fig.update_layout(margin=dict(t=20, b=20))
    st.plotly_chart(fig, use_container_width=True)

with col2:
    st.subheader("👫 Gender Distribution")
    gender_data = filtered_df.groupby(["Gender", "Category"])["Purchase_Amount"].sum().reset_index()
    fig = px.bar(gender_data, x="Category", y="Purchase_Amount", color="Gender",
                 barmode="group", color_discrete_sequence=["#667eea", "#f093fb"])
    fig.update_layout(margin=dict(t=20, b=20), yaxis_title="Revenue ($)")
    st.plotly_chart(fig, use_container_width=True)

# Row 2: Season + Age
col1, col2 = st.columns(2)

with col1:
    st.subheader("🌸 Seasonal Purchase Trends")
    season_data = filtered_df.groupby("Season")["Purchase_Amount"].sum().reset_index().sort_values("Purchase_Amount", ascending=False)
    fig = px.bar(season_data, x="Season", y="Purchase_Amount",
                 color="Season", color_discrete_sequence=["#f6d365","#fda085","#a1c4fd","#84fab0"],
                 text="Purchase_Amount")
    fig.update_traces(texttemplate='$%{text:,.0f}', textposition='outside')
    fig.update_layout(showlegend=False, margin=dict(t=20, b=20), yaxis_title="Revenue ($)")
    st.plotly_chart(fig, use_container_width=True)

with col2:
    st.subheader("👴 Revenue by Age Group")
    age_data = filtered_df.groupby("Age Group")["Purchase_Amount"].agg(["sum", "mean", "count"]).reset_index()
    age_data.columns = ["Age Group", "Total Revenue", "Avg Purchase", "Count"]
    fig = px.bar(age_data, x="Age Group", y="Total Revenue", color="Age Group",
                 color_discrete_sequence=["#43e97b","#fa709a","#4facfe"],
                 text="Total Revenue")
    fig.update_traces(texttemplate='$%{text:,.0f}', textposition='outside')
    fig.update_layout(showlegend=False, margin=dict(t=20, b=20), yaxis_title="Revenue ($)")
    st.plotly_chart(fig, use_container_width=True)

# Row 3: Payment Methods + Purchase Frequency
col1, col2 = st.columns(2)

with col1:
    st.subheader("💳 Payment Methods")
    pay_data = filtered_df["Payment Method"].value_counts().reset_index()
    pay_data.columns = ["Payment Method", "Count"]
    fig = px.pie(pay_data, values="Count", names="Payment Method",
                 color_discrete_sequence=px.colors.qualitative.Set3, hole=0.4)
    fig.update_layout(margin=dict(t=20, b=20))
    st.plotly_chart(fig, use_container_width=True)

with col2:
    st.subheader("🔄 Purchase Frequency")
    freq_data = filtered_df["Frequency of Purchases"].value_counts().reset_index()
    freq_data.columns = ["Frequency", "Count"]
    fig = px.bar(freq_data, x="Count", y="Frequency", orientation="h",
                 color="Count", color_continuous_scale="Viridis")
    fig.update_layout(margin=dict(t=20, b=20), xaxis_title="Number of Customers", coloraxis_showscale=False)
    st.plotly_chart(fig, use_container_width=True)

# Row 4: Rating Distribution + Subscription
col1, col2 = st.columns(2)

with col1:
    st.subheader("⭐ Rating Distribution")
    fig = px.histogram(filtered_df, x="Rating", nbins=20,
                       color_discrete_sequence=["#667eea"])
    fig.update_layout(margin=dict(t=20, b=20), yaxis_title="Count")
    st.plotly_chart(fig, use_container_width=True)

with col2:
    st.subheader("🔔 Subscription Status")
    sub_cat = filtered_df.groupby(["Subscription Status", "Category"])["Purchase_Amount"].sum().reset_index()
    fig = px.bar(sub_cat, x="Subscription Status", y="Purchase_Amount", color="Category",
                 color_discrete_sequence=px.colors.qualitative.Pastel)
    fig.update_layout(margin=dict(t=20, b=20), yaxis_title="Revenue ($)")
    st.plotly_chart(fig, use_container_width=True)

# Row 5: Top States + Top Items
col1, col2 = st.columns(2)

with col1:
    st.subheader("🗺️ Top 10 States by Revenue")
    state_data = filtered_df.groupby("Location")["Purchase_Amount"].sum().reset_index().sort_values("Purchase_Amount", ascending=False).head(10)
    fig = px.bar(state_data, x="Purchase_Amount", y="Location", orientation="h",
                 color="Purchase_Amount", color_continuous_scale="Blues")
    fig.update_layout(margin=dict(t=20, b=20), xaxis_title="Revenue ($)", coloraxis_showscale=False)
    st.plotly_chart(fig, use_container_width=True)

with col2:
    st.subheader("🏆 Top 10 Products by Revenue")
    item_data = filtered_df.groupby("Item Purchased")["Purchase_Amount"].sum().reset_index().sort_values("Purchase_Amount", ascending=False).head(10)
    fig = px.bar(item_data, x="Purchase_Amount", y="Item Purchased", orientation="h",
                 color="Purchase_Amount", color_continuous_scale="Purples")
    fig.update_layout(margin=dict(t=20, b=20), xaxis_title="Revenue ($)", coloraxis_showscale=False)
    st.plotly_chart(fig, use_container_width=True)

# Row 6: Age vs Purchase scatter + Discount/Promo Impact
col1, col2 = st.columns(2)

with col1:
    st.subheader("📊 Age vs Purchase Amount")
    sample_df = filtered_df.sample(min(500, len(filtered_df)), random_state=42)
    fig = px.scatter(sample_df, x="Age", y="Purchase_Amount", color="Category",
                     opacity=0.6, color_discrete_sequence=px.colors.qualitative.Set2)
    fig.update_layout(margin=dict(t=20, b=20))
    st.plotly_chart(fig, use_container_width=True)

with col2:
    st.subheader("🏷️ Discount & Promo Code Impact")
    discount_data = filtered_df.groupby(["Discount Applied", "Promo Code Used"])["Purchase_Amount"].mean().reset_index()
    discount_data["Combo"] = discount_data["Discount Applied"] + " Discount / " + discount_data["Promo Code Used"] + " Promo"
    fig = px.bar(discount_data, x="Combo", y="Purchase_Amount",
                 color_discrete_sequence=["#f093fb","#f5576c","#4facfe","#43e97b"])
    fig.update_layout(margin=dict(t=20, b=20), xaxis_title="", yaxis_title="Avg Purchase ($)")
    st.plotly_chart(fig, use_container_width=True)

# Raw Data Explorer
st.markdown("---")
st.subheader("📋 Raw Data Explorer")
with st.expander("Click to explore filtered data"):
    st.dataframe(filtered_df, use_container_width=True)
    csv = filtered_df.to_csv(index=False).encode("utf-8")
    st.download_button("⬇️ Download Filtered Data as CSV", csv, "filtered_shopping_trends.csv", "text/csv")

st.markdown("---")
st.caption("Dashboard built with Streamlit & Plotly | Data: Shopping Trends Dataset (3,900 records)")
