import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


# Page Config

st.set_page_config(page_title="Aircrash Dashboard", layout="wide")


# Title
st.title("✈️ Aircrash Data Analysis Dashboard")


# Load Dataset

@st.cache_data
def load_data():
    df = pd.read_csv("aircrahesFullDataUpdated_2024.csv")
    return df

df = load_data()


# Show Raw Data

if st.checkbox("Show Raw Data"):
    st.subheader("Raw Data Preview")
    st.dataframe(df.head(20))


# Yearly Fatalities

st.subheader("📉 Yearly Trend of Fatalities")
if "Year" in df.columns:
    yearly = df.groupby("Year")["Fatalities (air)"].sum()
    st.line_chart(yearly)


# Top 10 Countries by Fatalities

st.subheader("🌍 Top 10 Countries by Fatalities")
if "Country/Region" in df.columns:
    top_countries = df.groupby("Country/Region")["Fatalities (air)"].sum().nlargest(10)
    st.bar_chart(top_countries)


# Top 10 Operators by Fatalities

st.subheader("🏢 Top 10 Operators by Fatalities")
if "Operator" in df.columns:
    top_operators = df.groupby("Operator")["Fatalities (air)"].sum().nlargest(10)
    st.bar_chart(top_operators)


# Top 10 Aircraft Manufacturers by Fatalities

st.subheader("🏭 Top 10 Aircraft Manufacturers by Fatalities")
if "Aircraft Manufacturer" in df.columns:
    top_manu = df.groupby("Aircraft Manufacturer")["Fatalities (air)"].sum().nlargest(10)
    st.bar_chart(top_manu)


# Fatalities by Month

st.subheader("📅 Fatalities by Month")
if "Month" in df.columns:
    monthly = df.groupby("Month")["Fatalities (air)"].sum()
    fig, ax = plt.subplots(figsize=(10,5))
    sns.barplot(x=monthly.index, y=monthly.values, ax=ax, palette="coolwarm")
    plt.xticks(rotation=45)
    st.pyplot(fig)
# Scatter: Fatalities vs Aboard

st.subheader("💡 Fatalities vs Aboard")
if "Aboard" in df.columns:
    fig, ax = plt.subplots(figsize=(8,5))
    sns.scatterplot(data=df, x="Aboard", y="Fatalities (air)", alpha=0.6, ax=ax)
    st.pyplot(fig)


# Air vs Ground Fatalities

st.subheader("⚖️ Air vs Ground Fatalities")
if "Ground" in df.columns:
    fatalities_comparison = df[["Fatalities (air)", "Ground"]].sum()
    st.bar_chart(fatalities_comparison)
