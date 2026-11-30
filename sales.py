import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

REQUIRED_COLUMNS = {"Product", "Category", "Region", "Units", "Sales"}

def sales_dashboard():
    st.header("📊 Sales Analysis Dashboard")
    st.write("Upload a sales CSV file or use the included sample dataset.")

    uploaded = st.file_uploader("Upload Sales CSV", type=["csv"], key="sales_csv")
    try:
        if uploaded is not None:
            df = pd.read_csv(uploaded)
        else:
            df = pd.read_csv(Path(__file__).with_name("sales.csv"))
    except Exception as exc:
        st.error(f"Could not read the CSV file: {exc}")
        return

    missing = REQUIRED_COLUMNS - set(df.columns)
    if missing:
        st.error("CSV is missing required columns: " + ", ".join(sorted(missing)))
        st.info("Required columns: Product, Category, Region, Units, Sales")
        return

    df["Units"] = pd.to_numeric(df["Units"], errors="coerce").fillna(0)
    df["Sales"] = pd.to_numeric(df["Sales"], errors="coerce").fillna(0)

    st.subheader("Filters")
    c1, c2, c3 = st.columns(3)
    products = sorted(df["Product"].dropna().astype(str).unique())
    categories = sorted(df["Category"].dropna().astype(str).unique())
    regions = sorted(df["Region"].dropna().astype(str).unique())
    with c1:
        selected_products = st.multiselect("Product", products, default=products)
    with c2:
        selected_categories = st.multiselect("Category", categories, default=categories)
    with c3:
        selected_regions = st.multiselect("Region", regions, default=regions)

    filtered = df[
        df["Product"].astype(str).isin(selected_products)
        & df["Category"].astype(str).isin(selected_categories)
        & df["Region"].astype(str).isin(selected_regions)
    ]

    st.subheader("Sales Summary")
    revenue = filtered["Sales"].sum()
    units = filtered["Units"].sum()
    average = filtered["Sales"].mean() if not filtered.empty else 0
    m1, m2, m3 = st.columns(3)
    m1.metric("Total Revenue", f"₹{revenue:,.2f}")
    m2.metric("Units Sold", f"{units:,.0f}")
    m3.metric("Average Sale", f"₹{average:,.2f}")

    st.subheader("Sales Records")
    st.dataframe(filtered, use_container_width=True)

    if filtered.empty:
        st.warning("No records match the selected filters.")
        return

    left, right = st.columns(2)
    with left:
        st.subheader("Product-wise Sales")
        product_sales = filtered.groupby("Product")["Sales"].sum()
        st.bar_chart(product_sales)
    with right:
        st.subheader("Category-wise Sales")
        category_sales = filtered.groupby("Category")["Sales"].sum()
        fig, ax = plt.subplots()
        ax.pie(category_sales.values, labels=category_sales.index,
               autopct="%1.1f%%", startangle=90)
        ax.axis("equal")
        st.pyplot(fig)
        plt.close(fig)
