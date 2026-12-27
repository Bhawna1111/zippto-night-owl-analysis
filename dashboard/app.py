import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from pathlib import Path
from ai_assistant import render_chatbot

# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="Zippto | Night Owl Analytics",
    page_icon="🌙",
    layout="wide",
    initial_sidebar_state="expanded"
)

DATA_DIR = Path(__file__).resolve().parent / "data"

# --------------------------------------------------
# LOAD DATA
# --------------------------------------------------

@st.cache_data
def load_data():

    names = [
        "performance",
        "repeat_metrics",
        "store_weekly",
        "experiment_summary",
        "weekly_treatment_lift",
        "statistical_tests",
        "weekly_experiment_metrics",
        "break_even_analysis"
    ]

    return {
        name: pd.read_csv(DATA_DIR / f"{name}.csv")
        for name in names
    }


data = load_data()

performance = data["performance"]
repeat_metrics = data["repeat_metrics"]
store_weekly = data["store_weekly"]
experiment_summary = data["experiment_summary"]
weekly_lift = data["weekly_treatment_lift"]
statistical_tests = data["statistical_tests"]
weekly_experiment = data["weekly_experiment_metrics"]
break_even = data["break_even_analysis"]

# --------------------------------------------------
# CUSTOM STYLING
# --------------------------------------------------

st.markdown("""
<style>

.block-container {
    padding-top: 2rem;
    padding-bottom: 2rem;
}

[data-testid="stMetric"] {
    background-color: var(--secondary-background-color);
    border: 1px solid #64748B;
    padding: 18px;
    border-radius: 12px;
}

[data-testid="stMetricValue"] {
    font-size: 1.6rem;
}

[data-testid="stMetricLabel"] {
    font-weight: 500;
}

</style>
""", unsafe_allow_html=True)

# --------------------------------------------------
# HEADER
# --------------------------------------------------

st.title("🌙 Zippto | Night Owl")

st.subheader(
    "Business Performance & Experiment Analytics"
)

st.caption(
    "03 August – 22 November 2026 | "
    "4 Cities | 28 Stores | 16 Weeks"
)

st.divider()

# --------------------------------------------------
# SIDEBAR FILTERS
# --------------------------------------------------

st.sidebar.title("Dashboard Filters")

city = st.sidebar.selectbox(
    "City",
    ["All"] + sorted(
        performance["city"].unique().tolist()
    )
)

hour_band = st.sidebar.selectbox(
    "Hour Band",
    ["All", "Day", "Night"],
    index=2
)

start_week, end_week = st.sidebar.slider(
    "Week Range",
    min_value=1,
    max_value=16,
    value=(9, 16)
)

experiment_group = st.sidebar.selectbox(
    "Experiment Group",
    ["All", "control", "free_delivery"],
    format_func=lambda x: {
        "All": "All Groups",
        "control": "Control",
        "free_delivery": "Free Delivery"
    }[x]
)

st.sidebar.divider()

st.sidebar.info(
    "Night: 12 AM – 4 AM IST\n\n"
    "Day: 4 AM – 12 AM IST\n\n"
    "Night Owl launched in Week 9."
)

st.sidebar.caption(
    "Pre-launch experiment labels represent "
    "future group assignments, not active treatment."
)

# --------------------------------------------------
# APPLY FILTERS
# --------------------------------------------------

filtered = performance.loc[
    performance["week"].between(
        start_week, end_week
    )
].copy()

if city != "All":
    filtered = filtered[
        filtered["city"] == city
    ]

if hour_band != "All":
    filtered = filtered[
        filtered["hour_band"] == hour_band
    ]

if experiment_group != "All":
    filtered = filtered[
        filtered["experiment_group"] == experiment_group
    ]


# --------------------------------------------------
# KPI CALCULATIONS
# --------------------------------------------------

total_orders = int(
    filtered["total_orders"].sum()
)

gross_gmv = filtered["gross_gmv"].sum()

net_gmv = filtered["net_gmv"].sum()

total_cm = filtered["total_cm"].sum()

on_time_orders = filtered["on_time_orders"].sum()

aov = (
    gross_gmv / total_orders
    if total_orders else np.nan
)

cm_per_order = (
    total_cm / total_orders
    if total_orders else np.nan
)

on_time_rate = (
    100 * on_time_orders / total_orders
    if total_orders else np.nan
)

# Retrieve exact repeat rate for selected filters

repeat_row = repeat_metrics.loc[
    (repeat_metrics["city"] == city)
    & (repeat_metrics["hour_band"] == hour_band)
    & (
        repeat_metrics["experiment_group"]
        == experiment_group
    )
    & (repeat_metrics["start_week"] == start_week)
    & (repeat_metrics["end_week"] == end_week)
]

repeat_rate = (
    repeat_row["repeat_rate_pct"].iloc[0]
    if not repeat_row.empty else np.nan
)

# --------------------------------------------------
# FORMATTING FUNCTIONS
# --------------------------------------------------

def currency(value):
    return (
        f"₹{value:,.2f}"
        if pd.notna(value) else "N/A"
    )


def percentage(value):
    return (
        f"{value:.2f}%"
        if pd.notna(value) else "N/A"
    )


def compact_currency(value):

    if abs(value) >= 10000000:
        return f"₹{value / 10000000:.2f} Cr"

    if abs(value) >= 100000:
        return f"₹{value / 100000:.2f} L"

    return currency(value)

# --------------------------------------------------
# KPI CARDS
# --------------------------------------------------

st.header("Executive Overview")

if total_orders == 0:
    st.warning(
        "No delivered orders match the selected filters."
    )

k1, k2, k3 = st.columns(3)

k1.metric(
    "Total Delivered Orders",
    f"{total_orders:,}"
)

k2.metric(
    "Gross GMV",
    compact_currency(gross_gmv)
)

k3.metric(
    "Average Order Value",
    currency(aov)
)

k4, k5, k6 = st.columns(3)

k4.metric(
    "Contribution Margin / Order",
    currency(cm_per_order)
)

k5.metric(
    "Repeat Customer Rate",
    percentage(repeat_rate)
)

k6.metric(
    "On-Time Delivery Rate",
    percentage(on_time_rate)
)

st.caption(
    f"Net GMV: {currency(net_gmv)} | "
    f"Total Contribution Margin: {currency(total_cm)}"
)

st.caption(
    "Repeat rate measures customers with at least "
    "two orders within the selected filters. "
    "Contribution margin includes allocated night "
    "store operating costs."
)

st.divider()


# --------------------------------------------------
# WEEKLY PERFORMANCE TRENDS
# --------------------------------------------------

st.header("Performance Trends")

weekly = filtered.groupby(
    "week", as_index=False
).agg(
    total_orders=("total_orders", "sum"),
    gross_gmv=("gross_gmv", "sum"),
    total_cm=("total_cm", "sum")
)

weekly["cm_per_order"] = (
    weekly["total_cm"]
    / weekly["total_orders"]
)

weekly["aov"] = (
    weekly["gross_gmv"]
    / weekly["total_orders"]
)

c1, c2 = st.columns(2)

with c1:
    fig = px.line(
        weekly,
        x="week",
        y="total_orders",
        markers=True,
        title="Weekly Order Volume",
        labels={
            "week": "Week",
            "total_orders": "Delivered Orders"
        },
        color_discrete_sequence=["#6366F1"]
    )

    st.plotly_chart(fig, width="stretch")

with c2:
    fig = px.line(
        weekly,
        x="week",
        y="cm_per_order",
        markers=True,
        title="Weekly Contribution Margin per Order",
        labels={
            "week": "Week",
            "cm_per_order": "CM per Order (₹)"
        },
        color_discrete_sequence=["#F59E0B"]
    )

    fig.add_hline(
        y=0,
        line_dash="dash",
        line_color="gray"
    )

    st.plotly_chart(fig, use_container_width=True)

st.divider()

# --------------------------------------------------
# CITY PERFORMANCE
# --------------------------------------------------

st.header("City Performance")

city_summary = filtered.groupby(
    "city", as_index=False
).agg(
    total_orders=("total_orders", "sum"),
    gross_gmv=("gross_gmv", "sum"),
    net_gmv=("net_gmv", "sum"),
    total_cm=("total_cm", "sum"),
    on_time_orders=("on_time_orders", "sum")
)

city_summary["cm_per_order"] = (
    city_summary["total_cm"]
    / city_summary["total_orders"]
)

city_summary["profit_status"] = np.where(
    city_summary["cm_per_order"] >= 0,
    "Non-negative",
    "Loss-making"
)

c1, c2 = st.columns(2)

with c1:
    fig = px.bar(
        city_summary,
        x="city",
        y="total_orders",
        color="city",
        title="Delivered Orders by City",
        labels={
            "city": "City",
            "total_orders": "Orders"
        }
    )

    fig.update_layout(showlegend=False)

    st.plotly_chart(fig, use_container_width=True)

with c2:
    fig = px.bar(
        city_summary.sort_values("cm_per_order"),
        x="city",
        y="cm_per_order",
        color="profit_status",
        title="Contribution Margin per Order by City",
        color_discrete_map={
            "Non-negative": "#16A34A",
            "Loss-making": "#DC2626"
        },
        labels={
            "city": "City",
            "cm_per_order": "CM per Order (₹)"
        }
    )

    fig.add_hline(y=0, line_dash="dash")

    st.plotly_chart(fig, use_container_width=True)

st.divider()

# --------------------------------------------------
# HOURLY PERFORMANCE
# --------------------------------------------------

st.header("Hourly Demand & Profitability")

hourly = filtered.groupby(
    "hour", as_index=False
).agg(
    total_orders=("total_orders", "sum"),
    total_cm=("total_cm", "sum")
)

hourly["cm_per_order"] = (
    hourly["total_cm"]
    / hourly["total_orders"]
)

c1, c2 = st.columns(2)

with c1:
    fig = px.bar(
        hourly,
        x="hour",
        y="total_orders",
        title="Order Volume by Hour",
        labels={
            "hour": "Hour (IST)",
            "total_orders": "Delivered Orders"
        },
        color_discrete_sequence=["#6366F1"]
    )

    fig.update_xaxes(dtick=1)

    st.plotly_chart(fig, use_container_width=True)

with c2:
    fig = px.bar(
        hourly,
        x="hour",
        y="cm_per_order",
        color="cm_per_order",
        color_continuous_scale="RdYlGn",
        color_continuous_midpoint=0,
        title="Contribution Margin by Hour",
        labels={
            "hour": "Hour (IST)",
            "cm_per_order": "CM per Order (₹)"
        }
    )

    fig.update_xaxes(dtick=1)

    fig.add_hline(y=0, line_dash="dash")

    st.plotly_chart(fig, use_container_width=True)

st.divider()

# --------------------------------------------------
# EXPERIMENT ANALYSIS
# --------------------------------------------------

st.header("A/B Experiment Analysis")

st.caption(
    "Full experiment results: all cities, nighttime "
    "orders, weeks 9–16. This section is independent "
    "of the sidebar filters."
)

exp = experiment_summary.copy()

exp["Group"] = exp["experiment_group"].map({
    "control": "Control",
    "free_delivery": "Free Delivery"
})

e1, e2, e3 = st.columns(3)

e1.metric("Order Frequency Lift", "+14.85%")
e2.metric("Conversion Difference", "+0.35 pp")
e3.metric("CM / User Difference", "-₹19.17")

st.warning(
    "Free delivery increased order frequency, "
    "but significantly reduced contribution margin. "
    "The conversion improvement was not statistically "
    "significant."
)

group_colors = {
    "Control": "#6366F1",
    "Free Delivery": "#F59E0B"
}

c1, c2 = st.columns(2)

with c1:
    fig = px.bar(
        exp,
        x="Group",
        y="orders_per_assigned_user",
        color="Group",
        color_discrete_map=group_colors,
        title="Night Orders per Assigned Customer",
        text_auto=".3f"
    )

    fig.update_layout(
        showlegend=False,
        yaxis_title="Orders per Customer"
    )

    st.plotly_chart(fig, use_container_width=True)

with c2:
    fig = px.bar(
        exp,
        x="Group",
        y="cm_per_assigned_user",
        color="Group",
        color_discrete_map=group_colors,
        title="Contribution Margin per Assigned Customer",
        text_auto=".2f"
    )

    fig.update_layout(
        showlegend=False,
        yaxis_title="CM per Customer (₹)"
    )

    fig.add_hline(y=0, line_dash="dash")

    st.plotly_chart(fig, use_container_width=True)

c1, c2 = st.columns(2)

with c1:
    fig = px.bar(
        exp,
        x="Group",
        y="conversion_rate_pct",
        color="Group",
        color_discrete_map=group_colors,
        title="Night Customer Conversion Rate",
        text_auto=".2f"
    )

    fig.update_layout(
        showlegend=False,
        yaxis_title="Conversion (%)"
    )

    st.plotly_chart(fig, use_container_width=True)

with c2:
    fig = px.bar(
        exp,
        x="Group",
        y="average_order_value",
        color="Group",
        color_discrete_map=group_colors,
        title="Average Order Value",
        text_auto=".2f"
    )

    fig.update_layout(
        showlegend=False,
        yaxis_title="AOV (₹)"
    )

    st.plotly_chart(fig, use_container_width=True)

with st.expander("View Statistical Tests and Confidence Intervals"):
    st.dataframe(
        statistical_tests,
        use_container_width=True,
        hide_index=True
    )

st.divider()

# --------------------------------------------------
# NOVELTY EFFECT
# --------------------------------------------------

st.header("Novelty Effect & Treatment Sustainability")

st.caption(
    "Full eight-week experiment across all cities. "
    "Independent of sidebar filters."
)

n1, n2, n3 = st.columns(3)

n1.metric("Week 9 Lift", "+36.57%")
n2.metric("Week 16 Lift", "-0.03%")
n3.metric("Treatment Effect Decline", "66.1%")

fig = px.line(
    weekly_lift,
    x="week",
    y="relative_lift_pct",
    markers=True,
    title="Weekly Free Delivery Order Frequency Lift",
    labels={
        "week": "Experiment Week",
        "relative_lift_pct": "Treatment Lift (%)"
    },
    color_discrete_sequence=["#6366F1"]
)

fig.add_hline(
    y=0,
    line_dash="dash",
    line_color="gray"
)

fig.update_xaxes(dtick=1)

st.plotly_chart(fig, use_container_width=True)

weekly_exp = weekly_experiment.copy()

weekly_exp["Group"] = weekly_exp[
    "experiment_group"
].map({
    "control": "Control",
    "free_delivery": "Free Delivery"
})

c1, c2 = st.columns(2)

with c1:
    fig = px.line(
        weekly_exp,
        x="week",
        y="orders_per_user",
        color="Group",
        markers=True,
        color_discrete_map=group_colors,
        title="Weekly Orders per Assigned Customer"
    )

    st.plotly_chart(fig, use_container_width=True)

with c2:
    fig = px.line(
        weekly_exp,
        x="week",
        y="cm_per_order",
        color="Group",
        markers=True,
        color_discrete_map=group_colors,
        title="Weekly Contribution Margin per Order"
    )

    fig.add_hline(y=0, line_dash="dash")

    st.plotly_chart(fig, use_container_width=True)

st.info(
    "The initial order-frequency lift declined "
    "throughout the experiment and nearly disappeared "
    "by week 16. This is consistent with a novelty effect."
)

st.divider()

# --------------------------------------------------
# STORE LEVEL DRILL-DOWN
# --------------------------------------------------

st.header("Store-Level Profitability Drill-Down")

st.caption(
    "Nighttime operations across both experiment groups. "
    "Respects the sidebar city and week filters. "
    "Hour band and experiment group filters do not "
    "apply to this operational view."
)

store_filtered = store_weekly.loc[
    store_weekly["week"].between(
        start_week, end_week
    )
].copy()

if city != "All":
    store_filtered = store_filtered[
        store_filtered["city"] == city
    ]

if store_filtered.empty:

    st.info(
        "No nighttime store operations exist "
        "for the selected period."
    )

else:

    drill_city = st.selectbox(
        "Drill Down by City",
        ["All"] + sorted(
            store_filtered["city"].unique().tolist()
        )
    )

    if drill_city != "All":
        store_filtered = store_filtered[
            store_filtered["city"] == drill_city
        ]

    selected_store = st.selectbox(
        "Select Store",
        ["All"] + sorted(
            store_filtered["store_id"].unique().tolist()
        )
    )

    if selected_store != "All":
        store_filtered = store_filtered[
            store_filtered["store_id"] == selected_store
        ]

    store_summary = store_filtered.groupby([
        "city", "store_id"
    ], as_index=False).agg(
        operating_nights=("operating_nights", "sum"),
        total_orders=("total_orders", "sum"),
        total_cm=("total_cm", "sum"),
        total_store_cost=("total_store_cost", "sum"),
        profitable_nights=("profitable_nights", "sum"),
        loss_making_nights=("loss_making_nights", "sum"),
        zero_order_nights=("zero_order_nights", "sum")
    )

    store_summary["cm_per_order"] = (
        store_summary["total_cm"]
        / store_summary["total_orders"].replace(0, np.nan)
    )

    store_summary["orders_per_night"] = (
        store_summary["total_orders"]
        / store_summary["operating_nights"]
    )

    store_summary["Status"] = np.where(
        store_summary["total_cm"] >= 0,
        "Non-negative",
        "Loss-making"
    )

    s1, s2, s3 = st.columns(3)

    s1.metric(
        "Operating Store-Nights",
        int(store_summary["operating_nights"].sum())
    )

    s2.metric(
        "Profitable Store-Nights",
        int(store_summary["profitable_nights"].sum())
    )

    s3.metric(
        "Loss-Making Store-Nights",
        int(store_summary["loss_making_nights"].sum())
    )

    fig = px.bar(
        store_summary.sort_values("total_cm"),
        x="store_id",
        y="total_cm",
        color="Status",
        color_discrete_map={
            "Non-negative": "#16A34A",
            "Loss-making": "#DC2626"
        },
        title="Total Contribution Margin by Store",
        hover_data=[
            "city",
            "total_orders",
            "cm_per_order",
            "orders_per_night"
        ]
    )

    fig.add_hline(y=0, line_dash="dash")

    st.plotly_chart(fig, use_container_width=True)

    st.dataframe(
        store_summary.round(2),
        use_container_width=True,
        hide_index=True
    )

    st.download_button(
        "Download Store Performance Report",
        store_summary.to_csv(index=False),
        file_name="store_performance.csv",
        mime="text/csv"
    )

st.divider()

# --------------------------------------------------
# BUSINESS RECOMMENDATIONS
# --------------------------------------------------

st.header("Strategic Recommendations")

st.caption(
    "Recommendations based on the full "
    "post-launch analysis, not current filters."
)

st.error(
    "PROMOTION: Discontinue blanket free "
    "nighttime delivery."
)

st.success(
    "BENGALURU: Continue operations and optimize "
    "towards break-even."
)

st.warning(
    "MUMBAI: Continue conditionally with strict "
    "profitability targets."
)

st.warning(
    "GURUGRAM & HYDERABAD: Evaluate reducing "
    "the nighttime store footprint."
)

with st.expander("City-Level Break-Even Analysis"):
    st.dataframe(
        break_even.round(2),
        use_container_width=True,
        hide_index=True
    )

with st.expander("Metric Definitions and Methodology"):

    st.markdown("""
    - **GMV:** Gross value of delivered orders.
    - **Net GMV:** Gross GMV minus refunds.
    - **AOV:** Gross GMV divided by delivered orders.
    - **Contribution Margin:** Net revenue minus rider,
      packaging and allocated night store costs.
    - **Repeat Rate:** Customers with at least two orders
      divided by customers with at least one order.
    - **On-Time Rate:** Orders delivered within the
      promised duration.
    - **Experiment Analysis:** Intent-to-treat analysis
      including all assigned customers.
    - **Night Window:** 00:00–04:00 IST.
    """)

# --------------------------------------------------
# B3 - AI DATA ANALYST
# --------------------------------------------------

st.divider()

render_chatbot()

st.divider()

st.caption(
    "Zippto Night Owl Analytics | India AI Open 2026"
)

st.caption(
    "Developed by Bhawna Chaudhary | IIIT Kota"
)

st.markdown(
    "[View Project Repository]"
    "(https://github.com/Bhawna1111/"
    "zippto-night-owl-analysis)"
)

