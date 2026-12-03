"""
Supply Chain Intelligence Platform
AI-Driven Demand Forecasting & Inventory Optimization for Multi-Warehouse Supply Chains

Polished Enterprise Streamlit Dashboard:
- Full light-mode theme enforcement (WCAG AA contrast across charts, cards & widgets)
- Full-viewport responsive expansion when sidebar is collapsed & at 100% browser zoom
- 9 integrated analytical & executive reporting modules
"""

from __future__ import annotations

from pathlib import Path
from typing import Dict, List, Optional, Tuple

import numpy as np
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import streamlit as st


# ==============================================================================
# 1. PAGE CONFIGURATION & ENTERPRISE DESIGN SYSTEM
# ==============================================================================
st.set_page_config(
    page_title="Supply Chain Intelligence | Demand Forecasting & Inventory Optimization",
    page_icon="📦",
    layout="wide",
    initial_sidebar_state="expanded",
)

PALETTE = {
    "bg_primary": "#F5F7FB",
    "sidebar_bg": "#101828",
    "sidebar_surface": "#1D2939",
    "sidebar_border": "#344054",
    "navy": "#172B4D",
    "blue": "#3B82F6",
    "teal": "#14B8A6",
    "success": "#16A34A",
    "warning": "#F59E0B",
    "critical": "#DC2626",
    "overstock": "#7C3AED",
    "card_bg": "#FFFFFF",
    "border": "#E2E8F0",
    "text_primary": "#172B4D",
    "text_body": "#334155",
    "text_secondary": "#64748B",
    "axis_label": "#475569",
    "grid": "#E2E8F0",
}

STATUS_COLORS = {
    "Critical": "#DC2626",
    "Critical / Understock": "#DC2626",
    "Understock": "#DC2626",
    "Warning": "#F59E0B",
    "Healthy": "#16A34A",
    "Overstock": "#7C3AED",
}

ABC_COLORS = {
    "A": "#172B4D",
    "B": "#3B82F6",
    "C": "#14B8A6",
}

KRALJIC_COLORS = {
    "Strategic": "#EF4444",
    "Leverage": "#3B82F6",
    "Bottleneck": "#F59E0B",
    "Non-Critical": "#14B8A6",
}

TEST_SPLIT_DATE = pd.Timestamp("2016-10-01")


def inject_enterprise_css() -> None:
    """Inject high-contrast light-theme enterprise CSS & full-width responsive rules."""
    st.markdown(
        f"""
        <style>
        /* Force Light Color Scheme Across Browser & OS Dark Mode */
        :root {{
            color-scheme: light !important;
        }}

        html, body, .stApp, [data-testid="stAppViewContainer"], [data-testid="stHeader"] {{
            background-color: {PALETTE['bg_primary']} !important;
            color: {PALETTE['text_body']} !important;
            font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
        }}

        /* Full-Viewport Expansion When Sidebar Expands or Collapses */
        [data-testid="stMain"], [data-testid="stMainBlockContainer"], .block-container {{
            width: 100% !important;
            max-width: 100% !important;
            padding-top: 1.25rem !important;
            padding-bottom: 2.5rem !important;
            padding-left: 1.75rem !important;
            padding-right: 1.75rem !important;
        }}

        /* Sidebar Styling */
        section[data-testid="stSidebar"] {{
            background-color: {PALETTE['sidebar_bg']} !important;
            border-right: 1px solid {PALETTE['sidebar_border']};
        }}
        section[data-testid="stSidebar"] * {{
            color: #F8FAFC !important;
        }}
        section[data-testid="stSidebar"] .stRadio > div {{
            gap: 0.2rem;
        }}
        section[data-testid="stSidebar"] .stRadio label {{
            background-color: transparent;
            padding: 0.5rem 0.7rem;
            border-radius: 8px;
            border: 1px solid transparent;
            transition: all 0.15s ease;
            font-size: 0.88rem;
            font-weight: 500;
        }}
        section[data-testid="stSidebar"] .stRadio label:hover {{
            background-color: {PALETTE['sidebar_surface']};
            border-color: {PALETTE['sidebar_border']};
        }}

        /* Main Content Typography & Headings */
        .stApp h1, .stApp h2, .stApp h3, .stApp h4 {{
            color: {PALETTE['navy']} !important;
            letter-spacing: -0.015em;
        }}
        .stApp p, .stApp li, .stApp span {{
            color: inherit;
        }}

        /* Fix Filter & Widget Labels (Prevent White Text on Light Canvas) */
        [data-testid="stMain"] [data-testid="stWidgetLabel"],
        [data-testid="stMain"] [data-testid="stWidgetLabel"] p,
        [data-testid="stMain"] [data-testid="stWidgetLabel"] label,
        [data-testid="stMain"] .stRadio > label,
        [data-testid="stMain"] .stSelectbox > label,
        [data-testid="stMain"] .stMultiSelect > label,
        [data-testid="stMain"] .stDateInput > label,
        [data-testid="stMain"] .stTextInput > label,
        [data-testid="stMain"] .stSlider > label {{
            color: {PALETTE['navy']} !important;
            font-weight: 600 !important;
            font-size: 0.84rem !important;
            opacity: 1 !important;
        }}

        /* Radio Button Option Text & Spacing */
        [data-testid="stMain"] [data-testid="stRadio"] div[role="radiogroup"] {{
            gap: 0.9rem;
            flex-wrap: wrap;
            align-items: center;
        }}
        [data-testid="stMain"] [data-testid="stRadio"] div[role="radiogroup"] label {{
            background-color: #FFFFFF;
            border: 1px solid #CBD5E1;
            border-radius: 8px;
            padding: 0.35rem 0.75rem;
            margin: 0 !important;
        }}
        [data-testid="stMain"] [data-testid="stRadio"] div[role="radiogroup"] label p,
        [data-testid="stMain"] [data-testid="stRadio"] div[role="radiogroup"] label span {{
            color: {PALETTE['text_body']} !important;
            font-weight: 500 !important;
            font-size: 0.84rem !important;
        }}

        /* Selectbox & Multiselect Light Surfaces */
        [data-testid="stMain"] [data-baseweb="select"] > div {{
            background-color: #FFFFFF !important;
            color: {PALETTE['text_body']} !important;
            border: 1px solid #CBD5E1 !important;
            border-radius: 8px !important;
            min-height: 40px !important;
        }}
        [data-testid="stMain"] [data-baseweb="select"] > div:focus-within {{
            border-color: {PALETTE['blue']} !important;
            box-shadow: 0 0 0 2px rgba(59, 130, 246, 0.18) !important;
        }}
        [data-testid="stMain"] [data-baseweb="select"] span,
        [data-testid="stMain"] [data-baseweb="select"] div,
        [data-testid="stMain"] [data-baseweb="select"] input {{
            color: {PALETTE['text_body']} !important;
        }}
        [data-testid="stMain"] [data-baseweb="select"] svg {{
            fill: {PALETTE['axis_label']} !important;
            color: {PALETTE['axis_label']} !important;
        }}

        /* Multiselect Selected Chips */
        [data-testid="stMain"] [data-baseweb="tag"] {{
            background-color: #EFF6FF !important;
            border: 1px solid #BFDBFE !important;
            color: #1D4ED8 !important;
        }}
        [data-testid="stMain"] [data-baseweb="tag"] span {{
            color: #1D4ED8 !important;
            font-weight: 600 !important;
        }}

        /* Dropdown Popover Menu (Portaled Outside Main) */
        [data-baseweb="popover"],
        [data-baseweb="popover"] > div,
        ul[role="listbox"] {{
            background-color: #FFFFFF !important;
            color: {PALETTE['text_body']} !important;
            border: 1px solid #CBD5E1 !important;
        }}
        li[role="option"] {{
            background-color: #FFFFFF !important;
            color: {PALETTE['text_body']} !important;
        }}
        li[role="option"]:hover,
        li[role="option"][aria-selected="true"] {{
            background-color: #EFF6FF !important;
            color: {PALETTE['navy']} !important;
        }}

        /* Date Input & Text Input Light Surfaces */
        [data-testid="stMain"] [data-baseweb="input"],
        [data-testid="stMain"] [data-baseweb="input"] > div,
        [data-testid="stMain"] [data-baseweb="base-input"],
        [data-testid="stMain"] input {{
            background-color: #FFFFFF !important;
            color: {PALETTE['text_body']} !important;
            border-color: #CBD5E1 !important;
            border-radius: 8px !important;
        }}

        /* Buttons & Download Buttons */
        [data-testid="stMain"] .stButton > button,
        [data-testid="stMain"] .stDownloadButton > button {{
            background-color: #FFFFFF !important;
            color: {PALETTE['navy']} !important;
            border: 1px solid #CBD5E1 !important;
            border-radius: 8px !important;
            font-weight: 600 !important;
            min-height: 40px !important;
        }}
        [data-testid="stMain"] .stButton > button:hover,
        [data-testid="stMain"] .stDownloadButton > button:hover {{
            border-color: {PALETTE['blue']} !important;
            background-color: #EFF6FF !important;
            color: #1D4ED8 !important;
        }}

        /* Hero Banner */
        .hero-container {{
            background: linear-gradient(135deg, #101828 0%, #172B4D 65%, #1E3A8A 100%);
            color: #FFFFFF;
            padding: 1.55rem 1.85rem;
            border-radius: 14px;
            box-shadow: 0 4px 16px rgba(16, 24, 40, 0.12);
            margin-bottom: 1.25rem;
            border: 1px solid rgba(255, 255, 255, 0.08);
        }}
        .hero-title {{
            font-size: 1.68rem;
            font-weight: 700;
            color: #FFFFFF !important;
            margin: 0 0 0.25rem 0;
            line-height: 1.25;
        }}
        .hero-subtitle {{
            font-size: 0.98rem;
            color: #CBD5E1 !important;
            margin: 0 0 0.95rem 0;
            font-weight: 400;
        }}
        .hero-badges {{
            display: flex;
            flex-wrap: wrap;
            gap: 0.5rem;
            align-items: center;
        }}
        .hero-badge {{
            background-color: rgba(255, 255, 255, 0.12);
            border: 1px solid rgba(255, 255, 255, 0.22);
            color: #F8FAFC !important;
            padding: 0.26rem 0.68rem;
            border-radius: 999px;
            font-size: 0.78rem;
            font-weight: 500;
        }}
        .hero-disclaimer {{
            margin-top: 0.85rem;
            padding-top: 0.65rem;
            border-top: 1px solid rgba(255, 255, 255, 0.14);
            font-size: 0.8rem;
            color: #CBD5E1 !important;
        }}

        /* Section Header */
        .section-header {{
            margin-top: 1.4rem;
            margin-bottom: 0.85rem;
            padding-bottom: 0.45rem;
            border-bottom: 1px solid {PALETTE['border']};
            display: flex;
            justify-content: space-between;
            align-items: baseline;
            flex-wrap: wrap;
            gap: 0.5rem;
        }}
        .section-title {{
            font-size: 1.15rem;
            font-weight: 700;
            color: {PALETTE['navy']} !important;
            margin: 0;
        }}
        .section-sub {{
            font-size: 0.84rem;
            color: {PALETTE['text_secondary']} !important;
            margin: 0;
        }}

        /* KPI Cards */
        .kpi-card {{
            background-color: {PALETTE['card_bg']};
            border: 1px solid {PALETTE['border']};
            border-radius: 12px;
            padding: 1rem 1.1rem;
            box-shadow: 0 1px 3px rgba(16, 24, 40, 0.05);
            height: 100%;
            display: flex;
            flex-direction: column;
            justify-content: space-between;
            word-wrap: break-word;
        }}
        .kpi-top {{
            display: flex;
            justify-content: space-between;
            align-items: flex-start;
            gap: 0.4rem;
            margin-bottom: 0.45rem;
        }}
        .kpi-label {{
            font-size: 0.78rem;
            font-weight: 700;
            color: {PALETTE['axis_label']} !important;
            text-transform: uppercase;
            letter-spacing: 0.03em;
            line-height: 1.3;
        }}
        .kpi-tag {{
            font-size: 0.68rem;
            font-weight: 600;
            padding: 0.14rem 0.48rem;
            border-radius: 999px;
            white-space: nowrap;
            flex-shrink: 0;
        }}
        .tag-actual {{ background: #EFF6FF; color: #1D4ED8 !important; border: 1px solid #BFDBFE; }}
        .tag-model {{ background: #F0FDFA; color: #0F766E !important; border: 1px solid #99F6E4; }}
        .tag-scenario {{ background: #F5F3FF; color: #6D28D9 !important; border: 1px solid #DDD6FE; }}
        .tag-target {{ background: #FFFBEB; color: #B45309 !important; border: 1px solid #FDE68A; }}
        .kpi-value {{
            font-size: 1.42rem;
            font-weight: 700;
            color: {PALETTE['navy']} !important;
            line-height: 1.25;
            margin-bottom: 0.35rem;
        }}
        .kpi-footer {{
            font-size: 0.8rem;
            color: {PALETTE['text_body']} !important;
            line-height: 1.38;
        }}
        .delta-pos {{ color: {PALETTE['success']} !important; font-weight: 700; }}
        .delta-neg {{ color: {PALETTE['critical']} !important; font-weight: 700; }}
        .delta-warn {{ color: #B45309 !important; font-weight: 700; }}

        /* Content & Analytical Cards */
        .enterprise-card {{
            background-color: {PALETTE['card_bg']};
            border: 1px solid {PALETTE['border']};
            border-radius: 12px;
            padding: 1.1rem 1.2rem;
            box-shadow: 0 1px 3px rgba(16, 24, 40, 0.05);
            margin-bottom: 0.95rem;
            color: {PALETTE['text_body']};
        }}

        /* Business Interpretation Panel Under Charts */
        .insight-panel {{
            background-color: #FFFFFF;
            border: 1px solid {PALETTE['border']};
            border-left: 4px solid {PALETTE['blue']};
            border-radius: 10px;
            padding: 0.9rem 1.1rem;
            margin-top: 0.25rem;
            margin-bottom: 1.15rem;
            box-shadow: 0 1px 2px rgba(16, 24, 40, 0.04);
        }}
        .insight-grid {{
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(220px, 1fr));
            gap: 0.85rem;
        }}
        .insight-item-label {{
            font-size: 0.72rem;
            font-weight: 700;
            text-transform: uppercase;
            letter-spacing: 0.04em;
            color: {PALETTE['blue']} !important;
            margin-bottom: 0.22rem;
        }}
        .insight-item-text {{
            font-size: 0.84rem;
            color: {PALETTE['text_body']} !important;
            line-height: 1.45;
        }}

        /* Status Badges */
        .status-pill {{
            display: inline-block;
            padding: 0.2rem 0.6rem;
            border-radius: 999px;
            font-size: 0.76rem;
            font-weight: 700;
        }}
        .status-critical {{ background: #FEF2F2; color: #DC2626 !important; border: 1px solid #FECACA; }}
        .status-warning {{ background: #FFFBEB; color: #D97706 !important; border: 1px solid #FDE68A; }}
        .status-healthy {{ background: #F0FDF4; color: #16A34A !important; border: 1px solid #BBF7D0; }}
        .status-overstock {{ background: #F5F3FF; color: #7C3AED !important; border: 1px solid #DDD6FE; }}

        /* Formula Card */
        .formula-box {{
            background: #F8FAFC;
            border: 1px solid #CBD5E1;
            border-radius: 8px;
            padding: 0.68rem 0.95rem;
            font-family: 'JetBrains Mono', 'Fira Code', monospace;
            font-size: 0.88rem;
            color: {PALETTE['navy']} !important;
            font-weight: 600;
            margin: 0.45rem 0 0.75rem 0;
        }}

        /* Pipeline Step Cards */
        .pipeline-step {{
            background: #FFFFFF;
            border: 1px solid {PALETTE['border']};
            border-top: 3px solid {PALETTE['blue']};
            border-radius: 10px;
            padding: 0.72rem 0.6rem;
            text-align: center;
            height: 100%;
            margin-bottom: 0.5rem;
        }}
        .pipeline-num {{
            font-size: 0.7rem;
            font-weight: 700;
            color: {PALETTE['blue']} !important;
            text-transform: uppercase;
        }}
        .pipeline-name {{
            font-size: 0.84rem;
            font-weight: 700;
            color: {PALETTE['navy']} !important;
            margin: 0.18rem 0;
        }}
        .pipeline-desc {{
            font-size: 0.74rem;
            color: {PALETTE['text_secondary']} !important;
        }}

        /* Tabs Styling */
        .stTabs [data-baseweb="tab-list"] {{
            gap: 0.4rem;
            background-color: transparent;
            flex-wrap: wrap;
        }}
        .stTabs [data-baseweb="tab"] {{
            background-color: #FFFFFF !important;
            border: 1px solid {PALETTE['border']} !important;
            border-radius: 8px !important;
            padding: 0.45rem 0.9rem !important;
            color: {PALETTE['navy']} !important;
            font-weight: 600 !important;
        }}
        .stTabs [aria-selected="true"] {{
            background-color: {PALETTE['navy']} !important;
            color: #FFFFFF !important;
            border-color: {PALETTE['navy']} !important;
        }}
        .stTabs [aria-selected="true"] * {{
            color: #FFFFFF !important;
        }}
        </style>
        """,
        unsafe_allow_html=True,
    )


# ==============================================================================
# 2. REUSABLE UI & PLOTLY COMPONENTS (HIGH-CONTRAST LIGHT THEME)
# ==============================================================================
def render_section_header(title: str, subtitle: str = "") -> None:
    sub_html = f'<p class="section-sub">{subtitle}</p>' if subtitle else ""
    st.markdown(
        f"""
        <div class="section-header">
            <h3 class="section-title">{title}</h3>
            {sub_html}
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_kpi_card(
    label: str,
    value: str,
    footer: str,
    provenance: str = "Actual Dataset",
    accent_color: Optional[str] = None,
) -> None:
    tag_map = {
        "Actual Dataset": "tag-actual",
        "Model Backtest": "tag-model",
        "Calculated Scenario": "tag-scenario",
        "Policy Target": "tag-target",
    }
    tag_cls = tag_map.get(provenance, "tag-actual")
    border_style = f"border-top: 3px solid {accent_color};" if accent_color else ""
    st.markdown(
        f"""
        <div class="kpi-card" style="{border_style}">
            <div class="kpi-top">
                <span class="kpi-label">{label}</span>
                <span class="kpi-tag {tag_cls}">{provenance}</span>
            </div>
            <div class="kpi-value">{value}</div>
            <div class="kpi-footer">{footer}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_insight_panel(
    what: str,
    observation: str,
    implication: str,
    action: str,
    border_color: str = PALETTE["blue"],
) -> None:
    st.markdown(
        f"""
        <div class="insight-panel" style="border-left-color: {border_color};">
            <div class="insight-grid">
                <div>
                    <div class="insight-item-label">What Are We Seeing?</div>
                    <div class="insight-item-text">{what}</div>
                </div>
                <div>
                    <div class="insight-item-label">Key Observation</div>
                    <div class="insight-item-text">{observation}</div>
                </div>
                <div>
                    <div class="insight-item-label">Business Implication</div>
                    <div class="insight-item-text">{implication}</div>
                </div>
                <div>
                    <div class="insight-item-label">Recommended Action</div>
                    <div class="insight-item-text">{action}</div>
                </div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def style_plotly_fig(
    fig: go.Figure,
    title: str = "",
    xaxis_title: str = "",
    yaxis_title: str = "",
    height: int = 390,
    show_legend: bool = True,
) -> go.Figure:
    """
    Apply strict high-contrast plotly_white styling to prevent dark-mode
    light-grey text inheritance across titles, subplot headers, ticks & legends.
    """
    top_margin = 68 if (title and show_legend) else (52 if title else 32)
    fig.update_layout(
        template="plotly_white",
        title=dict(
            text=f"<b>{title}</b>",
            font=dict(size=15, color=PALETTE["navy"], family="Inter, sans-serif"),
            x=0.01,
            xanchor="left",
            y=0.97,
            yanchor="top",
        )
        if title
        else None,
        paper_bgcolor=PALETTE["card_bg"],
        plot_bgcolor=PALETTE["card_bg"],
        font=dict(color=PALETTE["text_body"], size=12, family="Inter, sans-serif"),
        height=height,
        margin=dict(l=52, r=28, t=top_margin, b=48),
        showlegend=show_legend,
        legend=dict(
            orientation="h",
            yanchor="bottom",
            y=1.01,
            xanchor="right",
            x=1.0,
            bgcolor="rgba(255,255,255,0.92)",
            bordercolor="#E2E8F0",
            borderwidth=1,
            font=dict(size=11, color=PALETTE["text_body"]),
            title=dict(font=dict(size=11, color=PALETTE["navy"])),
        ),
        hoverlabel=dict(
            bgcolor="#FFFFFF",
            bordercolor="#CBD5E1",
            font=dict(color=PALETTE["navy"], size=12, family="Inter, sans-serif"),
        ),
        hovermode="closest",
    )
    fig.update_xaxes(
        title_text=xaxis_title if xaxis_title else None,
        showgrid=True,
        gridcolor=PALETTE["grid"],
        linecolor="#CBD5E1",
        zerolinecolor="#CBD5E1",
        tickfont=dict(color=PALETTE["axis_label"], size=11),
        title_font=dict(color=PALETTE["axis_label"], size=12),
    )
    fig.update_yaxes(
        title_text=yaxis_title if yaxis_title else None,
        showgrid=True,
        gridcolor=PALETTE["grid"],
        linecolor="#CBD5E1",
        zerolinecolor="#CBD5E1",
        tickfont=dict(color=PALETTE["axis_label"], size=11),
        title_font=dict(color=PALETTE["axis_label"], size=12),
    )
    # Enforce dark readable font on subplot titles and line/bar annotations
    fig.update_annotations(font=dict(color=PALETTE["navy"], size=12, family="Inter, sans-serif"))
    for trace in fig.data:
        if getattr(trace, "textposition", None) == "outside":
            trace.update(textfont=dict(color=PALETTE["navy"], size=11))
    return fig


def fmt_num(val: float, decimals: int = 0) -> str:
    if pd.isna(val):
        return "N/A"
    if decimals == 0:
        return f"{val:,.0f}"
    return f"{val:,.{decimals}f}"


def fmt_compact(val: float) -> str:
    if pd.isna(val):
        return "N/A"
    abs_v = abs(val)
    if abs_v >= 1e9:
        return f"{val / 1e9:.2f}B"
    if abs_v >= 1e6:
        return f"{val / 1e6:.2f}M"
    if abs_v >= 1e3:
        return f"{val / 1e3:.1f}K"
    return f"{val:,.0f}"


def resolve_col(df: pd.DataFrame, candidates: List[str]) -> Optional[str]:
    """Return the first matching column name (exact or case-insensitive)."""
    cols_lower = {c.lower(): c for c in df.columns}
    for cand in candidates:
        if cand in df.columns:
            return cand
        if cand.lower() in cols_lower:
            return cols_lower[cand.lower()]
    return None


# ==============================================================================
# 3. REPOSITORY DISCOVERY, DATA LOADING & VALIDATION
# ==============================================================================
def find_repo_root() -> Path:
    """Locate repository root containing Inputs/ and Outputs/ directories."""
    base = Path(__file__).resolve().parent
    candidates = [base, Path.cwd(), base.parent]
    for p in candidates:
        if (p / "Inputs").is_dir() and (p / "Outputs").is_dir():
            return p
    for child in base.iterdir():
        if child.is_dir() and (child / "Inputs").is_dir() and (child / "Outputs").is_dir():
            return child
    return base


REQUIRED_FILES = {
    "daily_demand": ("Inputs", "Daily_Demand_History.csv"),
    "inventory_master": ("Inputs", "Inventory_Master_FINAL.csv"),
    "warehouse_stock": ("Inputs", "Warehouse_Stock_FINAL.csv"),
    "supplier_data": ("Inputs", "Supplier_Data_FINAL.csv"),
    "final_demand": ("Outputs", "Final_Demand.csv"),
    "abc": ("Outputs", "ABC_Analysis.csv"),
    "safety_stock": ("Outputs", "Safety_Stock.csv"),
    "rop": ("Outputs", "ROP_Analysis.csv"),
    "eoq": ("Outputs", "EOQ_Analysis.csv"),
    "inv_status": ("Outputs", "Inventory_Status_Analysis.csv"),
    "alerts": ("Outputs", "Warehouse_Inventory_Alerts.csv"),
    "wh_perf": ("Outputs", "Warehouse_Performance_Summary.csv"),
    "kraljic": ("Outputs", "Kraljic_Matrix_Analysis.csv"),
    "policies": ("Outputs", "Inventory_Policies.csv"),
    "kpi_summary": ("Outputs", "Supply_Chain_KPI_Summary.csv"),
}


@st.cache_data(show_spinner="Loading and validating supply-chain datasets...")
def load_all_datasets(root_str: str) -> Tuple[Dict[str, pd.DataFrame], Dict[str, object]]:
    """Load, standardize, and validate all input and output CSV datasets."""
    root = Path(root_str)
    missing: List[str] = []
    dfs: Dict[str, pd.DataFrame] = {}

    for key, (folder, fname) in REQUIRED_FILES.items():
        fpath = root / folder / fname
        if not fpath.exists():
            missing.append(f"{folder}/{fname}")
        else:
            dfs[key] = pd.read_csv(fpath)

    validation: Dict[str, object] = {
        "missing_files": missing,
        "repo_root": str(root),
        "row_counts": {k: len(v) for k, v in dfs.items()},
        "null_counts": {k: int(v.isna().sum().sum()) for k, v in dfs.items()},
    }

    if missing:
        return dfs, validation

    for key in ["daily_demand", "final_demand"]:
        df = dfs[key]
        df["Date"] = pd.to_datetime(df["Date"], errors="coerce")
        df["SKU"] = df["SKU"].astype(str).str.strip()
        df["Warehouse"] = df["Warehouse"].astype(str).str.strip()
        if "Product_Category" in df.columns:
            df["Product_Category"] = df["Product_Category"].astype(str).str.strip()
        dfs[key] = df

    for key in [
        "inventory_master",
        "warehouse_stock",
        "supplier_data",
        "abc",
        "safety_stock",
        "rop",
        "eoq",
        "inv_status",
        "alerts",
        "kraljic",
        "policies",
    ]:
        df = dfs[key]
        if "SKU" in df.columns:
            df["SKU"] = df["SKU"].astype(str).str.strip()
        if "Warehouse" in df.columns:
            df["Warehouse"] = df["Warehouse"].astype(str).str.strip()
        dfs[key] = df

    # Build unified SKU Master table (1 row per SKU)
    sku_master = dfs["abc"].copy()
    for add_key, cols in [
        ("inventory_master", ["SKU", "Product_Category", "Ordering_Cost", "Holding_Cost_Per_Unit_Year"]),
        ("safety_stock", ["SKU", "Avg_Daily_Demand", "Demand_Std_Dev", "Z_Value", "Safety_Stock"]),
        ("rop", ["SKU", "Reorder_Point", "ROP"]),
        ("eoq", ["SKU", "EOQ"]),
        ("supplier_data", ["SKU", "Supplier_ID", "Lead_Time_Days", "Supplier_Reliability", "MOQ"]),
        (
            "kraljic",
            [
                "SKU",
                "Supply_Risk",
                "Profit_Impact",
                "Supply_Risk_Score",
                "Profit_Impact_Score",
                "Kraljic_Category",
                "Inventory_Policy",
            ],
        ),
        ("policies", ["SKU", "Recommended_Policy"]),
    ]:
        src = dfs[add_key]
        avail = [c for c in cols if c in src.columns and (c == "SKU" or c not in sku_master.columns)]
        if len(avail) > 1:
            sku_master = sku_master.merge(src[avail].drop_duplicates(subset=["SKU"]), on="SKU", how="left")

    rop_col = resolve_col(sku_master, ["Reorder_Point", "ROP"])
    if rop_col and rop_col != "Reorder_Point":
        sku_master["Reorder_Point"] = sku_master[rop_col]

    dfs["sku_master"] = sku_master

    # Build unified Warehouse-SKU Alerts table enriched with SKU metadata
    alerts = dfs["alerts"].copy()
    rop_a = resolve_col(alerts, ["Reorder_Point", "ROP"])
    if rop_a and rop_a != "Reorder_Point":
        alerts["Reorder_Point"] = alerts[rop_a]

    gap_col = resolve_col(alerts, ["Stock_Gap_to_ROP", "Stock_Gap"])
    if gap_col:
        alerts["Stock_Gap_to_ROP"] = alerts[gap_col]
    elif "Reorder_Point" in alerts.columns and "Current_Stock" in alerts.columns:
        alerts["Stock_Gap_to_ROP"] = np.maximum(0, alerts["Reorder_Point"] - alerts["Current_Stock"])

    excess_col = resolve_col(alerts, ["Excess_Above_ROP_EOQ", "Excess_Stock"])
    if excess_col:
        alerts["Excess_Above_ROP_EOQ"] = alerts[excess_col]
    elif all(c in alerts.columns for c in ["Current_Stock", "Reorder_Point", "EOQ"]):
        alerts["Excess_Above_ROP_EOQ"] = np.maximum(
            0, alerts["Current_Stock"] - (alerts["Reorder_Point"] + alerts["EOQ"])
        )

    ext_status_col = resolve_col(alerts, ["Warehouse_Inventory_Status", "Inventory_Status"])
    if ext_status_col:
        alerts["Extended_Status"] = alerts[ext_status_col].replace({"Critical": "Critical / Understock"})

    orig_status_col = resolve_col(dfs["inv_status"], ["Inventory_Status"])
    if orig_status_col and all(c in dfs["inv_status"].columns for c in ["Warehouse", "SKU"]):
        alerts = alerts.merge(
            dfs["inv_status"][["Warehouse", "SKU", orig_status_col]]
            .drop_duplicates(subset=["Warehouse", "SKU"])
            .rename(columns={orig_status_col: "Original_3Tier_Status"}),
            on=["Warehouse", "SKU"],
            how="left",
        )

    enrich_cols = [
        c
        for c in [
            "SKU",
            "Product_Category",
            "ABC_Category",
            "Unit_Cost",
            "Annual_Demand",
            "Annual_Consumption_Value",
            "Avg_Daily_Demand",
            "Demand_Std_Dev",
            "Lead_Time_Days",
            "Supplier_ID",
            "Supplier_Reliability",
            "MOQ",
            "Kraljic_Category",
            "Inventory_Policy",
            "Recommended_Policy",
        ]
        if c in sku_master.columns and c not in alerts.columns
    ]
    alerts = alerts.merge(sku_master[["SKU"] + enrich_cols], on="SKU", how="left")
    dfs["alerts_enriched"] = alerts

    validation["sku_master_rows"] = len(sku_master)
    validation["alerts_rows"] = len(alerts)

    return dfs, validation


@st.cache_data(show_spinner="Reconstructing out-of-sample test predictions...")
def build_test_forecast_comparison(
    daily_demand: pd.DataFrame, final_demand: pd.DataFrame
) -> Tuple[pd.DataFrame, Dict[str, object]]:
    """
    Reconstruct true out-of-sample Random Forest test predictions by joining
    Daily_Demand_History.csv and Final_Demand.csv strictly for Date >= 2016-10-01.
    """
    join_keys = ["Date", "SKU", "Warehouse", "Product_Category"]

    raw_test = daily_demand[daily_demand["Date"] >= TEST_SPLIT_DATE].copy()
    fc_test = final_demand[final_demand["Date"] >= TEST_SPLIT_DATE].copy()

    raw_agg = raw_test.groupby(join_keys, as_index=False)["Demand_Units"].sum()
    fc_agg = fc_test.groupby(join_keys, as_index=False)["Forecasted_Demand"].sum()

    merged = raw_agg.merge(fc_agg, on=join_keys, how="inner")
    merged["Residual"] = merged["Demand_Units"] - merged["Forecasted_Demand"]
    merged["Abs_Error"] = merged["Residual"].abs()

    diag = {
        "raw_test_rows": len(raw_test),
        "fc_test_rows": len(fc_test),
        "merged_rows": len(merged),
        "unmatched_raw": len(raw_agg) - len(merged),
        "test_start": str(merged["Date"].min().date()) if len(merged) else "N/A",
        "test_end": str(merged["Date"].max().date()) if len(merged) else "N/A",
    }
    return merged, diag


# ==============================================================================
# 4. PAGE 1 — EXECUTIVE OVERVIEW
# ==============================================================================
def render_page_executive_overview(
    dfs: Dict[str, pd.DataFrame],
    test_df: pd.DataFrame,
    test_diag: Dict[str, object],
) -> None:
    daily = dfs["daily_demand"]
    sku_master = dfs["sku_master"]
    alerts = dfs["alerts_enriched"]
    kpi_df = dfs["kpi_summary"]

    min_date = daily["Date"].min().strftime("%Y-%m-%d")
    max_date = daily["Date"].max().strftime("%Y-%m-%d")
    n_skus = sku_master["SKU"].nunique()
    n_wh = alerts["Warehouse"].nunique()
    n_wh_sku = len(alerts)

    # A. Hero Banner
    st.markdown(
        f"""
        <div class="hero-container">
            <div class="hero-title">Supply Chain Intelligence Platform</div>
            <div class="hero-subtitle">AI-Driven Demand Forecasting &amp; Multi-Warehouse Inventory Optimization</div>
            <div class="hero-badges">
                <span class="hero-badge">📅 Historical Dataset: {min_date} to {max_date}</span>
                <span class="hero-badge">📦 {n_skus:,} SKUs</span>
                <span class="hero-badge">🏭 {n_wh} Warehouses ({n_wh_sku:,} SKU-Location Pairs)</span>
                <span class="hero-badge">🤖 Random Forest (Log-Transformed)</span>
                <span class="hero-badge">⚙️ ABC • Safety Stock • ROP • EOQ • Kraljic</span>
            </div>
            <div class="hero-disclaimer">
                <strong>Scope Notice:</strong> Historical backtest and analytical scenario demonstration using generalized/synthetic multi-warehouse supply-chain data — not a live ERP feed.
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    # B. Executive KPI Cards (Balanced 5 + 4 grid)
    render_section_header(
        "Executive Scorecard",
        "Distinguishing observed dataset baselines, out-of-sample ML validation, and calculated OR optimization scenarios",
    )

    crit_count = int((alerts["Extended_Status"] == "Critical / Understock").sum())
    over_count = int((alerts["Extended_Status"] == "Overstock").sum())
    crit_pct = crit_count / n_wh_sku * 100
    over_pct = over_count / n_wh_sku * 100

    row1 = st.columns(5)
    with row1[0]:
        render_kpi_card(
            "Total Active SKUs",
            f"{n_skus:,}",
            f"Across {daily['Product_Category'].nunique()} product categories",
            provenance="Actual Dataset",
            accent_color=PALETTE["navy"],
        )
    with row1[1]:
        render_kpi_card(
            "Warehouse-SKU Pairs",
            f"{n_wh_sku:,}",
            f"{n_wh} regional facilities monitored",
            provenance="Actual Dataset",
            accent_color=PALETTE["blue"],
        )
    with row1[2]:
        render_kpi_card(
            "RF Test R² (Log-Space)",
            "0.9640",
            "Log-WAPE: 5.40% | Log-MAE: 0.2474",
            provenance="Model Backtest",
            accent_color=PALETTE["teal"],
        )
    with row1[3]:
        render_kpi_card(
            "Critical Understock",
            f"{crit_count:,} ({crit_pct:.2f}%)",
            "Current Stock ≤ ROP | Target: < 5.0%",
            provenance="Actual Dataset",
            accent_color=PALETTE["critical"],
        )
    with row1[4]:
        render_kpi_card(
            "Overstock Exposure",
            f"{over_count:,} ({over_pct:.2f}%)",
            "Current Stock > ROP + EOQ | Target: < 10.0%",
            provenance="Actual Dataset",
            accent_color=PALETTE["overstock"],
        )

    st.markdown("<div style='height:0.65rem'></div>", unsafe_allow_html=True)
    row2 = st.columns(4)
    with row2[0]:
        render_kpi_card(
            "Est. Annual Cost Reduction",
            "24.77%",
            "<span class='delta-pos'>▼ 63.85M</span> (257.75M → 193.91M modeled EOQ vs MOQ)",
            provenance="Calculated Scenario",
            accent_color=PALETTE["success"],
        )
    with row2[1]:
        render_kpi_card(
            "Inventory Turnover Ratio",
            "14.63x",
            "<span class='delta-pos'>▲ +9.25x</span> vs. 5.38x baseline turnover",
            provenance="Calculated Scenario",
            accent_color=PALETTE["teal"],
        )
    with row2[2]:
        render_kpi_card(
            "Days Inventory Outstanding",
            "25.0 days",
            "<span class='delta-pos'>▼ -42.8 days</span> vs. 67.8 days baseline DIO",
            provenance="Calculated Scenario",
            accent_color=PALETTE["blue"],
        )
    with row2[3]:
        render_kpi_card(
            "Cycle Service Level (CSL)",
            "95.70%",
            "<span class='delta-pos'>▲ +7.73 pts</span> vs. 87.97% baseline CSL",
            provenance="Calculated Scenario",
            accent_color=PALETTE["success"],
        )

    # C. Executive Baseline vs Optimized Comparison
    render_section_header(
        "Baseline vs. Modeled Optimization Performance",
        "Comparison between current empirical inventory baseline and ABC-differentiated EOQ/Safety Stock policy simulation",
    )

    comp_col1, comp_col2 = st.columns([1.3, 1.0])
    with comp_col1:
        fig_kpi = make_subplots(
            rows=2,
            cols=2,
            subplot_titles=(
                "Cycle Service Level (%)",
                "Inventory Turnover (x)",
                "Days of Inventory Outstanding (Days)",
                "Total Relevant Inventory Cost (Millions)",
            ),
            vertical_spacing=0.24,
            horizontal_spacing=0.14,
        )

        metrics_spec = [
            (1, 1, [87.97, 95.70], ["87.97%", "95.70%"], PALETTE["teal"]),
            (1, 2, [5.38, 14.63], ["5.38x", "14.63x"], PALETTE["blue"]),
            (2, 1, [67.8, 25.0], ["67.8d", "25.0d"], PALETTE["warning"]),
            (2, 2, [257.75, 193.91], ["257.75M", "193.91M"], PALETTE["success"]),
        ]
        for r, c, vals, texts, opt_col in metrics_spec:
            fig_kpi.add_trace(
                go.Bar(
                    x=["Current Baseline", "Optimized Scenario"],
                    y=vals,
                    text=texts,
                    textposition="outside",
                    marker_color=["#94A3B8", opt_col],
                    width=0.45,
                    showlegend=False,
                ),
                row=r,
                col=c,
            )
            fig_kpi.update_yaxes(range=[0, max(vals) * 1.24], row=r, col=c)

        style_plotly_fig(fig_kpi, height=440, show_legend=False)
        st.plotly_chart(fig_kpi, use_container_width=True)

    with comp_col2:
        st.markdown(
            """
            <div class="enterprise-card">
                <h4 style="margin-top:0; font-size:1.0rem;">Operational Meaning of Modeled Gains</h4>
                <p style="font-size:0.84rem; color:#334155; margin-bottom:0.65rem;">
                    <strong>1. Cycle Service Level (87.97% → 95.70%):</strong> Aligning safety buffers with ABC value tiers (99% A, 95% B, 90% C) systematically shields high-velocity items against lead-time demand spikes.
                </p>
                <p style="font-size:0.84rem; color:#334155; margin-bottom:0.65rem;">
                    <strong>2. Inventory Turnover (5.38x → 14.63x):</strong> Right-sizing replenishment lot sizes eliminates stagnant working capital and accelerates stock velocity.
                </p>
                <p style="font-size:0.84rem; color:#334155; margin-bottom:0.65rem;">
                    <strong>3. DIO Reduction (67.8 → 25.0 Days):</strong> Cuts average capital lock-up by 42.8 days, freeing warehouse floor capacity and lowering obsolescence exposure.
                </p>
                <p style="font-size:0.84rem; color:#334155; margin-bottom:0;">
                    <strong>4. Relevant Cost Reduction (-24.77%):</strong> Modeled shift from rigid supplier MOQ ordering (257.75M) toward classical EOQ lot sizing (193.91M) saves an estimated 63.85M annually, subject to supplier MOQ renegotiation.
                </p>
            </div>
            """,
            unsafe_allow_html=True,
        )

    # D. Demand Overview & E. Inventory Health Overview
    render_section_header(
        "Demand Dynamics & Multi-Warehouse Inventory Health",
        "Aggregated historical demand trajectory alongside warehouse-level stock risk distribution",
    )

    d_col1, d_col2 = st.columns([1.35, 1.0])
    with d_col1:
        daily_ts = daily.groupby("Date", as_index=False)["Demand_Units"].sum()
        daily_ts["Rolling_7D"] = daily_ts["Demand_Units"].rolling(7, min_periods=1).mean()

        fig_daily = go.Figure()
        fig_daily.add_trace(
            go.Scatter(
                x=daily_ts["Date"],
                y=daily_ts["Demand_Units"],
                mode="lines",
                name="Daily Demand",
                line=dict(color="rgba(59, 130, 246, 0.35)", width=1.2),
            )
        )
        fig_daily.add_trace(
            go.Scatter(
                x=daily_ts["Date"],
                y=daily_ts["Rolling_7D"],
                mode="lines",
                name="7-Day Moving Average",
                line=dict(color=PALETTE["navy"], width=2.4),
            )
        )
        fig_daily.add_vline(
            x=TEST_SPLIT_DATE.timestamp() * 1000,
            line_dash="dash",
            line_color=PALETTE["critical"],
            annotation_text="Test Split (2016-10-01)",
            annotation_position="top left",
        )
        style_plotly_fig(
            fig_daily,
            title=f"Network Daily Demand ({fmt_compact(daily['Demand_Units'].sum())} Historical | {fmt_compact(test_df['Forecasted_Demand'].sum())} Test Forecast)",
            xaxis_title="Date",
            yaxis_title="Demand Units",
            height=385,
        )
        st.plotly_chart(fig_daily, use_container_width=True)

    with d_col2:
        wh_health = (
            alerts.groupby(["Warehouse", "Extended_Status"])
            .size()
            .reset_index(name="Count")
        )
        fig_wh = px.bar(
            wh_health,
            x="Warehouse",
            y="Count",
            color="Extended_Status",
            barmode="stack",
            color_discrete_map=STATUS_COLORS,
            category_orders={
                "Extended_Status": ["Critical / Understock", "Warning", "Healthy", "Overstock"]
            },
        )
        style_plotly_fig(
            fig_wh,
            title="Warehouse Inventory Status Breakdown",
            xaxis_title="Warehouse Facility",
            yaxis_title="SKU-Warehouse Records",
            height=385,
        )
        st.plotly_chart(fig_wh, use_container_width=True)

    d_col3, d_col4 = st.columns(2)
    with d_col3:
        cat_dem = (
            daily.groupby("Product_Category", as_index=False)["Demand_Units"]
            .sum()
            .sort_values("Demand_Units", ascending=False)
            .head(10)
            .sort_values("Demand_Units", ascending=True)
        )
        fig_cat = px.bar(
            cat_dem,
            x="Demand_Units",
            y="Product_Category",
            orientation="h",
            text_auto=".2s",
            color_discrete_sequence=[PALETTE["blue"]],
        )
        fig_cat.update_xaxes(range=[0, cat_dem["Demand_Units"].max() * 1.18])
        style_plotly_fig(
            fig_cat,
            title="Top 10 Product Categories by Historical Demand",
            xaxis_title="Total Demand Units",
            yaxis_title="Product Category",
            height=360,
            show_legend=False,
        )
        st.plotly_chart(fig_cat, use_container_width=True)

    with d_col4:
        top10_skus = (
            daily.groupby("SKU", as_index=False)["Demand_Units"]
            .sum()
            .sort_values("Demand_Units", ascending=False)
            .head(10)
            .sort_values("Demand_Units", ascending=True)
        )
        fig_top_sku = px.bar(
            top10_skus,
            x="Demand_Units",
            y="SKU",
            orientation="h",
            text_auto=".2s",
            color_discrete_sequence=[PALETTE["teal"]],
        )
        fig_top_sku.update_xaxes(range=[0, top10_skus["Demand_Units"].max() * 1.18])
        style_plotly_fig(
            fig_top_sku,
            title="Top 10 Demand-Driving SKUs",
            xaxis_title="Cumulative Historical Demand (Units)",
            yaxis_title="SKU ID",
            height=360,
            show_legend=False,
        )
        st.plotly_chart(fig_top_sku, use_container_width=True)

    # F. Executive Business Insights & Recommended Actions
    render_section_header(
        "Key Business Insights & Recommended Actions",
        "Dynamically synthesized from loaded warehouse alerts, ABC Pareto, Kraljic matrix, and Random Forest diagnostics",
    )

    wh_summary = (
        alerts.groupby("Warehouse")
        .agg(
            total=("SKU", "count"),
            crit=("Extended_Status", lambda s: (s == "Critical / Understock").sum()),
            over=("Extended_Status", lambda s: (s == "Overstock").sum()),
            gap=("Stock_Gap_to_ROP", "sum"),
            excess=("Excess_Above_ROP_EOQ", "sum"),
        )
        .reset_index()
    )
    wh_summary["crit_pct"] = wh_summary["crit"] / wh_summary["total"] * 100
    wh_summary["over_pct"] = wh_summary["over"] / wh_summary["total"] * 100

    worst_crit_row = wh_summary.sort_values("crit_pct", ascending=False).iloc[0]
    worst_over_row = wh_summary.sort_values("over_pct", ascending=False).iloc[0]

    abc_a = sku_master[sku_master["ABC_Category"] == "A"]
    abc_a_sku_pct = len(abc_a) / len(sku_master) * 100
    abc_a_val_pct = (
        abc_a["Annual_Consumption_Value"].sum() / sku_master["Annual_Consumption_Value"].sum() * 100
    )

    kraljic_counts = sku_master["Kraljic_Category"].value_counts()
    top_kraljic_cat = kraljic_counts.index[0]
    top_kraljic_cnt = int(kraljic_counts.iloc[0])

    insights = [
        (
            "Highest Stockout Risk Facility",
            f"{worst_crit_row['Warehouse']} exhibits the highest critical understock rate at {worst_crit_row['crit_pct']:.1f}% ({int(worst_crit_row['crit']):,} SKUs ≤ ROP), requiring {fmt_num(worst_crit_row['gap'])} units to restore ROP.",
            "Immediate fulfillment disruption risk on active demand lines if replenishment orders are delayed.",
            f"Prioritize emergency replenishment review at {worst_crit_row['Warehouse']} starting with Class-A Critical SKUs.",
        ),
        (
            "Highest Working-Capital Overstock",
            f"{worst_over_row['Warehouse']} holds the highest overstock concentration at {worst_over_row['over_pct']:.1f}% ({int(worst_over_row['over']):,} SKUs > ROP + EOQ), totaling {fmt_num(worst_over_row['excess'])} excess units.",
            "Elevated holding cost and warehouse space congestion without proportional near-term demand coverage.",
            f"Freeze discretionary reorders at {worst_over_row['Warehouse']} and evaluate inter-warehouse transfers to {worst_crit_row['Warehouse']}.",
        ),
        (
            "ABC Value Concentration",
            f"Category A comprises {abc_a_sku_pct:.1f}% of SKUs ({len(abc_a):,} items) but drives {abc_a_val_pct:.1f}% of total annual consumption value.",
            "Inventory control precision on a compact subset of items governs the vast majority of financial exposure.",
            "Enforce 99% cycle service levels (Z = 2.33), weekly cycle counts, and tight forecast tracking on Class-A SKUs.",
        ),
        (
            "Primary Demand Driver & Cost Lever",
            f"Random Forest relies 62.13% on warehouse Open status and 30.96% on SKU_Mean_Demand; Kraljic is dominated by {top_kraljic_cat} ({top_kraljic_cnt:,} SKUs), while EOQ optimization projects 24.77% cost savings.",
            "Operational calendar closures and baseline SKU velocity dominate demand variance, while supplier MOQ inflation drives excess holding cost.",
            "Synchronize replenishment schedules with facility operating calendars and renegotiate MOQs on high-holding-cost SKUs.",
        ),
    ]

    ins_cols = st.columns(2)
    for idx, (title, obs, imp, act) in enumerate(insights):
        with ins_cols[idx % 2]:
            st.markdown(
                f"""
                <div class="enterprise-card" style="border-left: 4px solid {PALETTE['navy']};">
                    <div style="font-weight:700; color:{PALETTE['navy']}; font-size:0.96rem; margin-bottom:0.45rem;">{title}</div>
                    <div style="font-size:0.84rem; margin-bottom:0.3rem;"><strong>Observation:</strong> {obs}</div>
                    <div style="font-size:0.84rem; margin-bottom:0.3rem;"><strong>Business Interpretation:</strong> {imp}</div>
                    <div style="font-size:0.84rem; color:{PALETTE['blue']}; font-weight:600;"><strong>Recommended Action:</strong> {act}</div>
                </div>
                """,
                unsafe_allow_html=True,
            )

    with st.expander("Inspect Raw Exported KPI Summary Table (Outputs/Supply_Chain_KPI_Summary.csv)"):
        st.dataframe(kpi_df, use_container_width=True, hide_index=True)


# ==============================================================================
# 5. PAGE 2 — DEMAND INTELLIGENCE (CLEANED & REDESIGNED)
# ==============================================================================
def render_page_demand_intelligence(dfs: Dict[str, pd.DataFrame], repo_root: Path) -> None:
    daily = dfs["daily_demand"]

    render_section_header(
        "Demand Intelligence & Pattern Diagnostics",
        "Exploratory temporal demand patterns, operational calendar drivers, category concentration, and correlation structure",
    )

    # Interactive Filters
    f_col1, f_col2, f_col3, f_col4, f_col5 = st.columns([1.35, 1.0, 1.15, 1.15, 0.55])
    min_d, max_d = daily["Date"].min().date(), daily["Date"].max().date()
    with f_col1:
        date_range = st.date_input(
            "Date Window",
            value=(min_d, max_d),
            min_value=min_d,
            max_value=max_d,
            key="dem_date_range",
        )
    with f_col2:
        wh_opts = ["All Warehouses"] + sorted(daily["Warehouse"].unique().tolist())
        sel_wh = st.selectbox("Warehouse", wh_opts, key="dem_wh")
    with f_col3:
        cat_opts = ["All Categories"] + sorted(daily["Product_Category"].unique().tolist())
        sel_cat = st.selectbox("Product Category", cat_opts, key="dem_cat")
    with f_col4:
        sku_opts = ["All SKUs"] + sorted(daily["SKU"].unique().tolist())
        sel_sku = st.selectbox("Specific SKU", sku_opts, key="dem_sku")
    with f_col5:
        st.markdown("<div style='height:1.72rem'></div>", unsafe_allow_html=True)
        if st.button("Reset", key="dem_reset", use_container_width=True):
            st.session_state["dem_wh"] = "All Warehouses"
            st.session_state["dem_cat"] = "All Categories"
            st.session_state["dem_sku"] = "All SKUs"
            st.rerun()

    df_f = daily.copy()
    if isinstance(date_range, tuple) and len(date_range) == 2:
        df_f = df_f[
            (df_f["Date"].dt.date >= date_range[0]) & (df_f["Date"].dt.date <= date_range[1])
        ]
    if sel_wh != "All Warehouses":
        df_f = df_f[df_f["Warehouse"] == sel_wh]
    if sel_cat != "All Categories":
        df_f = df_f[df_f["Product_Category"] == sel_cat]
    if sel_sku != "All SKUs":
        df_f = df_f[df_f["SKU"] == sel_sku]

    if df_f.empty:
        st.warning("No demand observations match the selected filter combination. Click Reset to restore all records.")
        return

    # 3 Clean Summary KPI Cards (Promo Observation Share completely removed)
    m1, m2, m3 = st.columns(3)
    with m1:
        render_kpi_card("Filtered Records", f"{len(df_f):,}", "Daily SKU-warehouse rows", "Actual Dataset")
    with m2:
        render_kpi_card("Total Demand Units", fmt_compact(df_f["Demand_Units"].sum()), f"Exact: {fmt_num(df_f['Demand_Units'].sum())} units", "Actual Dataset")
    with m3:
        render_kpi_card("Mean Daily Record", fmt_num(df_f["Demand_Units"].mean(), 1), f"Median: {fmt_num(df_f['Demand_Units'].median(), 1)} units", "Actual Dataset")

    # Section 1: Daily & Monthly Demand Trajectory
    render_section_header("1. Temporal Demand Trajectory (Daily & Monthly)")
    c1, c2 = st.columns(2)
    with c1:
        d_agg = df_f.groupby("Date", as_index=False)["Demand_Units"].sum()
        fig1 = px.line(
            d_agg,
            x="Date",
            y="Demand_Units",
            color_discrete_sequence=[PALETTE["blue"]],
        )
        style_plotly_fig(fig1, "Daily Aggregate Demand Trend", "Date", "Demand Units", height=360, show_legend=False)
        st.plotly_chart(fig1, use_container_width=True)

    with c2:
        df_m = df_f.copy()
        df_m["YearMonth"] = df_m["Date"].dt.to_period("M").astype(str)
        m_agg = df_m.groupby("YearMonth", as_index=False)["Demand_Units"].sum()
        fig2 = px.bar(
            m_agg,
            x="YearMonth",
            y="Demand_Units",
            text_auto=".2s",
            color_discrete_sequence=[PALETTE["navy"]],
        )
        fig2.update_yaxes(range=[0, m_agg["Demand_Units"].max() * 1.16])
        style_plotly_fig(fig2, "Monthly Demand Volume", "Month", "Total Demand Units", height=360, show_legend=False)
        st.plotly_chart(fig2, use_container_width=True)

    peak_month = m_agg.sort_values("Demand_Units", ascending=False).iloc[0]
    render_insight_panel(
        what="Daily demand fluctuations alongside monthly volume totals across the selected filter scope.",
        observation=f"Peak monthly demand occurred in {peak_month['YearMonth']} ({fmt_num(peak_month['Demand_Units'])} units), with pronounced recurring intra-week pulses.",
        implication="Short-horizon lag features (Lag_1, Lag_7) and rolling windows are essential to capture cyclical demand waves.",
        action="Align rolling 7-day and 14-day demand forecasts with weekly replenishment release cycles.",
    )

    # Section 2: Day-of-Week Seasonality & Demand Skewness
    render_section_header("2. Day-of-Week Seasonality & Demand Skewness")
    c3, c4 = st.columns(2)
    with c3:
        dow_order = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
        df_dow = df_f.copy()
        df_dow["DayName"] = df_dow["Date"].dt.day_name()
        dow_agg = (
            df_dow.groupby("DayName", as_index=False)["Demand_Units"]
            .mean()
            .set_index("DayName")
            .reindex(dow_order)
            .dropna()
            .reset_index()
        )
        dow_agg["Type"] = dow_agg["DayName"].isin(["Saturday", "Sunday"]).map(
            {True: "Weekend", False: "Weekday"}
        )
        fig3 = px.bar(
            dow_agg,
            x="DayName",
            y="Demand_Units",
            color="Type",
            color_discrete_map={"Weekday": PALETTE["blue"], "Weekend": PALETTE["teal"]},
        )
        style_plotly_fig(fig3, "Average Demand per Record by Day of Week", "Day of Week", "Mean Demand Units", height=360)
        st.plotly_chart(fig3, use_container_width=True)

    with c4:
        pos_dem = df_f[df_f["Demand_Units"] > 0]["Demand_Units"]
        p99 = float(np.percentile(pos_dem, 99)) if len(pos_dem) > 0 else 100.0
        clipped = pos_dem[pos_dem <= p99]
        fig4 = px.histogram(
            clipped,
            nbins=45,
            color_discrete_sequence=[PALETTE["navy"]],
        )
        if len(pos_dem) > 0:
            fig4.add_vline(x=float(pos_dem.mean()), line_dash="dash", line_color=PALETTE["critical"], annotation_text="Mean")
            fig4.add_vline(x=float(pos_dem.median()), line_dash="dot", line_color=PALETTE["teal"], annotation_text="Median")
        style_plotly_fig(
            fig4,
            "Active Demand Distribution (Up to 99th Percentile)",
            "Demand Units per Observation",
            "Frequency",
            height=360,
            show_legend=False,
        )
        st.plotly_chart(fig4, use_container_width=True)

    mean_v = float(df_f["Demand_Units"].mean())
    med_v = float(df_f["Demand_Units"].median())
    skew_v = float(df_f["Demand_Units"].skew()) if len(df_f) > 2 else 0.0
    render_insight_panel(
        what="Average demand intensity across days of the week and the right-skewed distribution of non-zero demand records.",
        observation=f"Mean demand ({mean_v:.1f} units) substantially exceeds median demand ({med_v:.1f} units) with skewness = {skew_v:.2f}; weekend demand averages higher than weekdays.",
        implication="Heavy right skewness causes un-transformed regression models to suffer from extreme-value variance, justifying log1p(Demand_Units) target transformation.",
        action="Use log-transformed tree ensembles for forecasting and explicit IsWeekend / DayOfWeek indicators in production pipelines.",
    )

    # Section 3: REDESIGNED Network Segmentation (Horizontal Category Bar + Leading KPI + Top vs Other)
    render_section_header(
        "3. Network Segmentation: Product Category Concentration, Warehouses & Top SKUs",
        "Interactive horizontal ranking replacing congested multi-slice donut charts for clear 100%-zoom readability",
    )

    cat_full = (
        df_f.groupby("Product_Category", as_index=False)
        .agg(
            Total_Demand_Units=("Demand_Units", "sum"),
            SKU_Count=("SKU", "nunique"),
        )
        .sort_values("Total_Demand_Units", ascending=False)
        .reset_index(drop=True)
    )
    total_filtered_demand = float(max(cat_full["Total_Demand_Units"].sum(), 1e-9))
    cat_full["Demand_Share_Pct"] = (cat_full["Total_Demand_Units"] / total_filtered_demand) * 100.0

    # Category Display Controls & Leading Category KPI
    ctrl_cat1, ctrl_cat2, ctrl_cat3 = st.columns([1.2, 1.0, 1.0])
    with ctrl_cat1:
        cat_view_opt = st.radio(
            "Category Ranking Scope",
            ["Top 10", "Top 15", "Top 20", "All Categories"],
            index=0,
            horizontal=True,
            key="cat_rank_scope",
        )
    lead_cat = cat_full.iloc[0]
    with ctrl_cat2:
        render_kpi_card(
            "Leading Product Category",
            str(lead_cat["Product_Category"]),
            f"{lead_cat['Demand_Share_Pct']:.2f}% of filtered demand ({fmt_compact(lead_cat['Total_Demand_Units'])} units | {int(lead_cat['SKU_Count'])} SKUs)",
            provenance="Actual Dataset",
            accent_color=PALETTE["navy"],
        )

    top_k_map = {"Top 10": 10, "Top 15": 15, "Top 20": 20, "All Categories": len(cat_full)}
    k_limit = min(top_k_map[cat_view_opt], len(cat_full))
    cat_disp = cat_full.head(k_limit).copy()
    top_k_share = float(cat_disp["Demand_Share_Pct"].sum())
    rem_share = max(0.0, 100.0 - top_k_share)

    with ctrl_cat3:
        render_kpi_card(
            f"{cat_view_opt} Concentration",
            f"{top_k_share:.1f}%",
            f"Remaining {len(cat_full) - k_limit} categories ('Other'): {rem_share:.1f}%"
            if len(cat_full) > k_limit
            else f"All {len(cat_full)} active categories displayed (100.0%)",
            provenance="Actual Dataset",
            accent_color=PALETTE["blue"],
        )

    st.markdown("<div style='height:0.5rem'></div>", unsafe_allow_html=True)

    # Main Redesigned Horizontal Bar Chart + Top vs Remaining Summary
    cat_chart_col, cat_other_col = st.columns([1.65, 1.0] if len(cat_full) > k_limit else [1.0, 0.001])
    with cat_chart_col:
        cat_plot = cat_disp.sort_values("Demand_Share_Pct", ascending=True)
        dyn_height = max(370, len(cat_plot) * 32 + 100)
        fig_cat_share = go.Figure(
            go.Bar(
                x=cat_plot["Demand_Share_Pct"],
                y=cat_plot["Product_Category"],
                orientation="h",
                marker=dict(
                    color=cat_plot["Demand_Share_Pct"],
                    colorscale=[[0.0, "#60A5FA"], [0.5, "#2563EB"], [1.0, "#172B4D"]],
                    showscale=False,
                ),
                text=cat_plot["Demand_Share_Pct"].map(lambda v: f"{v:.2f}%"),
                textposition="outside",
                customdata=np.stack(
                    [cat_plot["Total_Demand_Units"], cat_plot["SKU_Count"]], axis=-1
                ),
                hovertemplate=(
                    "<b>Product Category:</b> %{y}<br>"
                    "<b>Demand Share:</b> %{x:.2f}%<br>"
                    "<b>Total Demand Units:</b> %{customdata[0]:,.0f}<br>"
                    "<b>SKU Count:</b> %{customdata[1]:,}<extra></extra>"
                ),
            )
        )
        max_x_share = float(max(cat_plot["Demand_Share_Pct"].max(), 1.0))
        fig_cat_share.update_xaxes(range=[0, max_x_share * 1.18])
        style_plotly_fig(
            fig_cat_share,
            title=f"Demand Share by Product Category ({cat_view_opt})",
            xaxis_title="Demand Share (%)",
            yaxis_title="Product Category",
            height=dyn_height,
            show_legend=False,
        )
        st.plotly_chart(fig_cat_share, use_container_width=True)

    if len(cat_full) > k_limit:
        with cat_other_col:
            comp_other_df = pd.DataFrame(
                [
                    {
                        "Segment": f"{cat_view_opt} Categories ({k_limit})",
                        "Share_Pct": top_k_share,
                        "Units": float(cat_disp["Total_Demand_Units"].sum()),
                    },
                    {
                        "Segment": f"Other Categories ({len(cat_full) - k_limit})",
                        "Share_Pct": rem_share,
                        "Units": float(cat_full.iloc[k_limit:]["Total_Demand_Units"].sum()),
                    },
                ]
            )
            fig_other = go.Figure(
                go.Bar(
                    x=comp_other_df["Segment"],
                    y=comp_other_df["Share_Pct"],
                    marker_color=[PALETTE["navy"], "#94A3B8"],
                    text=comp_other_df["Share_Pct"].map(lambda v: f"{v:.1f}%"),
                    textposition="outside",
                    width=0.46,
                    customdata=comp_other_df["Units"],
                    hovertemplate="<b>%{x}</b><br>Share: %{y:.2f}%<br>Units: %{customdata:,.0f}<extra></extra>",
                )
            )
            fig_other.update_yaxes(range=[0, 112])
            style_plotly_fig(
                fig_other,
                title=f"{cat_view_opt} vs. Remaining ('Other')",
                xaxis_title="Category Group",
                yaxis_title="Demand Share (%)",
                height=dyn_height,
                show_legend=False,
            )
            st.plotly_chart(fig_other, use_container_width=True)

    top3_share = float(cat_full.head(3)["Demand_Share_Pct"].sum())
    render_insight_panel(
        what="Sorted horizontal ranking of product categories by percentage share of total filtered demand.",
        observation=f"{lead_cat['Product_Category']} leads all categories with {lead_cat['Demand_Share_Pct']:.2f}% of total demand ({fmt_num(lead_cat['Total_Demand_Units'])} units), and the top 3 categories capture {top3_share:.1f}% of volume.",
        implication="Demand is heavily concentrated in a few flagship categories while long-tail categories contribute fractional percentages.",
        action="Prioritize forecast accuracy monitoring, safety stock protection, and supplier capacity agreements on the top-ranked demand categories.",
    )

    # Warehouse & Top SKUs Row (Clean 2-Column Layout for 100% Zoom)
    nw_c1, nw_c2 = st.columns(2)
    with nw_c1:
        wh_d = (
            df_f.groupby("Warehouse", as_index=False)["Demand_Units"]
            .sum()
            .sort_values("Demand_Units", ascending=False)
        )
        fig5 = px.bar(wh_d, x="Warehouse", y="Demand_Units", text_auto=".2s", color_discrete_sequence=[PALETTE["blue"]])
        fig5.update_yaxes(range=[0, wh_d["Demand_Units"].max() * 1.18])
        style_plotly_fig(fig5, "Total Demand Volume by Warehouse", "Warehouse", "Total Units", height=360, show_legend=False)
        st.plotly_chart(fig5, use_container_width=True)

    with nw_c2:
        top_n_sku = st.radio("Top SKU Ranking", [10, 20], horizontal=True, key="dem_topn")
        top_s = (
            df_f.groupby("SKU", as_index=False)["Demand_Units"]
            .sum()
            .sort_values("Demand_Units", ascending=False)
            .head(top_n_sku)
            .sort_values("Demand_Units", ascending=True)
        )
        fig7 = px.bar(top_s, x="Demand_Units", y="SKU", orientation="h", color_discrete_sequence=[PALETTE["teal"]])
        style_plotly_fig(fig7, f"Top {top_n_sku} SKUs by Cumulative Demand", "Total Units", "SKU", height=320, show_legend=False)
        st.plotly_chart(fig7, use_container_width=True)

    # Section 4: Operational Drivers (Promo, Open/Closed, Holidays)
    render_section_header("4. Operational Drivers: Promotions, Warehouse Open Status & Holidays")
    c8, c9, c10 = st.columns(3)
    with c8:
        promo_df = df_f.groupby("Promo", as_index=False)["Demand_Units"].mean()
        promo_df["Promo_Label"] = promo_df["Promo"].map({0: "No Promo (0)", 1: "Active Promo (1)"}).fillna(promo_df["Promo"].astype(str))
        fig8 = px.bar(
            promo_df,
            x="Promo_Label",
            y="Demand_Units",
            text_auto=".1f",
            color="Promo_Label",
            color_discrete_sequence=["#94A3B8", PALETTE["blue"]],
        )
        fig8.update_yaxes(range=[0, max(promo_df["Demand_Units"].max(), 1) * 1.2])
        style_plotly_fig(fig8, "Mean Demand: Promo vs. Non-Promo", "", "Mean Demand Units", height=330, show_legend=False)
        st.plotly_chart(fig8, use_container_width=True)

    with c9:
        open_df = df_f.groupby("Open", as_index=False)["Demand_Units"].mean()
        open_df["Open_Label"] = open_df["Open"].map({0: "Closed (0)", 1: "Open (1)"}).fillna(open_df["Open"].astype(str))
        fig9 = px.bar(
            open_df,
            x="Open_Label",
            y="Demand_Units",
            text_auto=".1f",
            color="Open_Label",
            color_discrete_sequence=[PALETTE["critical"], PALETTE["success"]],
        )
        fig9.update_yaxes(range=[0, max(open_df["Demand_Units"].max(), 1) * 1.2])
        style_plotly_fig(fig9, "Mean Demand: Open vs. Closed Days", "", "Mean Demand Units", height=330, show_legend=False)
        st.plotly_chart(fig9, use_container_width=True)

    with c10:
        hol_df = df_f.copy()
        hol_df["Holiday_Flag"] = np.where(
            (hol_df["StateHoliday"].astype(str) != "0") | (hol_df["SchoolHoliday"] == 1),
            "State/School Holiday",
            "Regular Operating Day",
        )
        hol_agg = hol_df.groupby("Holiday_Flag", as_index=False)["Demand_Units"].mean()
        fig10 = px.bar(
            hol_agg,
            x="Holiday_Flag",
            y="Demand_Units",
            text_auto=".1f",
            color="Holiday_Flag",
            color_discrete_sequence=[PALETTE["navy"], PALETTE["warning"]],
        )
        fig10.update_yaxes(range=[0, max(hol_agg["Demand_Units"].max(), 1) * 1.2])
        style_plotly_fig(fig10, "Mean Demand: Holiday vs. Regular Day", "", "Mean Demand Units", height=330, show_legend=False)
        st.plotly_chart(fig10, use_container_width=True)

    p1_mean = float(df_f[df_f["Promo"] == 1]["Demand_Units"].mean()) if (df_f["Promo"] == 1).any() else 0.0
    p0_mean = float(df_f[df_f["Promo"] == 0]["Demand_Units"].mean()) if (df_f["Promo"] == 0).any() else 0.0
    lift_pct = ((p1_mean - p0_mean) / p0_mean * 100) if p0_mean > 0 else 0.0
    render_insight_panel(
        what="Comparison of average demand across promotional events, facility open/closed status, and holiday indicators.",
        observation=f"Promotional records average {p1_mean:.1f} units vs. {p0_mean:.1f} units without promo ({lift_pct:+.1f}% observed difference), while Closed days drop near zero.",
        implication="Observed association confirms strong predictive signal for Promo and Open flags, though observational comparisons alone do not prove standalone causality without controlling for seasonality.",
        action="Feed verified promotional calendars and facility closure schedules into the forecasting model ahead of replenishment cycles.",
    )

    # Section 5: Correlation Analysis
    render_section_header("5. Feature Correlation & Multicollinearity Analysis")
    corr_col1, corr_col2 = st.columns([1.3, 1.0])
    with corr_col1:
        num_cols = [c for c in ["Demand_Units", "Open", "Promo", "SchoolHoliday", "Petrol_price"] if c in df_f.columns]
        corr_mat = df_f[num_cols].corr().round(3)
        fig_corr = px.imshow(
            corr_mat,
            text_auto=True,
            color_continuous_scale="RdBu_r",
            zmin=-1,
            zmax=1,
            aspect="auto",
        )
        style_plotly_fig(fig_corr, "Pearson Correlation Matrix (Numeric Demand Drivers)", height=360, show_legend=False)
        st.plotly_chart(fig_corr, use_container_width=True)

    with corr_col2:
        st.markdown(
            """
            <div class="enterprise-card">
                <h4 style="margin-top:0; font-size:0.98rem;">Statistical Interpretation</h4>
                <p style="font-size:0.84rem; color:#334155; margin-bottom:0.55rem;">
                    <strong>Positive Correlation:</strong> <code>Open</code> and <code>Promo</code> correlate positively with <code>Demand_Units</code>, reflecting higher outbound volume during active operating and promotional windows.
                </p>
                <p style="font-size:0.84rem; color:#334155; margin-bottom:0.55rem;">
                    <strong>Correlation vs. Causation:</strong> Bivariate correlation measures linear co-movement, not isolated causal impact—promotional campaigns often coincide with seasonal demand peaks.
                </p>
                <p style="font-size:0.84rem; color:#334155; margin-bottom:0;">
                    <strong>Multicollinearity Handling:</strong> Engineered lag and rolling statistics (<code>RollingMean7</code>, <code>RollingMean14</code>, <code>SKU_Mean_Demand</code>) exhibit strong collinearity; tree-based ensembles (Random Forest, XGBoost) handle correlated predictors cleanly without unstable coefficient inflation.
                </p>
            </div>
            """,
            unsafe_allow_html=True,
        )
        img_corr = repo_root / "images" / "1. correlation_heatmap.png"
        if img_corr.exists():
            with st.expander("View Original Notebook Correlation Heatmap Asset"):
                st.image(str(img_corr), use_container_width=True)


# ==============================================================================
# 6. PAGE 3 — ML MODEL PERFORMANCE (GROUP 1 BENCHMARK ONLY)
# ==============================================================================
def render_page_ml_performance(
    dfs: Dict[str, pd.DataFrame],
    test_df: pd.DataFrame,
    test_diag: Dict[str, object],
    repo_root: Path,
) -> None:
    render_section_header(
        "Machine Learning Forecasting & Model Validation",
        "Chronological hold-out evaluation, feature engineering architecture, model selection rationale, and out-of-sample curve",
    )

    # A. Forecasting Pipeline Diagram (2 clean rows of 4 steps for 100% zoom)
    steps = [
        ("Step 1", "Historical Demand", "172,161 daily rows"),
        ("Step 2", "Cleaning & EDA", "Outliers & distributions"),
        ("Step 3", "Feature Engineering", "28 domain predictors"),
        ("Step 4", "Time-Based Split", "Cutoff: 2016-10-01"),
        ("Step 5", "Model Training", "4 candidate regressors"),
        ("Step 6", "Log-Space Eval", "R², RMSE, MAE, WAPE"),
        ("Step 7", "Model Selection", "Random Forest chosen"),
        ("Step 8", "Inventory Engine", "ABC, SS, ROP, EOQ"),
    ]
    p_row1 = st.columns(4)
    for i in range(4):
        num, name, desc = steps[i]
        with p_row1[i]:
            st.markdown(
                f"""
                <div class="pipeline-step">
                    <div class="pipeline-num">{num}</div>
                    <div class="pipeline-name">{name}</div>
                    <div class="pipeline-desc">{desc}</div>
                </div>
                """,
                unsafe_allow_html=True,
            )
    p_row2 = st.columns(4)
    for i in range(4, 8):
        num, name, desc = steps[i]
        with p_row2[i - 4]:
            st.markdown(
                f"""
                <div class="pipeline-step">
                    <div class="pipeline-num">{num}</div>
                    <div class="pipeline-name">{name}</div>
                    <div class="pipeline-desc">{desc}</div>
                </div>
                """,
                unsafe_allow_html=True,
            )

    st.markdown("<div style='height:0.65rem'></div>", unsafe_allow_html=True)

    # B. Dataset & Chronological Split Architecture
    b_col1, b_col2 = st.columns([1.2, 1.0])
    with b_col1:
        st.markdown(
            """
            <div class="enterprise-card">
                <h4 style="margin-top:0; font-size:0.98rem;">Chronological Train–Test Split Architecture</h4>
                <ul style="font-size:0.84rem; color:#334155; padding-left:1.2rem; margin-bottom:0.4rem;">
                    <li><strong>Total Dataset Observations:</strong> 172,161 SKU-warehouse daily records</li>
                    <li><strong>Chronological Cutoff Date:</strong> <code>2016-10-01</code> (Zero future leakage)</li>
                    <li><strong>Training Window:</strong> <code>2016-01-03</code> to <code>2016-09-30</code> (<strong>142,294</strong> records | 82.65%)</li>
                    <li><strong>Held-Out Testing Window:</strong> <code>2016-10-02</code> to <code>2016-11-23</code> (<strong>29,867</strong> records | 17.35%)</li>
                    <li><strong>Target Transformation:</strong> <code>Log_Demand_Units = log1p(Demand_Units)</code>; predictions inverted via <code>expm1()</code></li>
                </ul>
            </div>
            """,
            unsafe_allow_html=True,
        )
    with b_col2:
        st.markdown(
            """
            <div class="enterprise-card" style="border-left: 4px solid #14B8A6;">
                <h4 style="margin-top:0; font-size:0.98rem;">Why Time-Based Splitting Is Mandatory</h4>
                <p style="font-size:0.84rem; color:#334155; margin-bottom:0;">
                    Random train-test shuffling leaks future lag and rolling statistics (<code>Lag_1</code>, <code>RollingMean7</code>) into training folds, producing artificially inflated accuracy that fails in production. Enforcing a strict chronological cutoff (<code>2016-10-01</code>) alongside <code>TimeSeriesSplit</code> cross-validation mirrors real-world forward forecasting where only past demand is observable.
                </p>
            </div>
            """,
            unsafe_allow_html=True,
        )

    # C. Feature Engineering Showcase (3 + 2 grid for 100% zoom readability)
    render_section_header("Engineered Predictor Architecture (28 Features)")
    fe_groups = [
        ("Calendar (6)", ["Day", "Month", "Quarter", "Week", "DayOfWeek", "IsWeekend"], "Captures weekly shopping cycles & seasonal drift"),
        ("Autoregressive Lags (4)", ["Lag_1", "Lag_7", "Lag_14", "Lag_30"], "Encodes short-term momentum & same-day prior week persistence"),
        ("Rolling Windows (5)", ["RollingMean7", "RollingMean14", "RollingMean30", "RollingStd7", "RollingStd30"], "Smooths transient noise & quantifies local demand volatility"),
        ("Operational & Macro (5)", ["Open", "Promo", "StateHoliday", "SchoolHoliday", "Petrol_price"], "Captures store closures, promotional lifts & transport cost context"),
        ("SKU & Category Stats (8)", ["SKU_Mean_Demand", "SKU_Median_Demand", "SKU_Order_Frequency", "Category_Mean_Demand", "Category_Median_Demand", "+ Encoded Keys"], "Anchors item-level baseline scale across 2,117 heterogeneous SKUs"),
    ]
    fe_r1 = st.columns(3)
    for idx in range(3):
        g_title, feats, purpose = fe_groups[idx]
        with fe_r1[idx]:
            feat_html = "".join([f"<span style='display:inline-block; background:#F1F5F9; border:1px solid #CBD5E1; border-radius:5px; padding:2px 6px; margin:2px; font-size:0.75rem; font-family:monospace; color:#172B4D;'>{f}</span>" for f in feats])
            st.markdown(
                f"""
                <div class="enterprise-card">
                    <div style="font-weight:700; color:{PALETTE['navy']}; font-size:0.9rem; margin-bottom:0.4rem;">{g_title}</div>
                    <div style="margin-bottom:0.5rem;">{feat_html}</div>
                    <div style="font-size:0.79rem; color:{PALETTE['text_secondary']};">{purpose}</div>
                </div>
                """,
                unsafe_allow_html=True,
            )
    fe_r2 = st.columns(2)
    for idx in range(3, 5):
        g_title, feats, purpose = fe_groups[idx]
        with fe_r2[idx - 3]:
            feat_html = "".join([f"<span style='display:inline-block; background:#F1F5F9; border:1px solid #CBD5E1; border-radius:5px; padding:2px 6px; margin:2px; font-size:0.75rem; font-family:monospace; color:#172B4D;'>{f}</span>" for f in feats])
            st.markdown(
                f"""
                <div class="enterprise-card">
                    <div style="font-weight:700; color:{PALETTE['navy']}; font-size:0.9rem; margin-bottom:0.4rem;">{g_title}</div>
                    <div style="margin-bottom:0.5rem;">{feat_html}</div>
                    <div style="font-size:0.79rem; color:{PALETTE['text_secondary']};">{purpose}</div>
                </div>
                """,
                unsafe_allow_html=True,
            )

    # D. Candidate Model Comparison (Verified Log-Space Benchmark Only)
    render_section_header(
        "Forecasting Accuracy Benchmark (Verified Log-Transformed Space)",
        "Evaluated on held-out test set (29,867 records) in log1p(Demand_Units) target space",
    )

    model_bench = pd.DataFrame(
        [
            {"Model": "Tuned XGBoost", "R² (Log)": 0.9647, "RMSE (Log)": 0.3220, "MAE (Log)": 0.2485, "WAPE (Log %)": 5.43, "Role": "Runner-Up"},
            {"Model": "Random Forest", "R² (Log)": 0.9640, "RMSE (Log)": 0.3250, "MAE (Log)": 0.2474, "WAPE (Log %)": 5.40, "Role": "Selected Model"},
            {"Model": "Ridge Regression", "R² (Log)": 0.8434, "RMSE (Log)": 0.6779, "MAE (Log)": 0.5075, "WAPE (Log %)": 11.08, "Role": "Linear Baseline"},
            {"Model": "Linear Regression", "R² (Log)": 0.8434, "RMSE (Log)": 0.6779, "MAE (Log)": 0.5075, "WAPE (Log %)": 11.08, "Role": "Linear Baseline"},
        ]
    )

    mc1, mc2 = st.columns([1.15, 1.25])
    with mc1:
        st.dataframe(
            model_bench.style.format(
                {
                    "R² (Log)": "{:.4f}",
                    "RMSE (Log)": "{:.4f}",
                    "MAE (Log)": "{:.4f}",
                    "WAPE (Log %)": "{:.2f}%",
                }
            ),
            use_container_width=True,
            hide_index=True,
        )
        st.markdown(
            """
            <div class="enterprise-card" style="border-left: 4px solid #16A34A; margin-top:0.65rem;">
                <div style="font-weight:700; color:#172B4D; font-size:0.92rem; margin-bottom:0.35rem;">Model Selection Rationale: Random Forest vs. Tuned XGBoost</div>
                <p style="font-size:0.84rem; color:#334155; margin-bottom:0;">
                    Non-linear tree ensembles reduce log-MAE by <strong>51.3%</strong> compared to Ridge and Linear Regression (0.2474 vs. 0.5075), confirming strong non-linear interactions between <code>Open</code>, <code>Promo</code>, and lag features. Between the top two models, Tuned XGBoost holds a marginal +0.0007 edge in log-R² (0.9647 vs. 0.9640), whereas <strong>Random Forest achieves the lowest log-MAE (0.2474) and lowest log-WAPE (5.40%)</strong> with lower variance across multi-SKU regimes, making it the selected forecasting model.
                </p>
            </div>
            """,
            unsafe_allow_html=True,
        )

    with mc2:
        fig_m = make_subplots(
            rows=1,
            cols=2,
            subplot_titles=("R² Score (Log-Space)", "MAE & WAPE % (Log-Space)"),
            horizontal_spacing=0.14,
        )
        colors_m = [PALETTE["blue"], PALETTE["success"], "#94A3B8", "#CBD5E1"]
        fig_m.add_trace(
            go.Bar(
                x=model_bench["Model"],
                y=model_bench["R² (Log)"],
                marker_color=colors_m,
                text=model_bench["R² (Log)"].map(lambda x: f"{x:.4f}"),
                textposition="outside",
                showlegend=False,
            ),
            row=1,
            col=1,
        )
        fig_m.add_trace(
            go.Bar(
                x=model_bench["Model"],
                y=model_bench["MAE (Log)"],
                name="MAE (Log)",
                marker_color=PALETTE["navy"],
                text=model_bench["MAE (Log)"].map(lambda x: f"{x:.3f}"),
                textposition="outside",
            ),
            row=1,
            col=2,
        )
        fig_m.add_trace(
            go.Bar(
                x=model_bench["Model"],
                y=model_bench["WAPE (Log %)"],
                name="WAPE (Log %)",
                marker_color=PALETTE["teal"],
                text=model_bench["WAPE (Log %)"].map(lambda x: f"{x:.2f}%"),
                textposition="outside",
            ),
            row=1,
            col=2,
        )
        fig_m.update_yaxes(range=[0, 1.12], row=1, col=1)
        fig_m.update_yaxes(range=[0, 13.2], row=1, col=2)
        fig_m.update_layout(barmode="group")
        style_plotly_fig(fig_m, height=390, show_legend=True)
        st.plotly_chart(fig_m, use_container_width=True)

    # E. Out-of-Sample Actual vs. Predicted Demand Curve (Preserved)
    render_section_header(
        "Out-of-Sample Actual vs. Predicted Demand Curve (Held-Out Test Window)",
        f"Reconstructed strictly for Date >= 2016-10-01 ({test_diag['test_start']} to {test_diag['test_end']}) via inner join on Date × SKU × Warehouse × Product_Category",
    )

    ctrl1, ctrl2, ctrl3 = st.columns([1.2, 1.0, 1.2])
    with ctrl1:
        view_level = st.radio(
            "Aggregation Granularity",
            ["Overall Daily Aggregate", "Warehouse-Specific View", "SKU-Specific View"],
            horizontal=True,
            key="avp_granularity",
        )
    with ctrl2:
        sel_avp_wh = st.selectbox(
            "Select Warehouse",
            sorted(test_df["Warehouse"].unique().tolist()),
            disabled=(view_level != "Warehouse-Specific View"),
            key="avp_wh",
        )
    with ctrl3:
        top_test_skus = (
            test_df.groupby("SKU")["Demand_Units"]
            .sum()
            .sort_values(ascending=False)
            .index.tolist()
        )
        sel_avp_sku = st.selectbox(
            "Select SKU (Sorted by Test Volume)",
            top_test_skus,
            disabled=(view_level != "SKU-Specific View"),
            key="avp_sku",
        )

    if view_level == "Warehouse-Specific View":
        sub_test = test_df[test_df["Warehouse"] == sel_avp_wh].copy()
        scope_label = f"Warehouse {sel_avp_wh}"
    elif view_level == "SKU-Specific View":
        sub_test = test_df[test_df["SKU"] == sel_avp_sku].copy()
        scope_label = f"SKU {sel_avp_sku}"
    else:
        sub_test = test_df.copy()
        scope_label = "All Warehouses & SKUs (Network Total)"

    ts_avp = (
        sub_test.groupby("Date", as_index=False)[["Demand_Units", "Forecasted_Demand"]]
        .sum()
        .sort_values("Date")
    )

    fig_avp = go.Figure()
    fig_avp.add_trace(
        go.Scatter(
            x=ts_avp["Date"],
            y=ts_avp["Demand_Units"],
            mode="lines+markers",
            name="Actual Demand (Units)",
            line=dict(color=PALETTE["navy"], width=2.4),
            marker=dict(size=5),
        )
    )
    fig_avp.add_trace(
        go.Scatter(
            x=ts_avp["Date"],
            y=ts_avp["Forecasted_Demand"],
            mode="lines+markers",
            name="Random Forest Predicted (Units)",
            line=dict(color=PALETTE["teal"], width=2.2, dash="dash"),
            marker=dict(size=5),
        )
    )
    style_plotly_fig(
        fig_avp,
        title=f"Out-of-Sample Actual vs. Random Forest Forecast — {scope_label}",
        xaxis_title="Held-Out Test Date",
        yaxis_title="Demand Units",
        height=410,
    )
    fig_avp.update_xaxes(rangeslider_visible=True)
    st.plotly_chart(fig_avp, use_container_width=True)

    render_insight_panel(
        what=f"Chronological comparison of observed daily demand vs. out-of-sample Random Forest predictions for {scope_label}.",
        observation=f"Across {len(ts_avp)} held-out test days ({test_diag['merged_rows']:,} matched records), Random Forest closely tracks weekly demand surges and closure troughs.",
        implication="Forecasts reliably anticipate cyclical replenishment patterns without phase lag, supporting downstream safety stock and ROP sizing.",
        action="Use predicted daily demand trajectories to parameterize dynamic ROP and safety stock buffers.",
    )

    # Diagnostic Sub-Charts: Scatter (45-deg), Residuals, Error Distribution
    diag_c1, diag_c2, diag_c3 = st.columns(3)
    with diag_c1:
        sample_sc = sub_test.sample(min(len(sub_test), 4000), random_state=42)
        max_axis = float(max(sample_sc["Demand_Units"].max(), sample_sc["Forecasted_Demand"].max(), 1))
        fig_sc = px.scatter(
            sample_sc,
            x="Demand_Units",
            y="Forecasted_Demand",
            opacity=0.45,
            color_discrete_sequence=[PALETTE["blue"]],
        )
        fig_sc.add_trace(
            go.Scatter(
                x=[0, max_axis],
                y=[0, max_axis],
                mode="lines",
                name="Ideal 45° Line (y = x)",
                line=dict(color=PALETTE["critical"], dash="dash", width=1.8),
            )
        )
        style_plotly_fig(fig_sc, "Actual vs. Predicted Scatter (45° Line)", "Actual Units", "Predicted Units", height=350)
        st.plotly_chart(fig_sc, use_container_width=True)

    with diag_c2:
        fig_res_sc = px.scatter(
            sample_sc,
            x="Forecasted_Demand",
            y="Residual",
            opacity=0.45,
            color_discrete_sequence=[PALETTE["navy"]],
        )
        fig_res_sc.add_hline(y=0, line_dash="dash", line_color=PALETTE["critical"])
        style_plotly_fig(
            fig_res_sc,
            "Residuals vs. Predicted Demand",
            "Predicted Demand (Units)",
            "Residual (Actual − Predicted)",
            height=350,
            show_legend=False,
        )
        st.plotly_chart(fig_res_sc, use_container_width=True)

    with diag_c3:
        p1, p99 = np.percentile(sub_test["Residual"], [1, 99])
        res_clip = sub_test[(sub_test["Residual"] >= p1) & (sub_test["Residual"] <= p99)]
        fig_err = px.histogram(
            res_clip,
            x="Residual",
            nbins=45,
            color_discrete_sequence=[PALETTE["teal"]],
        )
        fig_err.add_vline(
            x=float(sub_test["Residual"].mean()),
            line_dash="dash",
            line_color=PALETTE["critical"],
            annotation_text=f"Mean: {sub_test['Residual'].mean():.2f}",
        )
        style_plotly_fig(
            fig_err,
            "Forecast Residual Distribution (1st–99th Pct)",
            "Residual = Actual − Predicted (Units)",
            "Record Count",
            height=350,
            show_legend=False,
        )
        st.plotly_chart(fig_err, use_container_width=True)

    img_kde = repo_root / "images" / "3. actual_vs_predicted_rf.png"
    if img_kde.exists():
        with st.expander("Supplementary Diagnostic: Original Notebook Log-Space KDE Distribution"):
            st.image(str(img_kde), use_container_width=True)

    # F. Feature Importance
    render_section_header(
        "Random Forest Feature Importance",
        "Gini impurity-based reliance ranking (measures model reliance, not standalone causal effect)",
    )

    fi_data = pd.DataFrame(
        [
            {"Feature": "Open", "Importance_Pct": 62.13, "Category": "Operational", "Description": "Binary warehouse operating flag (0 = closed, 1 = open)"},
            {"Feature": "SKU_Mean_Demand", "Importance_Pct": 30.96, "Category": "SKU Baseline", "Description": "Historical mean demand velocity per SKU"},
            {"Feature": "SKU_Median_Demand", "Importance_Pct": 5.65, "Category": "SKU Baseline", "Description": "Robust median demand anchor resistant to promo spikes"},
            {"Feature": "Promo", "Importance_Pct": 0.49, "Category": "Operational", "Description": "Active promotional campaign indicator"},
            {"Feature": "Week", "Importance_Pct": 0.07, "Category": "Calendar", "Description": "ISO calendar week capturing seasonal progression"},
            {"Feature": "Remaining 23 Features Combined", "Importance_Pct": 0.70, "Category": "Lags / Rolling / Macro", "Description": "Fine-grained lag, rolling std/mean, day-of-week & holiday adjustments"},
        ]
    )

    fi_c1, fi_c2 = st.columns([1.25, 1.0])
    with fi_c1:
        fi_sorted = fi_data.sort_values("Importance_Pct", ascending=True)
        fig_fi = px.bar(
            fi_sorted,
            x="Importance_Pct",
            y="Feature",
            orientation="h",
            text=fi_sorted["Importance_Pct"].map(lambda v: f"{v:.2f}%"),
            color="Category",
            color_discrete_sequence=[PALETTE["navy"], PALETTE["blue"], PALETTE["teal"], "#6366F1"],
        )
        fig_fi.update_xaxes(range=[0, 74])
        style_plotly_fig(fig_fi, "Random Forest Split Importance Contribution (%)", "Relative Importance (%)", "Predictor", height=365)
        st.plotly_chart(fig_fi, use_container_width=True)

    with fi_c2:
        st.dataframe(fi_data[["Feature", "Importance_Pct", "Description"]], use_container_width=True, hide_index=True)
        img_fi = repo_root / "images" / "4. feature_importance.png"
        if img_fi.exists():
            with st.expander("View Full Top-15 Notebook Feature Importance Chart"):
                st.image(str(img_fi), use_container_width=True)


# ==============================================================================
# 7. PAGE 4 — INVENTORY OPTIMIZATION
# ==============================================================================
def render_page_inventory_optimization(dfs: Dict[str, pd.DataFrame]) -> None:
    sku_df = dfs["sku_master"].copy()

    render_section_header(
        "Multi-Echelon Inventory Optimization Engine",
        "Translating demand velocity and lead-time uncertainty into ABC tiers, Safety Stock, Reorder Points, and EOQ policies",
    )

    # A. Overview KPI Cards (3 + 3 grid so cards stay wide & crisp at 100% zoom)
    moq_gt_eoq_pct = (
        (sku_df["MOQ"] > sku_df["EOQ"]).mean() * 100
        if all(c in sku_df.columns for c in ["MOQ", "EOQ"])
        else np.nan
    )

    r1 = st.columns(3)
    with r1[0]:
        render_kpi_card("SKUs Analysed", f"{len(sku_df):,}", "Master catalog scope", "Actual Dataset", PALETTE["navy"])
    with r1[1]:
        render_kpi_card("Total Annual Demand", fmt_compact(sku_df["Annual_Demand"].sum()), f"Exact: {fmt_num(sku_df['Annual_Demand'].sum())} units", "Actual Dataset", PALETTE["blue"])
    with r1[2]:
        render_kpi_card("Annual Consumption Value", fmt_compact(sku_df["Annual_Consumption_Value"].sum()), "Annual Demand × Unit Cost", "Actual Dataset", PALETTE["teal"])

    st.markdown("<div style='height:0.6rem'></div>", unsafe_allow_html=True)
    r2 = st.columns(3)
    with r2[0]:
        render_kpi_card("Average Safety Stock", fmt_num(sku_df["Safety_Stock"].mean(), 1), "ABC Z-buffered units", "Calculated Scenario", PALETTE["teal"])
    with r2[1]:
        render_kpi_card("Average Reorder Point", fmt_num(sku_df["Reorder_Point"].mean(), 1), "Lead-time demand + Safety Stock", "Calculated Scenario", PALETTE["warning"])
    with r2[2]:
        render_kpi_card("MOQ > EOQ Constraint Rate", f"{moq_gt_eoq_pct:.1f}%", f"Avg EOQ: {fmt_num(sku_df['EOQ'].mean(), 1)} units", "Calculated Scenario", PALETTE["overstock"])

    st.markdown("<div style='height:0.75rem'></div>", unsafe_allow_html=True)
    tab_abc, tab_ss, tab_rop, tab_eoq, tab_sim = st.tabs(
        [
            "1. ABC Pareto Analysis",
            "2. Safety Stock Policy",
            "3. Reorder Point (ROP)",
            "4. EOQ & MOQ Constraints",
            "5. Interactive EOQ Trade-Off & Depletion Curves",
        ]
    )

    # TAB 1: ABC ANALYSIS
    with tab_abc:
        st.markdown(
            """
            <div class="formula-box">
                Annual Consumption Value = Annual Demand (D) × Unit Cost (C)
            </div>
            """,
            unsafe_allow_html=True,
        )
        abc_grp = (
            sku_df.groupby("ABC_Category", as_index=False)
            .agg(
                SKU_Count=("SKU", "count"),
                Annual_Demand=("Annual_Demand", "sum"),
                Annual_Consumption_Value=("Annual_Consumption_Value", "sum"),
            )
            .sort_values("ABC_Category")
        )
        abc_grp["SKU_Share_%"] = abc_grp["SKU_Count"] / abc_grp["SKU_Count"].sum() * 100
        abc_grp["Value_Share_%"] = (
            abc_grp["Annual_Consumption_Value"] / abc_grp["Annual_Consumption_Value"].sum() * 100
        )

        a_c1, a_c2 = st.columns([1.0, 1.35])
        with a_c1:
            st.dataframe(
                abc_grp.style.format(
                    {
                        "SKU_Count": "{:,}",
                        "Annual_Demand": "{:,.0f}",
                        "Annual_Consumption_Value": "{:,.2f}",
                        "SKU_Share_%": "{:.2f}%",
                        "Value_Share_%": "{:.2f}%",
                    }
                ),
                use_container_width=True,
                hide_index=True,
            )
            fig_abc_comp = go.Figure()
            fig_abc_comp.add_trace(
                go.Bar(
                    x=abc_grp["ABC_Category"],
                    y=abc_grp["SKU_Share_%"],
                    name="SKU Count Share (%)",
                    marker_color=PALETTE["blue"],
                    text=abc_grp["SKU_Share_%"].map(lambda v: f"{v:.1f}%"),
                    textposition="outside",
                )
            )
            fig_abc_comp.add_trace(
                go.Bar(
                    x=abc_grp["ABC_Category"],
                    y=abc_grp["Value_Share_%"],
                    name="Consumption Value Share (%)",
                    marker_color=PALETTE["navy"],
                    text=abc_grp["Value_Share_%"].map(lambda v: f"{v:.1f}%"),
                    textposition="outside",
                )
            )
            fig_abc_comp.update_layout(barmode="group")
            fig_abc_comp.update_yaxes(range=[0, 95])
            style_plotly_fig(fig_abc_comp, "SKU Share vs. Consumption Value Share", "ABC Tier", "Percentage (%)", height=330)
            st.plotly_chart(fig_abc_comp, use_container_width=True)

        with a_c2:
            pareto_df = sku_df.sort_values("Annual_Consumption_Value", ascending=False).reset_index(drop=True)
            pareto_df["Rank"] = np.arange(1, len(pareto_df) + 1)
            pareto_df["SKU_Cum_Pct"] = pareto_df["Rank"] / len(pareto_df) * 100
            pareto_df["Val_Cum_Pct"] = (
                pareto_df["Annual_Consumption_Value"].cumsum()
                / pareto_df["Annual_Consumption_Value"].sum()
                * 100
            )
            idx_sample = np.unique(np.linspace(0, len(pareto_df) - 1, min(600, len(pareto_df)), dtype=int))
            p_sub = pareto_df.iloc[idx_sample]

            fig_pareto = go.Figure()
            fig_pareto.add_trace(
                go.Scatter(
                    x=p_sub["SKU_Cum_Pct"],
                    y=p_sub["Val_Cum_Pct"],
                    mode="lines",
                    name="Cumulative Value Curve",
                    fill="tozeroy",
                    fillcolor="rgba(59, 130, 246, 0.12)",
                    line=dict(color=PALETTE["navy"], width=2.8),
                )
            )
            fig_pareto.add_hline(y=80, line_dash="dash", line_color=PALETTE["critical"], annotation_text="80% Value Threshold")
            fig_pareto.add_hline(y=95, line_dash="dot", line_color=PALETTE["warning"], annotation_text="95% Value Threshold")
            style_plotly_fig(
                fig_pareto,
                "ABC Cumulative Pareto Concentration Curve",
                "Cumulative Percentage of SKUs (%)",
                "Cumulative Consumption Value (%)",
                height=460,
            )
            st.plotly_chart(fig_pareto, use_container_width=True)

        a_row = abc_grp[abc_grp["ABC_Category"] == "A"].iloc[0]
        render_insight_panel(
            what="Empirical Pareto distribution ranking all 2,117 SKUs by Annual Consumption Value.",
            observation=f"Class A ({int(a_row['SKU_Count']):,} SKUs, {a_row['SKU_Share_%']:.1f}% of catalog) accounts for {a_row['Value_Share_%']:.1f}% of total annual consumption value.",
            implication="Uniform inventory rules waste management effort on low-value Class C items while under-protecting high-revenue Class A items.",
            action="Apply tight continuous review and 99% CSL to Class A, periodic review (95% CSL) to Class B, and automated bulk rules (90% CSL) to Class C.",
        )

    # TAB 2: SAFETY STOCK
    with tab_ss:
        st.markdown(
            """
            <div class="formula-box">
                Safety Stock (SS) = Z × σ_daily_demand × √(Lead_Time_Days) &nbsp;|&nbsp; Policies: Class A = 99% (Z=2.33), Class B = 95% (Z=1.65), Class C = 90% (Z=1.28)
            </div>
            """,
            unsafe_allow_html=True,
        )
        s1, s2 = st.columns(2)
        with s1:
            fig_ss_box = px.box(
                sku_df,
                x="ABC_Category",
                y="Safety_Stock",
                color="ABC_Category",
                color_discrete_map=ABC_COLORS,
                category_orders={"ABC_Category": ["A", "B", "C"]},
            )
            style_plotly_fig(fig_ss_box, "Safety Stock Distribution by ABC Tier", "ABC Category", "Safety Stock (Units)", height=360, show_legend=False)
            st.plotly_chart(fig_ss_box, use_container_width=True)

        with s2:
            top20_ss = sku_df.sort_values("Safety_Stock", ascending=False).head(20).sort_values("Safety_Stock", ascending=True)
            fig_ss_top = px.bar(
                top20_ss,
                x="Safety_Stock",
                y="SKU",
                orientation="h",
                color="ABC_Category",
                color_discrete_map=ABC_COLORS,
            )
            style_plotly_fig(fig_ss_top, "Top 20 SKUs Requiring Highest Safety Stock", "Safety Stock (Units)", "SKU", height=360)
            st.plotly_chart(fig_ss_top, use_container_width=True)

        s3, s4 = st.columns(2)
        with s3:
            fig_ss_var = px.scatter(
                sku_df,
                x="Demand_Std_Dev",
                y="Safety_Stock",
                color="ABC_Category",
                color_discrete_map=ABC_COLORS,
                opacity=0.65,
                hover_data=["SKU", "Lead_Time_Days"],
            )
            style_plotly_fig(fig_ss_var, "Daily Demand Volatility (σ) vs. Safety Stock", "Daily Demand Std Dev (Units)", "Safety Stock (Units)", height=350)
            st.plotly_chart(fig_ss_var, use_container_width=True)

        with s4:
            fig_ss_lt = px.scatter(
                sku_df,
                x="Lead_Time_Days",
                y="Safety_Stock",
                color="ABC_Category",
                color_discrete_map=ABC_COLORS,
                opacity=0.65,
                hover_data=["SKU", "Demand_Std_Dev"],
            )
            style_plotly_fig(fig_ss_lt, "Supplier Lead Time vs. Safety Stock", "Lead Time (Days)", "Safety Stock (Units)", height=350)
            st.plotly_chart(fig_ss_lt, use_container_width=True)

        render_insight_panel(
            what="Safety stock buffers across ABC tiers as a function of daily demand standard deviation and square-root lead time.",
            observation=f"Class A SKUs hold a mean safety buffer of {sku_df[sku_df['ABC_Category']=='A']['Safety_Stock'].mean():.1f} units vs. {sku_df[sku_df['ABC_Category']=='C']['Safety_Stock'].mean():.1f} units for Class C.",
            implication="Formula assumes independent, stationary daily demand and deterministic supplier lead times; high demand volatility (σ) scales buffers linearly.",
            action="Reduce safety stock capital on high-buffer Class A items by qualifying shorter-lead-time suppliers or improving demand forecast precision.",
        )

    # TAB 3: REORDER POINT
    with tab_rop:
        st.markdown(
            """
            <div class="formula-box">
                Reorder Point (ROP) = (Avg_Daily_Demand × Lead_Time_Days) + Safety_Stock
            </div>
            """,
            unsafe_allow_html=True,
        )
        r_c1, r_c2 = st.columns(2)
        with r_c1:
            rop_abc = sku_df.groupby("ABC_Category", as_index=False)["Reorder_Point"].mean().sort_values("ABC_Category")
            fig_rop_bar = px.bar(
                rop_abc,
                x="ABC_Category",
                y="Reorder_Point",
                color="ABC_Category",
                color_discrete_map=ABC_COLORS,
                text_auto=".1f",
            )
            fig_rop_bar.update_yaxes(range=[0, rop_abc["Reorder_Point"].max() * 1.18])
            style_plotly_fig(fig_rop_bar, "Average Reorder Point by ABC Category", "ABC Category", "Mean ROP (Units)", height=360, show_legend=False)
            st.plotly_chart(fig_rop_bar, use_container_width=True)

        with r_c2:
            top20_rop = sku_df.sort_values("Reorder_Point", ascending=False).head(20).sort_values("Reorder_Point", ascending=True)
            fig_rop_top = px.bar(
                top20_rop,
                x="Reorder_Point",
                y="SKU",
                orientation="h",
                color="ABC_Category",
                color_discrete_map=ABC_COLORS,
            )
            style_plotly_fig(fig_rop_top, "Top 20 SKUs by Reorder Point (ROP)", "Reorder Point (Units)", "SKU", height=360)
            st.plotly_chart(fig_rop_top, use_container_width=True)

        fig_rop_sc = px.scatter(
            sku_df,
            x="Avg_Daily_Demand",
            y="Reorder_Point",
            color="Lead_Time_Days",
            color_continuous_scale="Blues",
            opacity=0.7,
            hover_data=["SKU", "ABC_Category", "Safety_Stock"],
        )
        style_plotly_fig(fig_rop_sc, "Average Daily Demand vs. Reorder Point (Colored by Lead Time)", "Average Daily Demand (Units/Day)", "Reorder Point (Units)", height=350, show_legend=False)
        st.plotly_chart(fig_rop_sc, use_container_width=True)

        render_insight_panel(
            what="Reorder Point thresholds combining expected lead-time consumption with protective safety stock.",
            observation=f"Network-wide ROP averages {sku_df['Reorder_Point'].mean():.1f} units (median {sku_df['Reorder_Point'].median():.1f} units), driven jointly by daily velocity and lead time.",
            implication="A high ROP simply indicates high lead-time demand volume—it does NOT mean a SKU is understocked unless Current Stock falls at or below ROP.",
            action="Trigger replenishment order reviews whenever warehouse inventory position crosses below the SKU-specific ROP threshold.",
        )

    # TAB 4: EOQ & MOQ CONSTRAINTS
    with tab_eoq:
        st.markdown(
            """
            <div class="formula-box">
                Economic Order Quantity (EOQ) = √( (2 × Annual_Demand × Ordering_Cost) / Holding_Cost_Per_Unit_Year )
            </div>
            """,
            unsafe_allow_html=True,
        )
        e1, e2 = st.columns(2)
        with e1:
            top20_eoq = sku_df.sort_values("EOQ", ascending=False).head(20).sort_values("EOQ", ascending=True)
            fig_eoq_top = px.bar(
                top20_eoq,
                x="EOQ",
                y="SKU",
                orientation="h",
                color="ABC_Category",
                color_discrete_map=ABC_COLORS,
            )
            style_plotly_fig(fig_eoq_top, "Top 20 SKUs by Optimal EOQ", "EOQ (Units)", "SKU", height=360)
            st.plotly_chart(fig_eoq_top, use_container_width=True)

        with e2:
            fig_eoq_moq = px.scatter(
                sku_df,
                x="EOQ",
                y="MOQ",
                color="ABC_Category",
                color_discrete_map=ABC_COLORS,
                opacity=0.65,
                hover_data=["SKU", "Supplier_ID", "Annual_Demand"],
            )
            max_em = float(max(sku_df["EOQ"].max(), sku_df["MOQ"].max(), 1))
            fig_eoq_moq.add_trace(
                go.Scatter(
                    x=[0, max_em],
                    y=[0, max_em],
                    mode="lines",
                    name="MOQ = EOQ Parity",
                    line=dict(color=PALETTE["critical"], dash="dash"),
                )
            )
            style_plotly_fig(fig_eoq_moq, "Supplier MOQ vs. Optimal EOQ (Above Line = MOQ Constrained)", "Calculated EOQ (Units)", "Supplier MOQ (Units)", height=360)
            st.plotly_chart(fig_eoq_moq, use_container_width=True)

        render_insight_panel(
            what="Classical Wilson EOQ lot sizes compared against contractual supplier Minimum Order Quantities (MOQ).",
            observation=f"{moq_gt_eoq_pct:.1f}% of SKUs ({int((sku_df['MOQ'] > sku_df['EOQ']).sum()):,} items) have Supplier MOQ > EOQ, forcing larger-than-optimal replenishment batches.",
            implication="Ordering above EOQ shifts items up the right side of the holding cost curve, explaining the 24.77% cost gap between MOQ baseline and EOQ scenario.",
            action="Target supplier MOQ renegotiation or blanket-order call-offs on Class A and B items where MOQ severely exceeds EOQ.",
        )

    # TAB 5: INTERACTIVE EOQ TRADE-OFF & DEPLETION SIMULATION
    with tab_sim:
        top6_skus = sku_df.sort_values("Annual_Consumption_Value", ascending=False)["SKU"].tolist()
        sel_sim_sku = st.selectbox(
            "Select SKU for Cost Trade-Off & Depletion Simulation (Default: Highest Annual Value SKU)",
            top6_skus,
            index=0,
            key="opt_sim_sku",
        )
        row_s = sku_df[sku_df["SKU"] == sel_sim_sku].iloc[0]

        D = float(row_s["Annual_Demand"])
        S = float(row_s.get("Ordering_Cost", 500.0))
        H = float(max(row_s.get("Holding_Cost_Per_Unit_Year", 10.0), 1e-6))
        eoq_val = float(row_s["EOQ"])
        moq_val = float(row_s.get("MOQ", eoq_val))
        rop_val = float(row_s["Reorder_Point"])
        ss_val = float(row_s["Safety_Stock"])
        d_daily = float(max(row_s["Avg_Daily_Demand"], 0.1))
        lt_days = int(max(round(float(row_s["Lead_Time_Days"])), 1))

        sim_c1, sim_c2 = st.columns(2)

        with sim_c1:
            q_max = max(eoq_val * 2.6, moq_val * 1.25, 20.0)
            q_grid = np.linspace(max(1.0, eoq_val * 0.15), q_max, 180)
            ord_cost = (D / q_grid) * S
            hold_cost = (q_grid / 2.0) * H
            tot_cost = ord_cost + hold_cost
            min_tot_cost = (D / eoq_val) * S + (eoq_val / 2.0) * H

            fig_trade = go.Figure()
            fig_trade.add_trace(go.Scatter(x=q_grid, y=ord_cost, mode="lines", name="Ordering Cost (D/Q)·S", line=dict(color=PALETTE["blue"], width=2)))
            fig_trade.add_trace(go.Scatter(x=q_grid, y=hold_cost, mode="lines", name="Holding Cost (Q/2)·H", line=dict(color=PALETTE["teal"], width=2)))
            fig_trade.add_trace(go.Scatter(x=q_grid, y=tot_cost, mode="lines", name="Total Relevant Cost", line=dict(color=PALETTE["navy"], width=3)))
            fig_trade.add_trace(
                go.Scatter(
                    x=[eoq_val],
                    y=[min_tot_cost],
                    mode="markers+text",
                    name=f"Optimal EOQ ({eoq_val:,.0f})",
                    marker=dict(color=PALETTE["success"], size=11, symbol="diamond"),
                    text=[f"EOQ: {eoq_val:,.0f}<br>Min Cost: {min_tot_cost:,.0f}"],
                    textposition="top center",
                )
            )
            if moq_val > eoq_val:
                moq_cost = (D / moq_val) * S + (moq_val / 2.0) * H
                fig_trade.add_trace(
                    go.Scatter(
                        x=[moq_val],
                        y=[moq_cost],
                        mode="markers",
                        name=f"Supplier MOQ ({moq_val:,.0f})",
                        marker=dict(color=PALETTE["critical"], size=10, symbol="x"),
                    )
                )
            style_plotly_fig(
                fig_trade,
                f"EOQ Cost Trade-Off Curve — {sel_sim_sku}",
                "Order Quantity Q (Units)",
                "Annual Relevant Cost",
                height=400,
            )
            st.plotly_chart(fig_trade, use_container_width=True)

        with sim_c2:
            init_stock = rop_val + eoq_val
            reorder_day = max(0.0, (init_stock - rop_val) / d_daily)
            delivery_day = reorder_day + lt_days
            horizon = max(int(np.ceil(delivery_day + (eoq_val / d_daily) * 0.85)), lt_days + 10)

            days = np.linspace(0, horizon, 300)
            stock_traj = []
            for t in days:
                if t < delivery_day:
                    lvl = max(0.0, init_stock - d_daily * t)
                else:
                    lvl = max(0.0, (init_stock - d_daily * delivery_day) + eoq_val - d_daily * (t - delivery_day))
                stock_traj.append(lvl)

            fig_dep = go.Figure()
            fig_dep.add_trace(
                go.Scatter(
                    x=days,
                    y=stock_traj,
                    mode="lines",
                    name="Simulated Inventory Level",
                    line=dict(color=PALETTE["navy"], width=2.8),
                )
            )
            fig_dep.add_hline(y=rop_val, line_dash="dash", line_color=PALETTE["warning"], annotation_text=f"ROP ({rop_val:,.0f})")
            fig_dep.add_hline(y=ss_val, line_dash="dot", line_color=PALETTE["critical"], annotation_text=f"Safety Stock ({ss_val:,.0f})")
            fig_dep.add_vline(x=reorder_day, line_dash="dash", line_color=PALETTE["blue"], annotation_text=f"Order (Day {reorder_day:.1f})")
            fig_dep.add_vline(x=delivery_day, line_dash="dash", line_color=PALETTE["success"], annotation_text=f"Delivery (Day {delivery_day:.1f})")

            style_plotly_fig(
                fig_dep,
                f"Theoretical Depletion Simulation — {sel_sim_sku}",
                "Simulated Operating Days (Initial Stock = ROP + EOQ)",
                "Inventory Units",
                height=400,
            )
            st.plotly_chart(fig_dep, use_container_width=True)

        render_insight_panel(
            what=f"Left: Classical EOQ cost minimization curve for {sel_sim_sku}. Right: Theoretical deterministic depletion curve starting at ROP + EOQ ({init_stock:,.0f} units).",
            observation=f"Optimal EOQ = {eoq_val:,.0f} units (min relevant cost {min_tot_cost:,.0f}); order triggers at Day {reorder_day:.1f} upon hitting ROP ({rop_val:,.0f} units) and arrives at Day {delivery_day:.1f} after {lt_days}-day lead time.",
            implication=f"Safety Stock ({ss_val:,.0f} units) remains intact under average demand and absorbs upward demand surges during the {lt_days}-day lead-time window.",
            action="Note: Depletion curve is a theoretical simulation (not observed daily stock logs); use it to verify lead-time coverage before altering ROP.",
        )


# ==============================================================================
# 8. PAGE 5 — WAREHOUSE CONTROL TOWER
# ==============================================================================
def render_page_warehouse_control_tower(dfs: Dict[str, pd.DataFrame]) -> None:
    alerts = dfs["alerts_enriched"].copy()

    render_section_header(
        "Multi-Warehouse Operations Control Tower",
        "Facility-level stock health, replenishment backlog prioritization, overstock exposure, and inter-warehouse redistribution candidates",
    )

    warehouses = sorted(alerts["Warehouse"].unique().tolist())
    wh_cols = st.columns(len(warehouses))

    wh_stats_list = []
    for idx, wh in enumerate(warehouses):
        sub = alerts[alerts["Warehouse"] == wh]
        n_rec = len(sub)
        cur_stk = float(sub["Current_Stock"].sum())
        tot_rop = float(sub["Reorder_Point"].sum())
        crit_n = int((sub["Extended_Status"] == "Critical / Understock").sum())
        warn_n = int((sub["Extended_Status"] == "Warning").sum())
        hlth_n = int((sub["Extended_Status"] == "Healthy").sum())
        over_n = int((sub["Extended_Status"] == "Overstock").sum())
        gap_u = float(sub["Stock_Gap_to_ROP"].sum())
        exc_u = float(sub["Excess_Above_ROP_EOQ"].sum())
        alert_pct = (crit_n + warn_n + over_n) / max(n_rec, 1) * 100

        wh_stats_list.append(
            {
                "Warehouse": wh,
                "Records": n_rec,
                "Current_Stock": cur_stk,
                "Total_ROP": tot_rop,
                "Critical": crit_n,
                "Warning": warn_n,
                "Healthy": hlth_n,
                "Overstock": over_n,
                "Units_to_ROP": gap_u,
                "Excess_Units": exc_u,
                "Alert_Pct": alert_pct,
            }
        )

        with wh_cols[idx]:
            st.markdown(
                f"""
                <div class="kpi-card" style="border-top: 3px solid {PALETTE['navy']};">
                    <div class="kpi-top">
                        <span class="kpi-label" style="font-size:0.95rem; color:{PALETTE['navy']};">{wh}</span>
                        <span class="kpi-tag tag-actual">{n_rec:,} SKUs</span>
                    </div>
                    <div style="font-size:0.82rem; color:#334155; margin-bottom:0.45rem;">
                        Stock: <strong>{fmt_compact(cur_stk)}</strong> | ROP: <strong>{fmt_compact(tot_rop)}</strong>
                    </div>
                    <div style="display:flex; flex-wrap:wrap; gap:0.3rem; margin-bottom:0.5rem;">
                        <span class="status-pill status-critical">Crit: {crit_n}</span>
                        <span class="status-pill status-warning">Warn: {warn_n}</span>
                        <span class="status-pill status-healthy">OK: {hlth_n}</span>
                        <span class="status-pill status-overstock">Over: {over_n}</span>
                    </div>
                    <div class="kpi-footer">
                        Gap to ROP: <strong>{fmt_num(gap_u)}</strong> units<br>
                        Excess (&gt;ROP+EOQ): <strong>{fmt_num(exc_u)}</strong> units<br>
                        Total Alert Rate: <strong>{alert_pct:.1f}%</strong>
                    </div>
                </div>
                """,
                unsafe_allow_html=True,
            )

    wh_stats_df = pd.DataFrame(wh_stats_list)
    st.markdown("<div style='height:0.9rem'></div>", unsafe_allow_html=True)

    c1, c2 = st.columns([1.15, 1.0])
    with c1:
        status_order = ["Critical / Understock", "Warning", "Healthy", "Overstock"]
        melted = wh_stats_df.melt(
            id_vars=["Warehouse"],
            value_vars=["Critical", "Warning", "Healthy", "Overstock"],
            var_name="Status",
            value_name="Count",
        )
        melted["Status"] = melted["Status"].replace({"Critical": "Critical / Understock"})
        fig_stack = px.bar(
            melted,
            x="Warehouse",
            y="Count",
            color="Status",
            barmode="stack",
            color_discrete_map=STATUS_COLORS,
            category_orders={"Status": status_order},
        )
        style_plotly_fig(fig_stack, "Extended 4-Tier Inventory Health by Warehouse", "Warehouse", "SKU Count", height=370)
        st.plotly_chart(fig_stack, use_container_width=True)

    with c2:
        heat_mode = st.radio("Heatmap Metric", ["SKU Count", "Row %"], horizontal=True, key="wh_heat_mode")
        piv = pd.crosstab(alerts["Warehouse"], alerts["Extended_Status"])
        for col in status_order:
            if col not in piv.columns:
                piv[col] = 0
        piv = piv[status_order]
        if heat_mode == "Row %":
            piv_disp = piv.div(piv.sum(axis=1), axis=0) * 100
            txt_fmt = ".1f"
        else:
            piv_disp = piv
            txt_fmt = "d"

        fig_hm = px.imshow(
            piv_disp,
            text_auto=txt_fmt,
            color_continuous_scale="YlOrRd",
            aspect="auto",
        )
        style_plotly_fig(fig_hm, f"Warehouse Risk Heatmap ({heat_mode})", "Inventory Status", "Warehouse", height=325, show_legend=False)
        st.plotly_chart(fig_hm, use_container_width=True)

    rep_rank = wh_stats_df.sort_values("Units_to_ROP", ascending=True)
    fig_rep = px.bar(
        rep_rank,
        x="Units_to_ROP",
        y="Warehouse",
        orientation="h",
        text_auto=".2s",
        color_discrete_sequence=[PALETTE["critical"]],
    )
    fig_rep.update_xaxes(range=[0, rep_rank["Units_to_ROP"].max() * 1.16])
    style_plotly_fig(
        fig_rep,
        "Replenishment Burden Ranking (Units Required to Reach ROP)",
        "Stock Gap to ROP (Units)",
        "Warehouse",
        height=290,
        show_legend=False,
    )
    st.plotly_chart(fig_rep, use_container_width=True)

    top_rep_wh = wh_stats_df.sort_values("Units_to_ROP", ascending=False).iloc[0]
    render_insight_panel(
        what="Cross-warehouse inventory health breakdown, risk concentration heatmap, and cumulative units required to restore ROP.",
        observation=f"{top_rep_wh['Warehouse']} carries the largest replenishment backlog ({fmt_num(top_rep_wh['Units_to_ROP'])} units across {int(top_rep_wh['Critical'])} Critical SKUs).",
        implication="Note: Units_to_Replenish measures the immediate deficit below ROP—actual PO quantities must also incorporate EOQ, supplier MOQ, and open in-transit orders.",
        action=f"Dispatch prioritized replenishment review schedules to {top_rep_wh['Warehouse']} while preserving the distinction between 4-tier extended and 3-tier baseline rules.",
        border_color=PALETTE["critical"],
    )

    # Overstock & Redistribution
    render_section_header(
        "Overstock Exposure & Cross-Warehouse Redistribution Candidates",
        "Overstock heuristic: Current_Stock > ROP + EOQ (flags working-capital excess, not proven obsolescence)",
    )

    ov_c1, ov_c2 = st.columns([1.0, 1.35])
    with ov_c1:
        top_over_skus = (
            alerts[alerts["Extended_Status"] == "Overstock"]
            .sort_values("Excess_Above_ROP_EOQ", ascending=False)
            .head(12)
            .sort_values("Excess_Above_ROP_EOQ", ascending=True)
        )
        top_over_skus["Label"] = top_over_skus["SKU"] + " (" + top_over_skus["Warehouse"] + ")"
        fig_ov = px.bar(
            top_over_skus,
            x="Excess_Above_ROP_EOQ",
            y="Label",
            orientation="h",
            color_discrete_sequence=[PALETTE["overstock"]],
        )
        style_plotly_fig(fig_ov, "Top 12 Overstocked SKU-Warehouse Positions", "Excess Units Above (ROP + EOQ)", "SKU (Warehouse)", height=365, show_legend=False)
        st.plotly_chart(fig_ov, use_container_width=True)

    with ov_c2:
        over_df = alerts[alerts["Extended_Status"] == "Overstock"][
            ["SKU", "Warehouse", "Current_Stock", "Reorder_Point", "EOQ", "Excess_Above_ROP_EOQ"]
        ].rename(
            columns={
                "Warehouse": "Donor_Warehouse",
                "Current_Stock": "Donor_Stock",
                "Excess_Above_ROP_EOQ": "Available_Excess",
            }
        )
        crit_df = alerts[alerts["Extended_Status"] == "Critical / Understock"][
            ["SKU", "Warehouse", "Current_Stock", "Reorder_Point", "Stock_Gap_to_ROP"]
        ].rename(
            columns={
                "Warehouse": "Receiver_Warehouse",
                "Current_Stock": "Receiver_Stock",
                "Stock_Gap_to_ROP": "Receiver_Gap",
            }
        )
        redist = over_df.merge(crit_df, on="SKU", how="inner")
        redist = redist[redist["Donor_Warehouse"] != redist["Receiver_Warehouse"]].copy()
        if not redist.empty:
            redist["Transferable_Units"] = np.minimum(redist["Available_Excess"], redist["Receiver_Gap"])
            redist = redist.sort_values("Transferable_Units", ascending=False)
            st.markdown(
                f"**Lateral Transfer Opportunities Identified:** **{len(redist):,}** SKU pairs where a donor warehouse holds excess above `ROP + EOQ` while a sister facility is below `ROP`."
            )
            st.dataframe(
                redist[
                    [
                        "SKU",
                        "Donor_Warehouse",
                        "Available_Excess",
                        "Receiver_Warehouse",
                        "Receiver_Gap",
                        "Transferable_Units",
                    ]
                ].head(15),
                use_container_width=True,
                hide_index=True,
            )
        else:
            st.info("No direct same-SKU Overstock-to-Critical transfer pairs found across warehouses.")

    # Interactive Warehouse Inventory Alerts Table
    render_section_header(
        "Warehouse Inventory Alerts Action Table",
        "Evaluated on Current_Stock (preserving notebook alert logic distinct from Reserved_Stock); sorted by highest Stock Gap to ROP",
    )

    t_f1, t_f2, t_f3 = st.columns([1.0, 1.1, 1.2])
    with t_f1:
        f_wh_alert = st.multiselect(
            "Filter Warehouses",
            warehouses,
            default=warehouses,
            key="alert_wh_ms",
        )
    with t_f2:
        all_statuses = ["Critical / Understock", "Warning", "Healthy", "Overstock"]
        f_st_alert = st.multiselect(
            "Filter Inventory Status",
            all_statuses,
            default=["Critical / Understock", "Warning", "Overstock"],
            key="alert_st_ms",
        )
    with t_f3:
        search_sku_txt = st.text_input("Search SKU ID", placeholder="e.g., Product_0012", key="alert_sku_search")

    tbl = alerts[
        alerts["Warehouse"].isin(f_wh_alert) & alerts["Extended_Status"].isin(f_st_alert)
    ].copy()
    if search_sku_txt.strip():
        tbl = tbl[tbl["SKU"].str.contains(search_sku_txt.strip(), case=False, na=False)]

    tbl = tbl.sort_values(["Stock_Gap_to_ROP", "Excess_Above_ROP_EOQ"], ascending=[False, False])

    display_cols = [
        c
        for c in [
            "Warehouse",
            "SKU",
            "ABC_Category",
            "Current_Stock",
            "Reserved_Stock",
            "Safety_Stock",
            "Reorder_Point",
            "EOQ",
            "Extended_Status",
            "Stock_Gap_to_ROP",
            "Excess_Above_ROP_EOQ",
            "Replenishment_Alert",
        ]
        if c in tbl.columns
    ]
    st.dataframe(tbl[display_cols], use_container_width=True, hide_index=True, height=380)

    csv_bytes = tbl[display_cols].to_csv(index=False).encode("utf-8")
    st.download_button(
        label=f"Download Filtered Warehouse Alerts CSV ({len(tbl):,} rows)",
        data=csv_bytes,
        file_name="filtered_warehouse_inventory_alerts.csv",
        mime="text/csv",
    )


# ==============================================================================
# 9. PAGE 6 — PROCUREMENT ANALYTICS (REDESIGNED KRALJIC MATRIX)
# ==============================================================================
def render_page_procurement_analytics(dfs: Dict[str, pd.DataFrame]) -> None:
    sku_df = dfs["sku_master"].copy()

    render_section_header(
        "Procurement Strategy & Supplier Risk Analytics",
        "Kraljic portfolio segmentation, supplier reliability diagnostics, lead-time risk, and differentiated inventory policies",
    )

    risk_col = resolve_col(sku_df, ["Supply_Risk_Score", "Supply_Risk"])
    prof_col = resolve_col(sku_df, ["Profit_Impact_Score", "Profit_Impact"])

    # G. Four Kraljic Category Summary KPI Cards
    k_counts = sku_df["Kraljic_Category"].value_counts()
    total_k = len(sku_df)
    k_kpi_cols = st.columns(4)
    k_specs = [
        ("Strategic SKUs", int(k_counts.get("Strategic", 0)), "#EF4444", "High Profit Impact • High Supply Risk"),
        ("Leverage SKUs", int(k_counts.get("Leverage", 0)), "#3B82F6", "High Profit Impact • Low Supply Risk"),
        ("Bottleneck SKUs", int(k_counts.get("Bottleneck", 0)), "#F59E0B", "Low Profit Impact • High Supply Risk"),
        ("Non-Critical SKUs", int(k_counts.get("Non-Critical", 0)), "#14B8A6", "Low Profit Impact • Low Supply Risk"),
    ]
    for i, (k_lbl, k_val, k_col, k_desc) in enumerate(k_specs):
        with k_kpi_cols[i]:
            render_kpi_card(
                k_lbl,
                f"{k_val:,} ({k_val / total_k * 100:.1f}%)",
                k_desc,
                provenance="Actual Dataset",
                accent_color=k_col,
            )

    st.markdown("<div style='height:0.65rem'></div>", unsafe_allow_html=True)

    # A & B. Redesigned Four-Quadrant Kraljic Strategic Procurement Matrix
    f_kcat = st.multiselect(
        "Filter Kraljic Quadrants",
        ["Strategic", "Leverage", "Bottleneck", "Non-Critical"],
        default=["Strategic", "Leverage", "Bottleneck", "Non-Critical"],
        key="kraljic_ms",
    )
    k_sub = sku_df[sku_df["Kraljic_Category"].isin(f_kcat)].copy()

    if risk_col and prof_col:
        # Exact MinMaxScaler threshold from Inventory_Optimization.ipynb = 0.5 on both axes
        x_thresh = 0.50
        y_thresh = 0.50

        fig_k = go.Figure()

        # Subtle quadrant shading rectangles behind scatter points
        quad_shapes = [
            # Upper Left: Leverage
            dict(type="rect", x0=-0.03, x1=x_thresh, y0=y_thresh, y1=1.06, fillcolor="rgba(59, 130, 246, 0.06)", line=dict(width=0), layer="below"),
            # Upper Right: Strategic
            dict(type="rect", x0=x_thresh, x1=1.03, y0=y_thresh, y1=1.06, fillcolor="rgba(239, 68, 68, 0.06)", line=dict(width=0), layer="below"),
            # Lower Left: Non-Critical
            dict(type="rect", x0=-0.03, x1=x_thresh, y0=-0.05, y1=y_thresh, fillcolor="rgba(20, 184, 166, 0.06)", line=dict(width=0), layer="below"),
            # Lower Right: Bottleneck
            dict(type="rect", x0=x_thresh, x1=1.03, y0=-0.05, y1=y_thresh, fillcolor="rgba(245, 158, 11, 0.06)", line=dict(width=0), layer="below"),
        ]
        fig_k.update_layout(shapes=quad_shapes)

        # Plot each Kraljic category cleanly in fixed order with rich hover template
        for cat_name in ["Strategic", "Leverage", "Bottleneck", "Non-Critical"]:
            cat_df = k_sub[k_sub["Kraljic_Category"] == cat_name]
            if cat_df.empty:
                continue
            abc_vals = cat_df["ABC_Category"].fillna("N/A").to_numpy()
            acv_vals = cat_df["Annual_Consumption_Value"].fillna(0.0).to_numpy()
            rel_vals = cat_df["Supplier_Reliability"].fillna(0.0).to_numpy()
            lt_vals = cat_df["Lead_Time_Days"].fillna(0).to_numpy()

            custom_arr = np.column_stack([abc_vals, acv_vals, rel_vals, lt_vals])
            fig_k.add_trace(
                go.Scatter(
                    x=cat_df[risk_col],
                    y=cat_df[prof_col],
                    mode="markers",
                    name=f"{cat_name} ({len(cat_df):,})",
                    marker=dict(
                        color=KRALJIC_COLORS[cat_name],
                        size=7,
                        opacity=0.78,
                        line=dict(width=0.5, color="#FFFFFF"),
                    ),
                    text=cat_df["SKU"],
                    customdata=custom_arr,
                    hovertemplate=(
                        "<b>SKU:</b> %{text}<br>"
                        f"<b>Kraljic Category:</b> {cat_name}<br>"
                        "<b>Supply Risk Score:</b> %{x:.3f}<br>"
                        "<b>Profit Impact Score:</b> %{y:.3f}<br>"
                        "<b>ABC Category:</b> %{customdata[0]}<br>"
                        "<b>Annual Consumption Value:</b> %{customdata[1]:,.0f}<br>"
                        "<b>Supplier Reliability:</b> %{customdata[2]:.3f}<br>"
                        "<b>Lead Time:</b> %{customdata[3]:.0f} days<extra></extra>"
                    ),
                )
            )

        # Vertical & Horizontal Threshold Lines at 0.50
        fig_k.add_vline(x=x_thresh, line_dash="dash", line_color="#475569", line_width=1.8)
        fig_k.add_hline(y=y_thresh, line_dash="dash", line_color="#475569", line_width=1.8)

        style_plotly_fig(
            fig_k,
            title="Kraljic Strategic Procurement Matrix — Supply Risk vs. Profit Impact",
            xaxis_title="Supply Risk Score (Normalized 0–1 | Threshold = 0.50)",
            yaxis_title="Profit Impact Score (Normalized 0–1 | Threshold = 0.50)",
            height=520,
            show_legend=True,
        )

        # Quadrant Labels Positioned in Clear Free Space
        quad_labels = [
            dict(
                x=0.015,
                y=1.03,
                xref="x",
                yref="y",
                xanchor="left",
                yanchor="top",
                text="<b>LEVERAGE</b><br><span style='font-size:11px; color:#475569;'>High Profit Impact | Low Supply Risk</span>",
                showarrow=False,
                bgcolor="rgba(255,255,255,0.85)",
                bordercolor="#BFDBFE",
                borderwidth=1,
                borderpad=5,
                font=dict(color="#1D4ED8", size=12),
            ),
            dict(
                x=0.985,
                y=1.03,
                xref="x",
                yref="y",
                xanchor="right",
                yanchor="top",
                text="<b>STRATEGIC</b><br><span style='font-size:11px; color:#475569;'>High Profit Impact | High Supply Risk</span>",
                showarrow=False,
                bgcolor="rgba(255,255,255,0.85)",
                bordercolor="#FECACA",
                borderwidth=1,
                borderpad=5,
                font=dict(color="#DC2626", size=12),
            ),
            dict(
                x=0.015,
                y=0.46,
                xref="x",
                yref="y",
                xanchor="left",
                yanchor="top",
                text="<b>NON-CRITICAL</b><br><span style='font-size:11px; color:#475569;'>Low Profit Impact | Low Supply Risk</span>",
                showarrow=False,
                bgcolor="rgba(255,255,255,0.88)",
                bordercolor="#99F6E4",
                borderwidth=1,
                borderpad=5,
                font=dict(color="#0F766E", size=12),
            ),
            dict(
                x=0.985,
                y=0.46,
                xref="x",
                yref="y",
                xanchor="right",
                yanchor="top",
                text="<b>BOTTLENECK</b><br><span style='font-size:11px; color:#475569;'>Low Profit Impact | High Supply Risk</span>",
                showarrow=False,
                bgcolor="rgba(255,255,255,0.88)",
                bordercolor="#FDE68A",
                borderwidth=1,
                borderpad=5,
                font=dict(color="#B45309", size=12),
            ),
        ]
        for ql in quad_labels:
            fig_k.add_annotation(**ql)

        fig_k.update_xaxes(range=[-0.03, 1.03], dtick=0.2)
        fig_k.update_yaxes(range=[-0.05, 1.06], dtick=0.2)
        st.plotly_chart(fig_k, use_container_width=True)

    # H. What Does This Matrix Tell Us? (Quadrant Strategy Cards + Data-Backed Insights)
    render_section_header(
        "What Does This Matrix Tell Us?",
        "Actionable procurement differentiation across the four Kraljic quadrants",
    )

    q_c1, q_c2 = st.columns(2)
    quad_cards = [
        (
            "Strategic (High Profit Impact | High Supply Risk)",
            int(k_counts.get("Strategic", 0)),
            "#EF4444",
            "Long-term supplier partnerships, dual-sourcing contingencies, executive SLA governance, and tight safety buffers.",
        ),
        (
            "Leverage (High Profit Impact | Low Supply Risk)",
            int(k_counts.get("Leverage", 0)),
            "#3B82F6",
            "Competitive multi-vendor tendering, volume price consolidation, and negotiating lower supplier MOQs toward EOQ.",
        ),
        (
            "Bottleneck (Low Profit Impact | High Supply Risk)",
            int(k_counts.get("Bottleneck", 0)),
            "#F59E0B",
            "Elevated protective safety stock buffers, secondary vendor qualification, and proactive lead-time tracking.",
        ),
        (
            "Non-Critical (Low Profit Impact | Low Supply Risk)",
            int(k_counts.get("Non-Critical", 0)),
            "#14B8A6",
            "Automated ROP/EOQ replenishment, catalog standardization, and minimal administrative ordering overhead.",
        ),
    ]
    for i, (q_title, q_cnt, q_col, q_strat) in enumerate(quad_cards):
        with (q_c1 if i % 2 == 0 else q_c2):
            st.markdown(
                f"""
                <div class="enterprise-card" style="border-left: 4px solid {q_col};">
                    <div style="display:flex; justify-content:space-between; font-weight:700; color:{PALETTE['navy']}; font-size:0.93rem; margin-bottom:0.3rem;">
                        <span>{q_title}</span>
                        <span style="color:{q_col};">{q_cnt:,} SKUs ({q_cnt / total_k * 100:.1f}%)</span>
                    </div>
                    <div style="font-size:0.84rem; color:#334155;"><strong>Procurement Strategy:</strong> {q_strat}</div>
                </div>
                """,
                unsafe_allow_html=True,
            )

    high_risk_total = int(k_counts.get("Strategic", 0) + k_counts.get("Bottleneck", 0))
    render_insight_panel(
        what="Portfolio distribution across Supply Risk and Profit Impact axes separated at the 0.50 normalized threshold.",
        observation=f"Non-Critical dominates with {int(k_counts.get('Non-Critical', 0)):,} SKUs (64.5%), whereas {high_risk_total:,} SKUs ({high_risk_total / total_k * 100:.1f}%) sit in high-supply-risk quadrants (80 Strategic + 451 Bottleneck).",
        implication="High-risk SKUs require supply continuity safeguards rather than pure unit-cost squeezing, while Leverage SKUs (220 items) offer immediate commercial negotiation upside.",
        action="Focus supplier diversification on the 451 Bottleneck SKUs, establish strategic alliances for the 80 Strategic SKUs, and automate the 1,366 Non-Critical SKUs.",
    )

    # C. Supplier Analytics & Policy Alignment
    render_section_header("Supplier Reliability, Lead Time & Policy Alignment")
    s1, s2, s3 = st.columns(3)
    with s1:
        fig_rel = px.histogram(
            sku_df,
            x="Supplier_Reliability",
            nbins=25,
            color="Kraljic_Category",
            color_discrete_map=KRALJIC_COLORS,
        )
        style_plotly_fig(fig_rel, "Supplier Reliability Distribution", "Supplier Reliability Score", "SKU Count", height=350)
        st.plotly_chart(fig_rel, use_container_width=True)

    with s2:
        fig_lt = px.box(
            sku_df,
            x="Kraljic_Category",
            y="Lead_Time_Days",
            color="Kraljic_Category",
            color_discrete_map=KRALJIC_COLORS,
        )
        style_plotly_fig(fig_lt, "Lead Time Distribution by Kraljic Quadrant", "Kraljic Category", "Lead Time (Days)", height=350, show_legend=False)
        st.plotly_chart(fig_lt, use_container_width=True)

    with s3:
        pol_col = resolve_col(sku_df, ["Recommended_Policy", "Inventory_Policy"])
        if pol_col:
            pol_agg = sku_df.groupby(["Kraljic_Category", pol_col]).size().reset_index(name="Count")
            fig_pol = px.bar(
                pol_agg,
                x="Kraljic_Category",
                y="Count",
                color=pol_col,
                barmode="stack",
                color_discrete_sequence=[PALETTE["navy"], PALETTE["blue"], PALETTE["teal"], PALETTE["warning"], "#6366F1"],
            )
            style_plotly_fig(fig_pol, "Inventory Policy Mapping by Quadrant", "Kraljic Category", "SKU Count", height=350)
            st.plotly_chart(fig_pol, use_container_width=True)


# ==============================================================================
# 10. PAGE 7 — SKU DECISION CENTER
# ==============================================================================
def render_page_sku_decision_center(dfs: Dict[str, pd.DataFrame], test_df: pd.DataFrame) -> None:
    alerts = dfs["alerts_enriched"].copy()

    render_section_header(
        "SKU-Warehouse Decision Center",
        "Granular drill-down combining demand dynamics, inventory thresholds, supplier constraints, and rule-based operational guidance",
    )

    f1, f2, f3, f4, f5 = st.columns([1.0, 0.9, 1.0, 1.0, 1.3])
    with f1:
        sel_wh = st.selectbox("Warehouse", sorted(alerts["Warehouse"].unique().tolist()), key="dc_wh")
    with f2:
        sel_abc = st.selectbox("ABC Tier", ["All", "A", "B", "C"], key="dc_abc")
    with f3:
        sel_kral = st.selectbox(
            "Kraljic Quadrant",
            ["All", "Strategic", "Leverage", "Bottleneck", "Non-Critical"],
            key="dc_kral",
        )
    with f4:
        sel_stat = st.selectbox(
            "Inventory Status",
            ["All", "Critical / Understock", "Warning", "Healthy", "Overstock"],
            key="dc_stat",
        )

    sub = alerts[alerts["Warehouse"] == sel_wh].copy()
    if sel_abc != "All":
        sub = sub[sub["ABC_Category"] == sel_abc]
    if sel_kral != "All":
        sub = sub[sub["Kraljic_Category"] == sel_kral]
    if sel_stat != "All":
        sub = sub[sub["Extended_Status"] == sel_stat]

    if sub.empty:
        st.warning("No SKU records match the selected warehouse and attribute filters. Broaden one of the filters above.")
        return

    sub = sub.sort_values("Annual_Consumption_Value", ascending=False)
    with f5:
        sel_sku = st.selectbox("Select Target SKU", sub["SKU"].tolist(), key="dc_sku")

    rec = sub[sub["SKU"] == sel_sku].iloc[0]
    status = str(rec["Extended_Status"])
    status_cls = {
        "Critical / Understock": "status-critical",
        "Warning": "status-warning",
        "Healthy": "status-healthy",
        "Overstock": "status-overstock",
    }.get(status, "status-healthy")

    # 2x2 Grid of Detail Cards for Clean 100% Zoom Readability
    dc_r1 = st.columns(2)
    with dc_r1[0]:
        st.markdown(
            f"""
            <div class="enterprise-card">
                <div style="font-weight:700; color:{PALETTE['navy']}; margin-bottom:0.45rem;">1. Product Profile</div>
                <div style="font-size:0.85rem; line-height:1.65;">
                    <strong>SKU:</strong> {rec['SKU']} &nbsp;|&nbsp; <strong>Warehouse:</strong> {rec['Warehouse']}<br>
                    <strong>Category:</strong> {rec.get('Product_Category', 'N/A')} &nbsp;|&nbsp; <strong>ABC Class:</strong> {rec.get('ABC_Category', 'N/A')}<br>
                    <strong>Unit Cost:</strong> {fmt_num(rec.get('Unit_Cost', np.nan), 2)} &nbsp;|&nbsp; <strong>Annual Value:</strong> {fmt_num(rec.get('Annual_Consumption_Value', np.nan), 0)}
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )
    with dc_r1[1]:
        sku_test = test_df[(test_df["SKU"] == sel_sku) & (test_df["Warehouse"] == sel_wh)]
        fc_test_sum = float(sku_test["Forecasted_Demand"].sum()) if not sku_test.empty else np.nan
        act_test_sum = float(sku_test["Demand_Units"].sum()) if not sku_test.empty else np.nan
        st.markdown(
            f"""
            <div class="enterprise-card">
                <div style="font-weight:700; color:{PALETTE['navy']}; margin-bottom:0.45rem;">2. Demand Profile</div>
                <div style="font-size:0.85rem; line-height:1.65;">
                    <strong>Annual Demand:</strong> {fmt_num(rec.get('Annual_Demand', np.nan))} units &nbsp;|&nbsp; <strong>Avg Daily:</strong> {fmt_num(rec.get('Avg_Daily_Demand', np.nan), 2)} / day<br>
                    <strong>Daily Std Dev (σ):</strong> {fmt_num(rec.get('Demand_Std_Dev', np.nan), 2)} units<br>
                    <strong>Test Window Actual:</strong> {fmt_num(act_test_sum)} units &nbsp;|&nbsp; <strong>Test RF Forecast:</strong> {fmt_num(fc_test_sum)} units
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    dc_r2 = st.columns(2)
    cur_stk = float(rec["Current_Stock"])
    res_stk = float(rec.get("Reserved_Stock", 0))
    ss_v = float(rec["Safety_Stock"])
    rop_v = float(rec["Reorder_Point"])
    eoq_v = float(rec["EOQ"])
    pol_val = rec.get("Recommended_Policy", rec.get("Inventory_Policy", "Standard Policy"))

    with dc_r2[0]:
        st.markdown(
            f"""
            <div class="enterprise-card">
                <div style="font-weight:700; color:{PALETTE['navy']}; margin-bottom:0.45rem;">3. Inventory Position</div>
                <div style="font-size:0.85rem; line-height:1.65;">
                    <strong>Status:</strong> <span class="status-pill {status_cls}">{status}</span> &nbsp;|&nbsp; <strong>Current Stock:</strong> {fmt_num(cur_stk)} units<br>
                    <strong>Reserved Stock:</strong> {fmt_num(res_stk)} units &nbsp;|&nbsp; <strong>Safety Stock:</strong> {fmt_num(ss_v)} units<br>
                    <strong>Reorder Point (ROP):</strong> {fmt_num(rop_v)} units &nbsp;|&nbsp; <strong>Optimal EOQ:</strong> {fmt_num(eoq_v)} units
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )
    with dc_r2[1]:
        st.markdown(
            f"""
            <div class="enterprise-card">
                <div style="font-weight:700; color:{PALETTE['navy']}; margin-bottom:0.45rem;">4. Procurement & Policy</div>
                <div style="font-size:0.85rem; line-height:1.65;">
                    <strong>Supplier ID:</strong> {rec.get('Supplier_ID', 'N/A')} &nbsp;|&nbsp; <strong>Reliability:</strong> {fmt_num(rec.get('Supplier_Reliability', np.nan), 3)}<br>
                    <strong>Lead Time:</strong> {fmt_num(rec.get('Lead_Time_Days', np.nan))} days &nbsp;|&nbsp; <strong>Supplier MOQ:</strong> {fmt_num(rec.get('MOQ', np.nan))} units<br>
                    <strong>Kraljic Tier:</strong> {rec.get('Kraljic_Category', 'N/A')} &nbsp;|&nbsp; <strong>Policy:</strong> {pol_val}
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    v_c1, v_c2 = st.columns([1.35, 1.0])
    with v_c1:
        net_avail = max(0.0, cur_stk - res_stk)
        levels_df = pd.DataFrame(
            [
                {"Metric": "Overstock Ceiling (ROP + EOQ)", "Units": rop_v + eoq_v, "Color": PALETTE["overstock"]},
                {"Metric": "Reorder Point (ROP)", "Units": rop_v, "Color": PALETTE["warning"]},
                {"Metric": "Safety Stock Buffer", "Units": ss_v, "Color": PALETTE["teal"]},
                {"Metric": "Net Unreserved Stock", "Units": net_avail, "Color": "#64748B"},
                {"Metric": "Current On-Hand Stock", "Units": cur_stk, "Color": STATUS_COLORS.get(status, PALETTE["blue"])},
            ]
        )
        max_lvl = float(max(levels_df["Units"].max(), 1.0))
        fig_lvl = go.Figure(
            go.Bar(
                x=levels_df["Units"],
                y=levels_df["Metric"],
                orientation="h",
                marker_color=levels_df["Color"],
                text=levels_df["Units"].map(lambda v: f"{v:,.0f} units"),
                textposition="outside",
            )
        )
        fig_lvl.update_xaxes(range=[0, max_lvl * 1.22])
        style_plotly_fig(
            fig_lvl,
            f"Inventory Threshold Benchmark — {sel_sku} at {sel_wh}",
            "Quantity (Units)",
            "",
            height=340,
            show_legend=False,
        )
        st.plotly_chart(fig_lvl, use_container_width=True)

    with v_c2:
        gap_v = float(rec["Stock_Gap_to_ROP"])
        exc_v = float(rec["Excess_Above_ROP_EOQ"])
        moq_v = float(rec.get("MOQ", eoq_v))
        lt_v = float(rec.get("Lead_Time_Days", 0))

        if status == "Critical / Understock":
            obs_txt = f"Current on-hand stock ({cur_stk:,.0f} units) is {gap_v:,.0f} units below ROP ({rop_v:,.0f} units), exposing the {lt_v:.0f}-day replenishment window to stockout risk."
            act_txt = f"Initiate immediate replenishment review. Evaluate ordering against EOQ ({eoq_v:,.0f} units), supplier MOQ ({moq_v:,.0f} units), and potential sister-warehouse excess before releasing a PO."
            box_col = PALETTE["critical"]
        elif status == "Warning":
            obs_txt = f"Current stock ({cur_stk:,.0f} units) sits in the early-warning band (ROP {rop_v:,.0f} to 1.2×ROP {1.2*rop_v:,.0f} units)."
            act_txt = f"Place on active watch list, verify open supplier purchase orders, and prepare requisition sizing aligned with EOQ ({eoq_v:,.0f}) / MOQ ({moq_v:,.0f})."
            box_col = PALETTE["warning"]
        elif status == "Overstock":
            obs_txt = f"Current stock ({cur_stk:,.0f} units) exceeds the ROP + EOQ threshold ({rop_v + eoq_v:,.0f} units) by {exc_v:,.0f} units."
            act_txt = "Pause discretionary replenishment orders at this facility and check sister warehouses for Critical deficits on the same SKU for lateral rebalancing."
            box_col = PALETTE["overstock"]
        else:
            obs_txt = f"Current stock ({cur_stk:,.0f} units) sits comfortably between 1.2×ROP ({1.2*rop_v:,.0f} units) and ROP + EOQ ({rop_v + eoq_v:,.0f} units)."
            act_txt = f"Maintain standard automated monitoring under the '{pol_val}' policy with no manual intervention required."
            box_col = PALETTE["success"]

        st.markdown(
            f"""
            <div class="enterprise-card" style="border-left: 5px solid {box_col};">
                <div style="font-size:0.76rem; font-weight:700; text-transform:uppercase; color:{box_col}; letter-spacing:0.04em;">
                    Rule-Based Decision Support Guidance
                </div>
                <h4 style="margin:0.25rem 0 0.6rem 0; font-size:1.05rem;">Current Situation: {status}</h4>
                <p style="font-size:0.85rem; color:#334155; margin-bottom:0.6rem;">
                    <strong>Observation:</strong> {obs_txt}
                </p>
                <p style="font-size:0.85rem; color:#172B4D; margin-bottom:0.65rem;">
                    <strong>Recommended Action:</strong> {act_txt}
                </p>
                <div style="font-size:0.76rem; color:#64748B; border-top:1px solid #E2E8F0; padding-top:0.45rem;">
                    Deterministic policy recommendation derived from exported OR thresholds — not an autonomous PO generator.
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )


# ==============================================================================
# 11. PAGE 8 — METHODOLOGY & INSIGHTS
# ==============================================================================
def render_page_methodology_insights(validation: Dict[str, object], test_diag: Dict[str, object]) -> None:
    render_section_header(
        "System Architecture, Mathematical Reference & Interview Guide",
        "Complete technical documentation, formula definitions, interview-ready Q&A, and scope boundaries",
    )

    st.markdown(
        """
        <div class="enterprise-card">
            <h4 style="margin-top:0; font-size:1.0rem;">End-to-End Analytical & Decision Architecture</h4>
            <div style="font-size:0.86rem; color:#334155; line-height:1.75;">
                <strong>1. Data Layer (Inputs/):</strong> Daily Demand History (172,161 rows), Inventory Master (2,117 SKUs), Multi-Warehouse Stock Snapshot (4 facilities), and Supplier Master.<br>
                <strong>2. Demand Forecasting Pipeline (Demand_Forcasting.ipynb):</strong> Cleaning &amp; EDA → 28 Feature Engineering Predictors → Chronological Split (<code>2016-10-01</code>) → Log1p Target Transform → 4-Model Benchmark → Random Forest Deployment.<br>
                <strong>3. Operations Research Optimization (Inventory_Optimization.ipynb):</strong> ABC Pareto Classification → Service-Level Safety Stock → Lead-Time Reorder Point (ROP) → Wilson EOQ vs. Supplier MOQ Cost Scenario → Kraljic Procurement Segmentation.<br>
                <strong>4. Control Tower &amp; Decision Layer (Outputs/ + Streamlit):</strong> Extended 4-Tier Inventory Alerts, Replenishment Backlog Prioritization, Cross-Warehouse Redistribution Matching, and Executive KPI Scorecard.
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    render_section_header("Mathematical Formula Reference")
    formulas = [
        ("1. ABC Annual Consumption Value", "Annual Consumption Value = Annual Demand (D) × Unit Cost (C)", "Ranks SKUs by annual financial throughput to separate vital-few Class A items (~80% value) from trivial-many Class C items."),
        ("2. Safety Stock (Normal Lead-Time Demand)", "SS = Z × σ_d × √L", "Z = service-level z-score (2.33 for A [99%], 1.65 for B [95%], 1.28 for C [90%]); σ_d = daily demand std dev; L = lead time in days."),
        ("3. Reorder Point (ROP)", "ROP = (d̄ × L) + SS", "d̄ = average daily demand; triggers replenishment when inventory position drops to cover expected lead-time demand plus safety buffer."),
        ("4. Economic Order Quantity (Wilson EOQ)", "EOQ = √( (2 × D × S) / H )", "D = annual demand, S = fixed ordering cost per order, H = annual holding cost per unit; minimizes total relevant ordering + holding cost."),
        ("5. Inventory Turnover Ratio", "Inventory Turnover = Annual Consumption Value / Average Inventory Value", "Measures how many times inventory cycles per year; modeled optimization improves turnover from 5.38x to 14.63x."),
        ("6. Days of Inventory Outstanding (DIO)", "DIO = 365 / Inventory Turnover Ratio", "Measures average days inventory sits before consumption; modeled reduction from 67.8 days to 25.0 days frees working capital."),
        ("7. Cycle Service Level (CSL)", "CSL = P(Demand during Lead Time ≤ ROP) = Φ(Z)", "Probability of not experiencing a stockout during a replenishment cycle; rises from 87.97% baseline to 95.70% modeled."),
        ("8. Mean Absolute Error (MAE)", "MAE = (1/n) Σ |y_i − ŷ_i|", "Average magnitude of forecast error in log-transformed target units; Random Forest achieves 0.2474 in log space."),
        ("9. Root Mean Squared Error (RMSE)", "RMSE = √( (1/n) Σ (y_i − ŷ_i)² )", "Penalizes large forecast misses more heavily than MAE; Random Forest achieves 0.3250 in log space."),
        ("10. Coefficient of Determination (R²)", "R² = 1 − [ Σ(y_i − ŷ_i)² / Σ(y_i − ȳ)² ]", "Proportion of variance explained by the forecasting model; Random Forest achieves 0.9640 in log space."),
        ("11. Weighted Absolute Percentage Error (WAPE)", "WAPE = ( Σ |y_i − ŷ_i| / Σ |y_i| ) × 100%", "Volume-weighted error metric resistant to zero-demand division issues; Random Forest achieves 5.40% in log space."),
    ]
    for title, expr, desc in formulas:
        with st.expander(title):
            st.markdown(f'<div class="formula-box">{expr}</div>', unsafe_allow_html=True)
            st.write(desc)

    render_section_header("Understanding the Dashboard — Interview Notes")
    qa_items = [
        ("1. Why was Random Forest selected over Tuned XGBoost and Linear/Ridge Regression?", "Linear models achieved R² = 0.8434 because demand responds non-linearly to store closures (Open=0), promotions, and lag interactions. Between tree ensembles, Random Forest achieved the lowest log-MAE (0.2474 vs. 0.2485) and lowest log-WAPE (5.40% vs. 5.43%) with strong variance stability across 2,117 SKUs."),
        ("2. Why apply log1p transformation to Demand_Units?", "SKU demand spans several orders of magnitude and is heavily right-skewed. Training on log1p(Demand_Units) stabilizes variance, prevents high-volume SKUs from dominating squared-error splits, and ensures non-negative forecasts upon expm1() inversion."),
        ("3. Why is a chronological train-test split critical for demand forecasting?", "Shuffling time-series rows leaks future lag and rolling statistics into training folds. Splitting at 2016-10-01 guarantees strict temporal causality matching real-world deployment."),
        ("4. Why is ABC analysis essential before setting Safety Stock?", "Granting a 99% service level across all 2,117 SKUs inflates holding costs exponentially due to the steep upper tail of the normal Z-curve. ABC classification concentrates 99% service protection on high-value Class A SKUs while using 95% and 90% for B and C."),
        ("5. What is the exact operational difference between Safety Stock and Reorder Point?", "Safety Stock is the buffer held purely against demand variability during lead time. Reorder Point (ROP = Lead-Time Demand + Safety Stock) is the inventory trigger level at which a new replenishment order must be placed."),
        ("6. Why does EOQ minimize total relevant inventory cost?", "Annual ordering cost (D/Q)·S decreases hyperbolically with order size Q, while annual holding cost (Q/2)·H increases linearly. Taking the first derivative d(TC)/dQ = 0 yields Q* = √(2DS/H), where ordering and holding costs balance."),
        ("7. How does supplier lead time impact inventory requirements?", "Expected cycle demand scales linearly with lead time (d̄ × L), while uncertainty scales with √L in Safety Stock (Z·σ_d·√L). Longer lead times therefore raise both ROP and required buffer capital."),
        ("8. Why does a high ROP not automatically mean a SKU is understocked?", "A fast-moving SKU with a 14-day lead time naturally has a high ROP. Understocking depends strictly on comparing Current_Stock against ROP (Current_Stock ≤ ROP), not the absolute size of ROP."),
        ("9. What is the difference between Inventory Turnover and DIO?", "Inventory Turnover (5.38x → 14.63x) measures how many times stock cycles per year, whereas DIO (365 / Turnover: 67.8 → 25.0 days) expresses the exact same efficiency in days of capital lock-up."),
        ("10. How does the Kraljic Matrix connect procurement strategy to inventory policy?", "By crossing Profit Impact against Supply Risk, Kraljic separates Strategic and Bottleneck items (requiring buffer stock, dual sourcing, and SLA governance) from Leverage and Non-Critical items (suited for competitive tendering and automated EOQ replenishment)."),
        ("11. What distinguishes Critical Understock from Overstock in this platform?", "Critical Understock (Current_Stock ≤ ROP) threatens immediate stockouts during supplier lead time, whereas Overstock (Current_Stock > ROP + EOQ) signals excess working capital above a full order cycle ceiling."),
        ("12. How can overstock be redistributed across warehouses?", "When one facility holds stock above ROP + EOQ while a sister warehouse falls below ROP on the same SKU, lateral inter-warehouse transfer resolves the stockout faster than external supplier lead times while trimming excess holding cost."),
    ]
    qa_c1, qa_c2 = st.columns(2)
    for i, (q_txt, a_txt) in enumerate(qa_items):
        with (qa_c1 if i % 2 == 0 else qa_c2):
            st.markdown(
                f"""
                <div class="enterprise-card">
                    <div style="font-weight:700; color:{PALETTE['navy']}; font-size:0.9rem; margin-bottom:0.35rem;">{q_txt}</div>
                    <div style="font-size:0.84rem; color:#334155; line-height:1.5;">{a_txt}</div>
                </div>
                """,
                unsafe_allow_html=True,
            )

    render_section_header("Data Validation Report & Methodological Limitations")
    lim1, lim2 = st.columns(2)
    with lim1:
        st.markdown(
            f"""
            <div class="enterprise-card" style="border-left: 4px solid {PALETTE['teal']};">
                <h4 style="margin-top:0; font-size:0.96rem;">Data Validation Summary</h4>
                <ul style="font-size:0.84rem; color:#334155; padding-left:1.2rem; margin-bottom:0;">
                    <li><strong>Repository Root Verified:</strong> <code>{validation['repo_root']}</code></li>
                    <li><strong>Test Forecast Reconstruction:</strong> {test_diag['merged_rows']:,} matched test records ({test_diag['test_start']} to {test_diag['test_end']}); 0 unmatched keys.</li>
                    <li><strong>Alert Stock Basis:</strong> Warehouse alerts evaluate <code>Current_Stock</code> directly (preserving notebook logic distinct from <code>Reserved_Stock</code>).</li>
                </ul>
            </div>
            """,
            unsafe_allow_html=True,
        )
    with lim2:
        st.markdown(
            """
            <div class="enterprise-card" style="border-left: 4px solid #64748B;">
                <h4 style="margin-top:0; font-size:0.96rem;">Academic & Operational Scope Limitations</h4>
                <ul style="font-size:0.84rem; color:#334155; padding-left:1.2rem; margin-bottom:0;">
                    <li><strong>Generalized Historical Dataset:</strong> Data covers Jan–Nov 2016 and represents generalized/synthetic supply-chain operations rather than a live ERP stream.</li>
                    <li><strong>Static Inventory Snapshot:</strong> Warehouse stock balances represent a point-in-time snapshot rather than continuous daily inventory ledger movements.</li>
                    <li><strong>Classical OR Assumptions:</strong> EOQ assumes steady annual demand and constant holding/ordering costs; Safety Stock assumes normally distributed lead-time demand and deterministic lead times.</li>
                    <li><strong>MOQ &amp; Execution Constraints:</strong> The 24.77% cost reduction models unconstrained EOQ vs. MOQ; actual PO releases remain subject to supplier MOQs and human approval.</li>
                </ul>
            </div>
            """,
            unsafe_allow_html=True,
        )


# ==============================================================================
# 12. PAGE 9 — PROJECT FINDINGS & EXECUTIVE CONCLUSION (NEW FINAL REPORT PAGE)
# ==============================================================================
def render_page_project_findings_conclusion(dfs: Dict[str, pd.DataFrame]) -> None:
    daily = dfs["daily_demand"]
    sku_df = dfs["sku_master"]
    alerts = dfs["alerts_enriched"]

    # Compute exact figures from loaded data
    n_records = len(daily)
    n_skus = sku_df["SKU"].nunique()
    n_wh = alerts["Warehouse"].nunique()
    n_wh_sku = len(alerts)

    abc_counts = sku_df["ABC_Category"].value_counts()
    abc_val = sku_df.groupby("ABC_Category")["Annual_Consumption_Value"].sum()
    tot_acv = float(sku_df["Annual_Consumption_Value"].sum())
    a_cnt = int(abc_counts.get("A", 0))
    b_cnt = int(abc_counts.get("B", 0))
    c_cnt = int(abc_counts.get("C", 0))
    a_val_pct = float(abc_val.get("A", 0) / tot_acv * 100)

    moq_gt_eoq = float((sku_df["MOQ"] > sku_df["EOQ"]).mean() * 100)

    crit_n = int((alerts["Extended_Status"] == "Critical / Understock").sum())
    warn_n = int((alerts["Extended_Status"] == "Warning").sum())
    hlth_n = int((alerts["Extended_Status"] == "Healthy").sum())
    over_n = int((alerts["Extended_Status"] == "Overstock").sum())

    wh_gap = alerts.groupby("Warehouse")["Stock_Gap_to_ROP"].sum().sort_values(ascending=False)
    top_gap_wh = wh_gap.index[0]
    top_gap_units = float(wh_gap.iloc[0])

    k_counts = sku_df["Kraljic_Category"].value_counts()
    k_strat = int(k_counts.get("Strategic", 0))
    k_lev = int(k_counts.get("Leverage", 0))
    k_bot = int(k_counts.get("Bottleneck", 0))
    k_non = int(k_counts.get("Non-Critical", 0))

    cat_share = (
        daily.groupby("Product_Category")["Demand_Units"].sum().sort_values(ascending=False)
    )
    lead_cat_name = cat_share.index[0]
    lead_cat_pct = float(cat_share.iloc[0] / cat_share.sum() * 100)

    # A. Executive Report Header
    st.markdown(
        f"""
        <div class="hero-container">
            <div class="hero-title">Project Findings &amp; Executive Conclusion</div>
            <div class="hero-subtitle">Key Insights from AI-Driven Demand Forecasting and Multi-Warehouse Inventory Optimization</div>
            <div class="hero-badges">
                <span class="hero-badge">📊 {n_records:,} Demand Observations</span>
                <span class="hero-badge">📦 {n_skus:,} SKUs</span>
                <span class="hero-badge">🏭 {n_wh} Warehouses ({n_wh_sku:,} Positions)</span>
                <span class="hero-badge">🎯 Placement &amp; Semester Evaluation Summary</span>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    # B. Executive Summary Paragraph
    render_section_header("Executive Summary")
    st.markdown(
        f"""
        <div class="enterprise-card" style="border-left: 4px solid {PALETTE['navy']};">
            <p style="font-size:0.92rem; color:#1E293B; line-height:1.68; margin-bottom:0;">
                Multi-warehouse supply chains frequently suffer from simultaneous stockouts on fast-moving SKUs and excess capital lock-up on slow-moving items when static ordering rules are applied across heterogeneous demand patterns. This project bridges machine learning demand forecasting with Operations Research inventory optimization across <strong>{n_records:,} historical demand records</strong>, <strong>{n_skus:,} SKUs</strong>, and <strong>{n_wh} regional warehouses</strong>. By combining a chronologically validated <strong>Random Forest</strong> forecasting model (<strong>R² = 0.9640</strong>, <strong>Log-WAPE = 5.40%</strong>) with ABC Pareto segmentation, service-level Safety Stock, Reorder Points (ROP), Wilson Economic Order Quantity (EOQ), and Kraljic supplier portfolio mapping, the system converts raw demand history into prioritized warehouse replenishment alerts, lateral transfer recommendations, and a modeled <strong>24.77% reduction in annual relevant inventory cost</strong>.
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    # C. Key Analytical Findings (7 Structured Cards in Clean 2-Column Grid)
    render_section_header(
        "Key Analytical Findings Across All Pipeline Stages",
        "Verified model benchmarks, empirical inventory classifications, and modeled OR scenario outcomes",
    )

    finding_cards = [
        (
            "1. Demand Forecasting (Log-Space Benchmark)",
            PALETTE["teal"],
            f"""
            • <strong>Selected Model:</strong> Random Forest Regressor (chosen over Tuned XGBoost and Ridge/Linear baselines).<br>
            • <strong>Verified Log-Space Metrics:</strong> R² = <strong>0.9640</strong> | RMSE = <strong>0.3250</strong> | MAE = <strong>0.2474</strong> | WAPE = <strong>5.40%</strong>.<br>
            • <strong>Selection Rationale:</strong> Outperforms linear models by 51.3% on log-MAE and edges out Tuned XGBoost on MAE (0.2474 vs. 0.2485) and WAPE (5.40% vs. 5.43%).
            """,
        ),
        (
            "2. Random Forest Feature Importance",
            PALETTE["blue"],
            """
            • <strong>Top 5 Predictors:</strong> <code>Open</code> (<strong>62.13%</strong>), <code>SKU_Mean_Demand</code> (<strong>30.96%</strong>), <code>SKU_Median_Demand</code> (<strong>5.65%</strong>), <code>Promo</code> (<strong>0.49%</strong>), and <code>Week</code> (<strong>0.07%</strong>).<br>
            • <strong>Operational Takeaway:</strong> Facility operating status and historical item velocity account for over 98% of tree split importance, confirming why warehouse calendars and SKU baselines anchor accurate forecasts.
            """,
        ),
        (
            "3. ABC Inventory Classification",
            PALETTE["navy"],
            f"""
            • <strong>Catalog Distribution:</strong> Class A = <strong>{a_cnt:,} SKUs</strong> ({a_cnt/n_skus*100:.1f}%), Class B = <strong>{b_cnt:,} SKUs</strong> ({b_cnt/n_skus*100:.1f}%), Class C = <strong>{c_cnt:,} SKUs</strong> ({c_cnt/n_skus*100:.1f}%).<br>
            • <strong>Value Concentration:</strong> Class A drives <strong>{a_val_pct:.1f}%</strong> of total annual consumption value, while <code>{lead_cat_name}</code> leads product categories at <strong>{lead_cat_pct:.2f}%</strong> of demand volume.
            """,
        ),
        (
            "4. Safety Stock & Reorder Point (ROP)",
            PALETTE["warning"],
            f"""
            • <strong>Service Differentiation:</strong> Class A protected at <strong>99% CSL</strong> (Z = 2.33), Class B at <strong>95% CSL</strong> (Z = 1.65), and Class C at <strong>90% CSL</strong> (Z = 1.28).<br>
            • <strong>Network Averages:</strong> Mean Safety Stock = <strong>{sku_df['Safety_Stock'].mean():.1f} units</strong>; Mean ROP = <strong>{sku_df['Reorder_Point'].mean():.1f} units</strong>, scaling directly with daily demand volatility (σ) and √Lead Time.
            """,
        ),
        (
            "5. EOQ Optimization (Modeled Scenario)",
            PALETTE["success"],
            f"""
            • <strong>Modeled Cost Reduction:</strong> <strong>24.77%</strong> decrease in total relevant inventory cost (<strong>257.75M</strong> MOQ baseline → <strong>193.91M</strong> modeled EOQ scenario, saving 63.85M annually).<br>
            • <strong>MOQ Friction:</strong> <strong>{moq_gt_eoq:.1f}%</strong> of SKUs have Supplier MOQ &gt; EOQ, highlighting immediate supplier renegotiation targets. <em>(Modeled scenario, not realized savings.)</em>
            """,
        ),
        (
            "6. Multi-Warehouse Health Snapshot",
            PALETTE["critical"],
            f"""
            • <strong>4-Tier Status ({n_wh_sku:,} Pairs):</strong> Critical = <strong>{crit_n:,}</strong> ({crit_n/n_wh_sku*100:.2f}%), Warning = <strong>{warn_n:,}</strong> ({warn_n/n_wh_sku*100:.2f}%), Healthy = <strong>{hlth_n:,}</strong> ({hlth_n/n_wh_sku*100:.2f}%), Overstock = <strong>{over_n:,}</strong> ({over_n/n_wh_sku*100:.2f}%).<br>
            • <strong>Priority Facility:</strong> <strong>{top_gap_wh}</strong> holds the largest replenishment backlog at <strong>{fmt_num(top_gap_units)} units</strong> required to restore ROP.
            """,
        ),
        (
            "7. Kraljic Strategic Procurement",
            PALETTE["overstock"],
            f"""
            • <strong>Portfolio Counts:</strong> Strategic = <strong>{k_strat:,}</strong>, Leverage = <strong>{k_lev:,}</strong>, Bottleneck = <strong>{k_bot:,}</strong>, Non-Critical = <strong>{k_non:,}</strong>.<br>
            • <strong>Policy Alignment:</strong> Strategic &amp; Bottleneck SKUs ({k_strat + k_bot:,} items) require dual sourcing and high safety buffers, while Leverage &amp; Non-Critical SKUs support bulk tendering and automated EOQ ordering.
            """,
        ),
    ]

    fc_c1, fc_c2 = st.columns(2)
    for idx, (f_title, f_col, f_body) in enumerate(finding_cards):
        with (fc_c1 if idx % 2 == 0 else fc_c2):
            st.markdown(
                f"""
                <div class="enterprise-card" style="border-top: 3px solid {f_col};">
                    <div style="font-weight:700; color:{PALETTE['navy']}; font-size:0.95rem; margin-bottom:0.4rem;">{f_title}</div>
                    <div style="font-size:0.84rem; color:#334155; line-height:1.58;">{f_body}</div>
                </div>
                """,
                unsafe_allow_html=True,
            )

    # D. What Did We Learn from This Project? (7 Data-Backed Takeaways)
    render_section_header(
        "What Did We Learn from This Project?",
        "Structured synthesis connecting empirical observations, analytical metrics, and operational significance",
    )

    learnings_df = pd.DataFrame(
        [
            {
                "Theme": "1. Category Demand Concentration",
                "Observation": f"{lead_cat_name} alone captures {lead_cat_pct:.2f}% of total demand across 32 product categories.",
                "Analytical Result": "Top 10 categories account for the vast majority of network unit throughput.",
                "Business Significance": "Forecast governance and replenishment reviews should focus on leading categories rather than uniform monitoring.",
            },
            {
                "Theme": "2. Non-Linear vs. Linear Forecasting",
                "Observation": "Demand drops to zero on closed days (Open=0) and surges non-linearly during promotions.",
                "Analytical Result": "Random Forest achieves R² = 0.9640 (Log-MAE 0.2474) vs. Ridge/Linear R² = 0.8434 (Log-MAE 0.5075).",
                "Business Significance": "Tree-based ensembles cut log-space error in half by capturing threshold interactions without manual interaction terms.",
            },
            {
                "Theme": "3. Dominance of Operating Status & Baseline Velocity",
                "Observation": "Warehouse closure flags and item-level historical demand dominate split decisions.",
                "Analytical Result": "Open (62.13%) and SKU_Mean_Demand (30.96%) contribute 93.09% of Random Forest feature importance.",
                "Business Significance": "Integrating accurate facility operating calendars into ERP forecasting yields greater accuracy gains than complex macro variables.",
            },
            {
                "Theme": "4. Lead-Time & Volatility Buffer Scaling",
                "Observation": "High-variance SKUs with longer supplier lead times experience sharper stock depletion swings.",
                "Analytical Result": "ABC-tiered Z-scores (2.33 / 1.65 / 1.28) lift modeled Cycle Service Level from 87.97% to 95.70%.",
                "Business Significance": "Differentiated service levels protect high-revenue Class A items from stockouts without over-buffering Class C items.",
            },
            {
                "Theme": "5. Supplier MOQ vs. Optimal EOQ Friction",
                "Observation": "Contractual supplier minimum lot sizes frequently exceed classical economic batch sizes.",
                "Analytical Result": f"{moq_gt_eoq:.1f}% of SKUs have MOQ > EOQ; modeled EOQ policy cuts relevant cost by 24.77% (257.75M → 193.91M).",
                "Business Significance": "Quantifies the exact financial ROI of renegotiating supplier MOQs on high-holding-cost items.",
            },
            {
                "Theme": "6. Asymmetric Warehouse Risk Exposure",
                "Observation": "Stockout deficits and excess inventory are unevenly distributed across the 4 warehouses.",
                "Analytical Result": f"{top_gap_wh} carries the largest deficit ({fmt_num(top_gap_units)} units to ROP), while sister facilities hold overstock above ROP + EOQ.",
                "Business Significance": "Enables targeted facility intervention and lateral inter-warehouse stock transfers before placing external POs.",
            },
            {
                "Theme": "7. Portfolio-Driven Procurement Strategy",
                "Observation": "Suppliers vary widely in delivery reliability and profit impact across 2,117 SKUs.",
                "Analytical Result": f"Kraljic segmentation isolates {k_strat} Strategic and {k_bot} Bottleneck SKUs from {k_lev} Leverage and {k_non} Non-Critical SKUs.",
                "Business Significance": "Replaces one-size-fits-all purchasing with dual sourcing for high-risk items and automated EOQ ordering for routine items.",
            },
        ]
    )
    st.dataframe(learnings_df, use_container_width=True, hide_index=True)

    # E. 60-Second Project Conclusion (Interview & Evaluation Script)
    render_section_header(
        "60-Second Project Conclusion",
        "Ready-to-deliver spoken summary for placement interviews and final-year semester evaluation",
    )
    st.markdown(
        f"""
        <div class="enterprise-card" style="background: linear-gradient(135deg, #F8FAFC 0%, #EFF6FF 100%); border: 1px solid #BFDBFE; border-left: 5px solid {PALETTE['blue']};">
            <div style="font-size:0.75rem; font-weight:700; text-transform:uppercase; letter-spacing:0.05em; color:{PALETTE['blue']}; margin-bottom:0.45rem;">
                Spoken Interview &amp; Evaluation Pitch (~125 Words)
            </div>
            <p style="font-size:0.95rem; color:#0F172A; line-height:1.72; font-style:italic; margin-bottom:0;">
                “In this project, I built an end-to-end demand forecasting and inventory optimization system across 172,161 daily demand records, 2,117 SKUs, and 4 warehouses to solve simultaneous stockout and overstock risks. Using a chronological train-test split and 28 engineered lag, rolling, and operational features, I benchmarked four regression models and selected Random Forest, achieving an R² of 0.9640 and 5.40% WAPE in log space. I then translated those demand patterns into ABC Pareto tiers, service-level Safety Stock, Reorder Points, and Wilson EOQ policies—modeling a 24.77% reduction in relevant inventory cost while lifting Cycle Service Level from 87.97% to 95.70%. Finally, I integrated warehouse alert monitoring and Kraljic supplier segmentation into an interactive decision-support control tower.”
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    # F. Final 9-Stage End-to-End Visual Pipeline
    render_section_header("End-to-End Project Architecture Pipeline")
    final_pipe = [
        ("1", "Demand Data", "172K+ daily rows"),
        ("2", "ML Forecasting", "Random Forest"),
        ("3", "ABC Analysis", "Pareto value tiers"),
        ("4", "Safety Stock", "Z-buffered risk"),
        ("5", "Reorder Point", "Lead-time trigger"),
        ("6", "EOQ Model", "Optimal lot size"),
        ("7", "Warehouse Tower", "4-facility alerts"),
        ("8", "Procurement", "Kraljic quadrants"),
        ("9", "Decision Support", "Executive KPIs"),
    ]
    fp_r1 = st.columns(5)
    for i in range(5):
        num, title, sub = final_pipe[i]
        with fp_r1[i]:
            st.markdown(
                f"""
                <div class="pipeline-step">
                    <div class="pipeline-num">Stage {num}</div>
                    <div class="pipeline-name">{title}</div>
                    <div class="pipeline-desc">{sub}</div>
                </div>
                """,
                unsafe_allow_html=True,
            )
    fp_r2 = st.columns(4)
    for i in range(5, 9):
        num, title, sub = final_pipe[i]
        with fp_r2[i - 5]:
            st.markdown(
                f"""
                <div class="pipeline-step" style="border-top-color: {PALETTE['teal']};">
                    <div class="pipeline-num" style="color: {PALETTE['teal']} !important;">Stage {num}</div>
                    <div class="pipeline-name">{title}</div>
                    <div class="pipeline-desc">{sub}</div>
                </div>
                """,
                unsafe_allow_html=True,
            )


# ==============================================================================
# 13. MAIN APPLICATION ROUTER & SIDEBAR
# ==============================================================================
def main() -> None:
    inject_enterprise_css()
    repo_root = find_repo_root()
    dfs, validation = load_all_datasets(str(repo_root))

    with st.sidebar:
        st.markdown(
            """
            <div style="padding: 0.4rem 0.2rem 0.9rem 0.2rem; border-bottom: 1px solid #344054; margin-bottom: 0.85rem;">
                <div style="font-size: 1.15rem; font-weight: 800; color: #FFFFFF; letter-spacing: -0.01em;">
                    Supply Chain Intelligence
                </div>
                <div style="font-size: 0.78rem; color: #94A3B8; margin-top: 0.15rem;">
                    Demand Forecasting &amp; Inventory Optimization
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

        pages = [
            "1. Executive Overview",
            "2. Demand Intelligence",
            "3. ML Model Performance",
            "4. Inventory Optimization",
            "5. Warehouse Control Tower",
            "6. Procurement Analytics",
            "7. SKU Decision Center",
            "8. Methodology & Insights",
            "9. Project Findings & Executive Conclusion",
        ]
        selected_page = st.radio("NAVIGATION", pages, label_visibility="collapsed")

        st.markdown(
            """
            <div style="margin-top: 1.3rem; padding: 0.75rem; background: #1D2939; border: 1px solid #344054; border-radius: 10px; font-size: 0.76rem; color: #CBD5E1;">
                <div style="font-weight: 700; color: #FFFFFF; margin-bottom: 0.3rem;">Dataset &amp; Scope Metadata</div>
                <div>• Window: Jan 2016 – Nov 2016</div>
                <div>• Records: 172,161 daily rows</div>
                <div>• Catalog: 2,117 SKUs | 4 Warehouses</div>
                <div>• Mode: Historical Backtest &amp; OR Scenario</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    if validation["missing_files"]:
        st.error(
            "Required repository data files could not be located. Please ensure `app.py` is placed in the repository root alongside `Inputs/` and `Outputs/`."
        )
        st.markdown("**Missing Files:**")
        for mf in validation["missing_files"]:
            st.code(f"{Path(validation['repo_root']) / mf}")
        st.stop()

    test_df, test_diag = build_test_forecast_comparison(dfs["daily_demand"], dfs["final_demand"])

    if selected_page == "1. Executive Overview":
        render_page_executive_overview(dfs, test_df, test_diag)
    elif selected_page == "2. Demand Intelligence":
        render_page_demand_intelligence(dfs, repo_root)
    elif selected_page == "3. ML Model Performance":
        render_page_ml_performance(dfs, test_df, test_diag, repo_root)
    elif selected_page == "4. Inventory Optimization":
        render_page_inventory_optimization(dfs)
    elif selected_page == "5. Warehouse Control Tower":
        render_page_warehouse_control_tower(dfs)
    elif selected_page == "6. Procurement Analytics":
        render_page_procurement_analytics(dfs)
    elif selected_page == "7. SKU Decision Center":
        render_page_sku_decision_center(dfs, test_df)
    elif selected_page == "8. Methodology & Insights":
        render_page_methodology_insights(validation, test_diag)
    elif selected_page == "9. Project Findings & Executive Conclusion":
        render_page_project_findings_conclusion(dfs)


if __name__ == "__main__":
    main()