"""AEROLYTICS air quality analytics dashboard entry point."""
import streamlit as st
import pandas as pd
from utils.data_loader import load_csv, validate_dataframe, preprocess, data_summary, load_from_db
from utils.database import init_db, import_dataframe, db_status, db_exists_and_has_data
from utils.ui import apply_theme

# ── Page Configuration ────────────────────────────────────────────────────────
st.set_page_config(
    page_title="AEROLYTICS | Air Quality Intelligence",
    page_icon="🌬️",
    layout="wide",
    initial_sidebar_state="expanded",
)

apply_theme()


# ── Initialise DB once per session (not on every Streamlit rerun) ────────────
if "db_initialized" not in st.session_state:
    init_db()
    st.session_state["db_initialized"] = True

# ── Auto-load from DB if session is empty ────────────────────────────────────
if "df" not in st.session_state and db_exists_and_has_data():
    _db_df = load_from_db()
    if _db_df is not None:
        st.session_state["df"] = _db_df
        st.session_state["summary"] = data_summary(_db_df)
        st.session_state["removed_dupes"] = 0
        st.session_state["db_autoloaded"] = True

# ── Sidebar ───────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("## ✦ AEROLYTICS")
    st.markdown("**Environmental Intelligence Platform**")
    st.markdown("<small>Air quality monitoring · Statistical insights</small>", unsafe_allow_html=True)
    st.markdown("---")
    st.markdown("**Import Dataset**")

    uploaded_file = st.file_uploader(
        "Upload city_day.csv",
        type=["csv"],
        help="Upload a CSV file with columns: City, Date, AQI (and optional pollutant columns). New records are merged into the persistent database.",
    )

    if uploaded_file:
        raw_df = load_csv(uploaded_file)
        if raw_df is not None:
            valid, missing_cols = validate_dataframe(raw_df)
            if not valid:
                st.error(f"❌ Invalid file. Missing required columns: {missing_cols}")
                st.session_state.pop("df", None)
                st.session_state.pop("summary", None)
            else:
                df, removed_dupes, invalid_rows = preprocess(raw_df)
                # ── Import into SQLite (pass invalid count for full summary) ─
                import_result = import_dataframe(df, invalid_rows=invalid_rows)
                # ── Reload full DB into session (merges new + existing) ──────
                full_df = load_from_db()
                if full_df is not None:
                    df = full_df
                st.session_state["df"] = df
                st.session_state["summary"] = data_summary(df)
                st.session_state["removed_dupes"] = removed_dupes
                st.session_state["import_result"] = import_result
                st.session_state.pop("db_autoloaded", None)

                # ── Full upload summary ───────────────────────────────────────
                total_in_csv = len(raw_df)
                st.success(
                    f"✅ **Upload complete** — "
                    f"{import_result['inserted']:,} new records inserted into database."
                )
                summary_cols = st.columns(4)
                with summary_cols[0]:
                    st.metric("CSV Rows", f"{total_in_csv:,}")
                with summary_cols[1]:
                    st.metric("✅ Inserted", f"{import_result['inserted']:,}")
                with summary_cols[2]:
                    st.metric("⏭️ Duplicates Skipped", f"{import_result['skipped']:,}")
                with summary_cols[3]:
                    st.metric("⚠️ Invalid Rows", f"{invalid_rows + removed_dupes:,}")

                if import_result["errors"]:
                    st.error(f"❌ Database error: {import_result.get('detail', 'unknown error')}")
    else:
        if "df" not in st.session_state:
            st.info("👆 Upload a CSV to begin analysis.")

    st.markdown("---")
    if "summary" in st.session_state:
        s = st.session_state["summary"]
        st.markdown(f"📍 **Cities:** {s['cities']}")
        st.markdown(f"📅 **Date Range:**  \n{s['date_min']} → {s['date_max']}")
        st.markdown(f"📊 **Records:** {s['rows']:,}")
    st.markdown("---")

    # ── Database Status (sidebar) ─────────────────────────────────────────
    _dbs = db_status()
    if _dbs["exists"] and _dbs["total_records"] > 0:
        st.markdown("**🗄️ Database**")
        st.markdown(f"💾 `AirVision.db`")
        st.markdown(f"📊 {_dbs['total_records']:,} records · {_dbs['cities']} cities")
    st.markdown("---")
    st.markdown("<small>Developed with IBM Bob AI<br>AI-assisted development · Statistical analytics · SQLite database · Interactive dashboard<br>AEROLYTICS v1.0</small>", unsafe_allow_html=True)


# ── Home / Landing ────────────────────────────────────────────────────────────
st.markdown("""
<div class="main-header">
  <div class="hero-eyebrow">ENVIRONMENTAL INTELLIGENCE · INDIA</div>
  <h1>AEROLYTICS</h1>
  <p>Intelligent Air Quality Monitoring, Statistical Analysis and Pollution Insights for a Smarter, Cleaner Future.</p>
  <div class="hero-chip">City-level trends <span>·</span> Historical insights <span>·</span> Data quality</div>
</div>
""", unsafe_allow_html=True)

if "df" not in st.session_state:
    col1, col2, col3 = st.columns(3)
    with col1:
        st.markdown("""
        <div class="welcome-card">
          <div class="welcome-card-icon">📂</div>
          <h3>Upload Data</h3>
          <p>Upload your <code>city_day.csv</code> file using the sidebar uploader to begin <strong>Intelligent Data Processing</strong>.</p>
        </div>
        """, unsafe_allow_html=True)
    with col2:
        st.markdown("""
        <div class="welcome-card">
          <div class="welcome-card-icon">🔍</div>
          <h3>Explore 6 Pages</h3>
          <p>Navigate Overview, City Explorer, Seasonal Intelligence, Pollution Detective, Insights &amp; Reports, and Data Quality — powered by <strong>Smart Pollution Intelligence</strong>.</p>
        </div>
        """, unsafe_allow_html=True)
    with col3:
        st.markdown("""
        <div class="welcome-card">
          <div class="welcome-card-icon">📥</div>
          <h3>Export Results</h3>
          <p>Download <strong>AI-Assisted Insights</strong>, spike reports, and summaries as CSV files.</p>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("---")
    st.markdown("### 📋 Dataset Requirements")
    st.markdown("""
    Your CSV file must contain these columns:

    | Column | Required | Description |
    |--------|----------|-------------|
    | `City` | ✅ Yes | City name |
    | `Date` | ✅ Yes | Date of observation (YYYY-MM-DD) |
    | `AQI` | ✅ Yes | Air Quality Index value |
    | `PM2.5`, `PM10` | Optional | Particulate matter measurements |
    | `NO`, `NO2`, `NOx`, `NH3` | Optional | Nitrogen compounds |
    | `CO`, `SO2`, `O3` | Optional | Other gas pollutants |
    | `Benzene`, `Toluene`, `Xylene` | Optional | VOC measurements |
    | `AQI_Bucket` | Optional | AQI category (auto-derived if absent) |
    """)

    st.info("💡 **Tip:** Use the [Central Pollution Control Board (CPCB)](https://cpcb.nic.in/) dataset `city_day.csv` for best results.")
else:
    df = st.session_state["df"]
    s = st.session_state["summary"]

    # Auto-load notice
    if st.session_state.get("db_autoloaded"):
        st.success("🗄️ Data automatically restored from AirVision.db — ready for Intelligent Historical Data Analysis.")

    st.markdown('<div class="section-header">📊 Dataset at a Glance</div>', unsafe_allow_html=True)
    c1, c2, c3, c4 = st.columns(4)
    with c1:
        st.markdown(f'<div class="kpi-card"><div class="kpi-label">Total Records</div><div class="kpi-value">{len(df):,}</div></div>', unsafe_allow_html=True)
    with c2:
        st.markdown(f'<div class="kpi-card"><div class="kpi-label">Cities</div><div class="kpi-value">{s["cities"]}</div></div>', unsafe_allow_html=True)
    with c3:
        st.markdown(f'<div class="kpi-card"><div class="kpi-label">Date From</div><div class="kpi-value" style="font-size:1.2rem">{s["date_min"]}</div></div>', unsafe_allow_html=True)
    with c4:
        st.markdown(f'<div class="kpi-card"><div class="kpi-label">Date To</div><div class="kpi-value" style="font-size:1.2rem">{s["date_max"]}</div></div>', unsafe_allow_html=True)

    # ── Database Status Section ───────────────────────────────────────────────
    st.markdown('<div class="section-header">🗄️ Database Status</div>', unsafe_allow_html=True)
    _dbs = db_status()
    db_c1, db_c2, db_c3, db_c4 = st.columns(4)
    with db_c1:
        st.markdown(f'<div class="kpi-card" style="border-color:#2ecc71"><div class="kpi-label">Stored Records</div><div class="kpi-value" style="color:#2ecc71">{_dbs["total_records"]:,}</div></div>', unsafe_allow_html=True)
    with db_c2:
        st.markdown(f'<div class="kpi-card" style="border-color:#2ecc71"><div class="kpi-label">Cities in DB</div><div class="kpi-value" style="color:#2ecc71">{_dbs["cities"]}</div></div>', unsafe_allow_html=True)
    with db_c3:
        st.markdown(f'<div class="kpi-card" style="border-color:#2ecc71"><div class="kpi-label">DB From</div><div class="kpi-value" style="font-size:1.2rem;color:#2ecc71">{_dbs["date_min"]}</div></div>', unsafe_allow_html=True)
    with db_c4:
        st.markdown(f'<div class="kpi-card" style="border-color:#2ecc71"><div class="kpi-label">DB To</div><div class="kpi-value" style="font-size:1.2rem;color:#2ecc71">{_dbs["date_max"]}</div></div>', unsafe_allow_html=True)
    st.caption(f"💾 Database file: `{_dbs['db_path']}`  |  Duplicate-safe: unique key = (City, Date)")

    st.markdown("**Use the sidebar navigation to explore the six analysis pages.**")
    st.caption("🤖 AI-Assisted Development · 📊 Data-Driven Environmental Intelligence · 🗄️ SQLite Database · 📈 Statistical Analytics")
