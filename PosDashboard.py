import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(layout="wide")

# TITLE
st.title("POS Performance Analytics Dashboard")

# LOAD DATA
df = pd.read_csv(r"C:\Users\HELLO\Downloads\creditcard.csv")

# SIDEBAR FILTERS
st.sidebar.header("Filters")

min_amt = float(df["Amount"].min())
max_amt = float(df["Amount"].max())

amount_range = st.sidebar.slider(
    "Transaction Amount Range",
    min_value=min_amt,
    max_value=max_amt,
    value=(min_amt, max_amt)
)

df = df[(df["Amount"] >= amount_range[0]) & (df["Amount"] <= amount_range[1])]

# KPI ROW
total_transactions = len(df)
avg_amount = df['Amount'].mean()
anomaly_count = df['Class'].sum()

k1, k2, k3 = st.columns(3)
k1.metric("Total Transactions", f"{total_transactions:,}")
k2.metric("Average Transaction Value", f"{avg_amount:.2f}")
k3.metric("Anomalies Detected", f"{int(anomaly_count)}")

st.divider()

# CHART ROW 1
c1, c2 = st.columns(2)

with c1:
    st.subheader("Transaction Amount Distribution")
    fig1 = px.histogram(df, x="Amount", nbins=40)
    st.plotly_chart(fig1, use_container_width=True)

with c2:
    st.subheader("Normal vs Anomalous Transactions")
    fig2 = px.box(df, x="Class", y="Amount", points="outliers")
    st.plotly_chart(fig2, use_container_width=True)

# CHART ROW 2
st.subheader("Transaction Volume Trend")

df['Time_bin'] = df['Time'] // 3600
trend = df.groupby('Time_bin').size().reset_index(name='transactions')

fig3 = px.line(trend, x="Time_bin", y="transactions")
st.plotly_chart(fig3, use_container_width=True)

# INSIGHTS SECTION
st.subheader("Operational Insights")

st.success("""
• Transaction activity shows identifiable volume patterns across time blocks  
• High-value transactions contribute disproportionately to anomaly signals  
• Monitoring value ranges and temporal trends can support operational optimization  
""")

## Let add export button
st.subheader("Download Data")

csv = df.to_csv(index=False).encode('utf-8')
st.download_button(
    label="Download filtered data as CSV",
    data=csv,
    file_name='filtered_transactions.csv',
    mime='text/csv'
)

## Project title
st.caption("Interactive dashboard for monitoring transaction behavior, performance trends, and anomaly signals in payment data.")