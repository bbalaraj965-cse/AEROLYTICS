"""Shared presentation theme for the AEROLYTICS Streamlit dashboard."""
import plotly.express as px
import plotly.io as pio
import streamlit as st


def apply_theme() -> None:
    """Apply the shared dashboard styles and chart presentation defaults."""
    pio.templates.default = "plotly_white"
    px.defaults.template = "plotly_white"
    px.defaults.color_discrete_sequence = [
        "#087f67", "#43a98b", "#e5a84b", "#dc705f",
        "#5485b8", "#8a78c4", "#7d9290",
    ]

    st.markdown(
        """
        <style>
        :root {
            --aero-navy: #102b3a;
            --aero-ink: #183541;
            --aero-muted: #71838a;
            --aero-green: #087f67;
            --aero-green-dark: #05634f;
            --aero-green-soft: #e8f5f0;
            --aero-line: #e4ece9;
            --aero-surface: #ffffff;
            --aero-page: #f4f7f6;
        }

        html, body, [class*="css"] {
            font-family: Inter, "Segoe UI", -apple-system, BlinkMacSystemFont, sans-serif;
        }
        [data-testid="stAppViewContainer"] {
            background:
                radial-gradient(ellipse at 86% 0%, rgba(8,127,103,.055), transparent 30rem),
                var(--aero-page);
            color: var(--aero-ink);
        }
        [data-testid="stHeader"] { background: rgba(244,247,246,.82); }
        [data-testid="stMainBlockContainer"] {
            max-width: 1540px;
            padding-top: 3.25rem;
            padding-bottom: 3rem;
        }
        h1, h2, h3, h4 {
            color: var(--aero-navy);
            letter-spacing: -.025em;
        }
        h1 { font-weight: 750 !important; }
        h2, h3 { font-weight: 680 !important; }
        p, label, [data-testid="stCaptionContainer"] {
            color: var(--aero-muted);
        }

        /* Persistent product header */
        .aero-topbar {
            display: flex;
            align-items: center;
            justify-content: space-between;
            gap: 1rem;
            padding: .15rem 0 1.1rem;
            margin-bottom: 1.55rem;
            border-bottom: 1px solid var(--aero-line);
        }
        .aero-brand { display: flex; align-items: center; gap: .75rem; }
        .aero-brand-mark {
            display: grid;
            place-items: center;
            width: 2.45rem;
            height: 2.45rem;
            border-radius: .8rem;
            color: #fff;
            background: linear-gradient(145deg, #0b9477, #075e50);
            box-shadow: 0 5px 14px rgba(8,127,103,.19);
            font-size: 1.2rem;
        }
        .aero-brand-name {
            color: var(--aero-navy);
            font-size: .98rem;
            font-weight: 800;
            letter-spacing: .13em;
            line-height: 1.2;
        }
        .aero-brand-sub {
            margin-top: .18rem;
            color: #82928f;
            font-size: .61rem;
            font-weight: 700;
            letter-spacing: .13em;
        }
        .aero-topbar-tag {
            padding: .48rem .7rem;
            border: 1px solid #dfeae5;
            border-radius: 999px;
            background: rgba(255,255,255,.8);
            color: #637a73;
            font-size: .68rem;
            font-weight: 700;
            letter-spacing: .075em;
        }
        .aero-topbar-tag span { color: var(--aero-green); margin-right: .35rem; }

        /* Sidebar and native multipage navigation */
        [data-testid="stSidebar"] {
            background: linear-gradient(180deg, #102b3a 0%, #0b202c 100%) !important;
            border-right: 1px solid rgba(255,255,255,.06);
        }
        [data-testid="stSidebar"] [data-testid="stMarkdownContainer"] p,
        [data-testid="stSidebar"] [data-testid="stMarkdownContainer"] strong,
        [data-testid="stSidebar"] label,
        [data-testid="stSidebar"] small,
        [data-testid="stSidebar"] h1,
        [data-testid="stSidebar"] h2,
        [data-testid="stSidebar"] h3 {
            color: #d3e2dd !important;
        }
        [data-testid="stSidebar"] [data-testid="stMarkdownContainer"] hr {
            border-color: rgba(225,244,236,.15);
        }
        [data-testid="stSidebarNav"] { padding: .45rem .55rem 1rem; }
        [data-testid="stSidebarNav"] a {
            min-height: 2.65rem;
            margin: .15rem 0;
            border: 1px solid transparent;
            border-radius: .7rem;
            color: #c4d5d0 !important;
            transition: background .18s ease, border-color .18s ease, transform .18s ease;
        }
        [data-testid="stSidebarNav"] a:hover {
            background: rgba(255,255,255,.075);
            border-color: rgba(255,255,255,.08);
            transform: translateX(2px);
        }
        [data-testid="stSidebarNav"] a[aria-current="page"] {
            background: rgba(35,165,128,.18);
            border-color: rgba(76,197,158,.22);
            color: #eafff6 !important;
        }
        [data-testid="stSidebarNav"] a p::before {
            display: inline-block;
            width: 1.55rem;
            color: #8bd1b5;
            font-size: .95rem;
            text-align: center;
        }
        [data-testid="stSidebarNav"] a[href$="/"] p {
            font-size: 0;
            line-height: 1.45;
        }
        [data-testid="stSidebarNav"] a[href$="/"] p::before { content: "⌂"; }
        [data-testid="stSidebarNav"] a[href$="/"] p::after {
            content: "Home";
            color: #c4d5d0;
            font-size: .9rem;
        }
        [data-testid="stSidebarNav"] a[href$="/City_Explorer"] p::before { content: "⌖"; }
        [data-testid="stSidebarNav"] a[href$="/Data_Quality"] p::before { content: "◌"; }
        [data-testid="stSidebarNav"] a[href$="/Insights_Reports"] p {
            font-size: 0;
            line-height: 1.45;
        }
        [data-testid="stSidebarNav"] a[href$="/Insights_Reports"] p::before { content: "✧"; }
        [data-testid="stSidebarNav"] a[href$="/Insights_Reports"] p::after {
            content: "Insights & Reports";
            color: #c4d5d0;
            font-size: .9rem;
        }
        [data-testid="stSidebarNav"] a[href$="/Overview"] p::before { content: "▦"; }
        [data-testid="stSidebarNav"] a[href$="/Pollution_Detective"] p::before { content: "⌁"; }
        [data-testid="stSidebarNav"] a[href$="/Seasonal_Intelligence"] p::before { content: "❋"; }
        [data-testid="stSidebar"] [data-testid="stFileUploader"] section {
            border: 1px dashed rgba(174,217,201,.45);
            border-radius: .85rem;
            background: rgba(255,255,255,.045);
        }
        [data-testid="stSidebar"] [data-testid="stFileUploader"] button {
            color: var(--aero-navy) !important;
        }

        /* Landing hero, cards and section titles */
        .main-header {
            position: relative;
            overflow: hidden;
            padding: clamp(1.6rem, 3vw, 2.6rem);
            margin-bottom: 1.7rem;
            border: 1px solid rgba(255,255,255,.12);
            border-radius: 1.25rem;
            color: #fff;
            background:
                radial-gradient(circle at 88% 12%, rgba(97,216,171,.32), transparent 16rem),
                linear-gradient(120deg, #102b3a 0%, #145b55 56%, #087f67 100%);
            box-shadow: 0 15px 38px rgba(16,43,58,.14);
        }
        .main-header h1 { color: #fff !important; margin: .45rem 0 .25rem; font-size: clamp(2rem,4vw,3rem); }
        .main-header p { color: #d0e8df !important; max-width: 48rem; margin: .45rem 0 0; }
        .hero-eyebrow {
            color: #a9e3ce;
            font-size: .68rem;
            font-weight: 750;
            letter-spacing: .17em;
        }
        .hero-chip {
            display: inline-block;
            margin-top: 1.05rem;
            padding: .42rem .68rem;
            border: 1px solid rgba(210,255,237,.22);
            border-radius: 999px;
            color: #d8f6e9;
            background: rgba(255,255,255,.08);
            font-size: .7rem;
            font-weight: 650;
        }
        .section-header {
            color: var(--aero-navy);
            font-size: 1.05rem;
            font-weight: 750;
            border: 0;
            padding: .2rem 0 .45rem;
            margin: .75rem 0 1rem;
            border-bottom: 1px solid var(--aero-line);
        }
        .welcome-card {
            height: 100%;
            min-height: 10rem;
            padding: 1.25rem;
            border: 1px solid #e5eeea;
            border-radius: .95rem;
            background: rgba(255,255,255,.92);
            box-shadow: 0 7px 22px rgba(16,43,58,.045);
        }
        .welcome-card-icon { font-size: 1.35rem; }
        .welcome-card h3 { margin: .55rem 0 .45rem; font-size: 1.05rem; }
        .welcome-card p { margin: 0; color: var(--aero-muted); font-size: .88rem; line-height: 1.6; }
        .kpi-card {
            min-height: 6.4rem;
            padding: 1rem 1.1rem;
            margin-bottom: .7rem;
            border: 1px solid #e8efec;
            border-left: 3px solid var(--aero-green);
            border-radius: .9rem;
            background: var(--aero-surface);
            box-shadow: 0 5px 18px rgba(16,43,58,.045);
            transition: transform .18s ease, box-shadow .18s ease;
        }
        .kpi-card:hover {
            transform: translateY(-2px);
            box-shadow: 0 10px 24px rgba(16,43,58,.09);
        }
        .kpi-value { color: var(--aero-green-dark); font-size: 1.85rem; font-weight: 760; line-height: 1.25; }
        .kpi-label { color: #71827e; font-size: .69rem; font-weight: 750; text-transform: uppercase; letter-spacing: .085em; }
        .kpi-sub { color: #82918e; font-size: .76rem; margin-top: .2rem; }
        .insight-card, .season-def, .finding-story, .methodology-box,
        .warning-box, .limitation-box, .action-card, .disclaimer, .info-box {
            border-radius: .85rem;
        }

        /* Streamlit controls, tables, feedback and chart frames */
        [data-testid="stTextInput"] input,
        [data-testid="stNumberInput"] input,
        [data-testid="stSelectbox"] [data-baseweb="select"] > div,
        [data-testid="stMultiSelect"] [data-baseweb="select"] > div {
            border-color: #dce7e2;
            border-radius: .65rem;
        }
        [data-testid="stSlider"] [role="slider"] { background-color: var(--aero-green); }
        [data-testid="stButton"] button,
        [data-testid="stDownloadButton"] button {
            border-radius: .65rem;
            border: 1px solid #d7e7e0;
            color: var(--aero-green-dark);
            background: #f4fbf7;
            font-weight: 650;
            transition: transform .16s ease, box-shadow .16s ease, background .16s ease;
        }
        [data-testid="stButton"] button:hover,
        [data-testid="stDownloadButton"] button:hover {
            border-color: #8bcdb5;
            background: #eaf7f1;
            box-shadow: 0 5px 14px rgba(8,127,103,.1);
            transform: translateY(-1px);
        }
        [data-testid="stPlotlyChart"] {
            padding: .45rem;
            border: 1px solid #e7eeeb;
            border-radius: .9rem;
            background: #fff;
            box-shadow: 0 5px 18px rgba(16,43,58,.04);
        }
        [data-testid="stDataFrame"], [data-testid="stTable"] {
            border: 1px solid #e7eeeb;
            border-radius: .75rem;
            overflow: hidden;
            background: #fff;
        }
        [data-testid="stExpander"] {
            border: 1px solid #e4ece8;
            border-radius: .8rem;
            background: rgba(255,255,255,.82);
        }
        [data-testid="stAlert"] { border-radius: .8rem; }

        @media (max-width: 720px) {
            [data-testid="stMainBlockContainer"] { padding: .9rem .9rem 2rem; }
            .aero-topbar { align-items: flex-start; }
            .aero-topbar-tag { font-size: .58rem; padding: .4rem .55rem; }
            .aero-brand-sub { font-size: .54rem; }
            .main-header { border-radius: 1rem; }
            .kpi-card { min-height: 5.4rem; padding: .8rem; }
            .kpi-value { font-size: 1.55rem; }
        }
        @media (prefers-reduced-motion: reduce) {
            *, *::before, *::after { scroll-behavior: auto !important; transition-duration: .01ms !important; }
        }
        </style>
        <div class="aero-topbar">
          <div class="aero-brand">
            <div class="aero-brand-mark">✦</div>
            <div>
              <div class="aero-brand-name">AEROLYTICS</div>
              <div class="aero-brand-sub">ENVIRONMENTAL INTELLIGENCE</div>
            </div>
          </div>
          <div class="aero-topbar-tag"><span>●</span>AIR QUALITY ANALYTICS</div>
        </div>
        """,
        unsafe_allow_html=True,
    )
