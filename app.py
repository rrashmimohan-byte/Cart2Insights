
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(
    page_title="Cart2Insights",
    page_icon="🛒",
    layout="wide"
)

st.title("🛒 Cart2Insights")
st.subheader("E-Commerce Analytics Dashboard")

st.sidebar.title("Navigation")

page = st.sidebar.selectbox(
    "Select Analysis",
    [
        "Business Overview",
        "Sales Analysis",
        "Customer Analysis",
        "Product Analysis",
        "Delivery Analysis",
        "Payment Analysis"
    ]
)

@st.cache_data
def load_data():
    path = "/content/Cart2Insights/"

    orders = pd.read_csv(path + "olist_orders_dataset.csv")
    items = pd.read_csv(path + "olist_order_items_dataset.csv")
    customers = pd.read_csv(path + "olist_customers_dataset.csv")
    payments = pd.read_csv(path + "olist_order_payments_dataset.csv")
    products = pd.read_csv(path + "olist_products_dataset.csv")

    return orders, items, customers, payments, products

orders, items, customers, payments, products = load_data()

# Business Overview
if page == "Business Overview":

    total_orders = orders["order_id"].nunique()
    revenue = items["price"].sum()
    customers_count = customers["customer_unique_id"].nunique()

    col1, col2, col3 = st.columns(3)

    col1.metric("Total Orders", f"{total_orders:,}")
    col2.metric("Total Revenue", f"R$ {revenue:,.2f}")
    col3.metric("Unique Customers", f"{customers_count:,}")

    st.subheader("Order Status")

    status = orders["order_status"].value_counts()

    st.bar_chart(status)

# Sales Analysis
elif page == "Sales Analysis":

    st.subheader("Sales Analysis")

    monthly = orders.copy()

    monthly["order_purchase_timestamp"] = pd.to_datetime(
        monthly["order_purchase_timestamp"]
    )

    sales = monthly.merge(
        items[["order_id", "price"]],
        on="order_id"
    )

    sales["month"] = sales[
        "order_purchase_timestamp"
    ].dt.to_period("M").astype(str)

    monthly_revenue = sales.groupby("month")["price"].sum()

    st.line_chart(monthly_revenue)

# Customer Analysis
elif page == "Customer Analysis":

    st.subheader("Customer Analysis")

    customer_count = customers["customer_state"].value_counts()

    st.bar_chart(customer_count)

# Product Analysis
elif page == "Product Analysis":

    st.subheader("Product Analysis")

    product_sales = items.groupby("product_id")["price"].sum()

    top_products = product_sales.nlargest(10)

    st.bar_chart(top_products)

# Delivery Analysis
elif page == "Delivery Analysis":

    st.subheader("Delivery Analysis")

    orders["order_delivered_customer_date"] = pd.to_datetime(
        orders["order_delivered_customer_date"]
    )

    orders["order_estimated_delivery_date"] = pd.to_datetime(
        orders["order_estimated_delivery_date"]
    )

    orders["delivery_status"] = "Not Delivered"

    delivered = orders["order_delivered_customer_date"].notna()

    orders.loc[
        delivered &
        (
            orders["order_delivered_customer_date"] >
            orders["order_estimated_delivery_date"]
        ),
        "delivery_status"
    ] = "Delayed"

    orders.loc[
        delivered &
        (
            orders["order_delivered_customer_date"] <=
            orders["order_estimated_delivery_date"]
        ),
        "delivery_status"
    ] = "On Time"

    st.bar_chart(orders["delivery_status"].value_counts())

# Payment Analysis
elif page == "Payment Analysis":

    st.subheader("Payment Analysis")

    payment = payments.groupby("payment_type")[
        "payment_value"
    ].sum()

    st.bar_chart(payment)

st.sidebar.success("Cart2Insights Dashboard Loaded")
