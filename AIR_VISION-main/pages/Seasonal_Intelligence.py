"""
Seasonal Intelligence — AEROLYTICS
"""
import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from utils.data_loader import get_session_data, available_pollutants
from utils.analytics import seasonal_aqi, seasonal_pollutants, city_seasonal_aqi, monthly_overall_trend
from utils.ui import apply_theme

st.set_page_config(page_title="Seasonal Intelligence | AEROLYTICS", layout="wide")
apply_theme()

st.markdown("# 🌿 Seasonal Intelligence")
st.markdown("Analyse air quality patterns across India's four distinct seasons. — *Intelligent Historical Data Analysis*")

df = get_session_data()
if df is None:
    st.warning("⚠️ No dataset loaded. Please upload a CSV file from the Home page.")
    st.stop()

if "Season" not in df.columns:
    st.error("Season column not found. Please re-upload your dataset.")
    st.stop()

# ── Season Definitions ────────────────────────────────────────────────────────
st.markdown('<div class="section-header">📖 Season Definitions</div>', unsafe_allow_html=True)
col_def1, col_def2, col_def3, col_def4 = st.columns(4)
season_defs = [
    ("❄️ Winter", "December – February", "#1a73e8"),
    ("☀️ Summer", "March – May", "#f39c12"),
    ("🌧️ Monsoon", "June – September", "#2ecc71"),
    ("🍂 Post-Monsoon", "October – November", "#e74c3c"),
]
for col, (name, months, color) in zip([col_def1, col_def2, col_def3, col_def4], season_defs):
    with col:
        st.markdown(
            f'<div class="season-def"><strong style="color:{color}">{name}</strong><br>{months}</div>',
            unsafe_allow_html=True
        )

SEASON_COLORS = {"Winter": "#1a73e8", "Summer": "#f39c12", "Monsoon": "#2ecc71", "Post-Monsoon": "#e74c3c"}

# ── Filters ───────────────────────────────────────────────────────────────────
cities = sorted(df["City"].dropna().unique().tolist())
sel_cities = st.multiselect("Filter by City (optional)", options=cities, default=[], key="sea_cities")
filtered = df[df["City"].isin(sel_cities)] if sel_cities else df.copy()

# ── Seasonal AQI Summary ──────────────────────────────────────────────────────
st.markdown('<div class="section-header">🏆 Seasonal Average AQI</div>', unsafe_allow_html=True)
sea_aqi = seasonal_aqi(filtered)
if not sea_aqi.empty:
    season_order = ["Winter", "Summer", "Monsoon", "Post-Monsoon"]
    sea_map = dict(zip(sea_aqi["Season"], sea_aqi["Avg AQI"]))
    kpi_cols = st.columns(4)
    for i, season in enumerate(season_order):
        aqi_val = sea_map.get(season, "N/A")
        with kpi_cols[i]:
            st.markdown(
                f'<div class="kpi-card"><div class="kpi-label">{season}</div>'
                f'<div class="kpi-value">{aqi_val}</div><div class="kpi-label">Avg AQI</div></div>',
                unsafe_allow_html=True
            )

    worst_season = sea_aqi.iloc[0]["Season"]
    best_season = sea_aqi.iloc[-1]["Season"]
    st.info(f"🔴 **Most Polluted Season:** {worst_season} (Avg AQI: {sea_aqi.iloc[0]['Avg AQI']})  |  🟢 **Cleanest Season:** {best_season} (Avg AQI: {sea_aqi.iloc[-1]['Avg AQI']})")

    col_s1, col_s2 = st.columns(2)
    with col_s1:
        fig_sea = px.bar(
            sea_aqi, x="Season", y="Avg AQI",
            title="Average AQI by Season",
            color="Season", color_discrete_map=SEASON_COLORS,
            text="Avg AQI",
        )
        fig_sea.update_layout(height=380, showlegend=False)
        st.plotly_chart(fig_sea, use_container_width=True)

    with col_s2:
        fig_sea_pie = px.pie(
            sea_aqi, values="Avg AQI", names="Season",
            title="Relative Pollution by Season",
            color="Season", color_discrete_map=SEASON_COLORS,
        )
        fig_sea_pie.update_layout(height=380)
        st.plotly_chart(fig_sea_pie, use_container_width=True)

# ── Monthly AQI Trend ─────────────────────────────────────────────────────────
st.markdown('<div class="section-header">📅 Monthly AQI Trend with Season Bands</div>', unsafe_allow_html=True)
monthly = monthly_overall_trend(filtered)
if not monthly.empty:
    fig_m = px.bar(
        monthly, x="MonthName", y="AQI",
        title="Average AQI by Month (All Years)",
        color="AQI", color_continuous_scale="RdYlGn_r",
        text="AQI",
    )
    season_bands = [
        (1, 2, "rgba(26,115,232,0.08)", "Winter"),
        (3, 5, "rgba(243,156,18,0.08)", "Summer"),
        (6, 9, "rgba(46,204,113,0.08)", "Monsoon"),
        (10, 11, "rgba(231,76,60,0.08)", "Post-Monsoon"),
        (12, 12, "rgba(26,115,232,0.08)", "Winter"),
    ]
    for start, end, color, label in season_bands:
        fig_m.add_vrect(x0=start-1.5, x1=end-0.5, fillcolor=color, line_width=0, annotation_text=label, annotation_position="top left")
    fig_m.update_layout(height=400)
    st.plotly_chart(fig_m, use_container_width=True)

# ── Seasonal Pollutant Comparison ─────────────────────────────────────────────
st.markdown('<div class="section-header">🧪 Seasonal Pollutant Comparison</div>', unsafe_allow_html=True)
sea_polls = seasonal_pollutants(filtered)
if not sea_polls.empty:
    polls = available_pollutants(filtered)
    sel_poll = st.selectbox("Select Pollutant", options=polls, key="sea_poll")
    if sel_poll and sel_poll in sea_polls.columns:
        fig_sp = px.bar(
            sea_polls, x="Season", y=sel_poll,
            title=f"Average {sel_poll} by Season",
            color="Season", color_discrete_map=SEASON_COLORS,
            text=sel_poll,
        )
        fig_sp.update_layout(height=360, showlegend=False)
        st.plotly_chart(fig_sp, use_container_width=True)

    st.markdown("**Seasonal Pollutant Summary Table**")
    display_cols = ["Season"] + [p for p in polls if p in sea_polls.columns]
    st.dataframe(sea_polls[display_cols].set_index("Season"), use_container_width=True)
else:
    st.info("No pollutant data available for seasonal comparison.")

# ── City-wise Seasonal Comparison ─────────────────────────────────────────────
st.markdown('<div class="section-header">🏙️ City-wise Seasonal Comparison</div>', unsafe_allow_html=True)
top_cities = st.multiselect(
    "Select cities to compare",
    options=cities, default=cities[:min(5, len(cities))], key="sea_city_comp"
)
if top_cities:
    city_sea = city_seasonal_aqi(df, top_cities)
    if not city_sea.empty:
        fig_city_sea = px.bar(
            city_sea, x="Season", y="Avg AQI", color="City",
            barmode="group",
            title="City-wise Seasonal Average AQI",
        )
        fig_city_sea.update_layout(height=420)
        st.plotly_chart(fig_city_sea, use_container_width=True)
