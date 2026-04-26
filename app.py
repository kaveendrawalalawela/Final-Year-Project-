# ══════════════════════════════════════════════════════════════════════════════
# SOLAR IRRADIANCE FORECASTING DASHBOARD
# Final Year Project - Colombo District, Sri Lanka
# Data: 2021-2025 Historical | 2026 Forecast
# ══════════════════════════════════════════════════════════════════════════════

# ── LIBRARY IMPORTS ──────────────────────────────────────────────────────
# Import streamlit for building the interactive web dashboard UI
import streamlit as st
# Import pandas for loading, filtering, and aggregating CSV data
import pandas as pd
# Import numpy for numerical operations (used implicitly by pandas/plotly)
import numpy as np
# Import plotly.express (px) for quick, simple chart creation
import plotly.express as px
# Import plotly.graph_objects (go) for advanced, custom chart modifications
import plotly.graph_objects as go
# Import make_subplots to combine multiple charts into a single figure
from plotly.subplots import make_subplots
# Import warnings to suppress non-critical deprecation messages
import warnings
# Hide all warnings from libraries so console output stays clean
warnings.filterwarnings("ignore")

# ═══════════════════════════════════════════════════════════════════════════════
# PAGE CONFIGURATION
# Sets the browser tab title, icon, layout style, and initial sidebar state
# ═══════════════════════════════════════════════════════════════════════════════
# Configure the Streamlit page with a custom title that appears in the browser tab
st.set_page_config(
    # Title displayed in the browser tab and bookmarks
    page_title="Solar Irradiation Forecasting – Colombo District",
    # Emoji icon shown next to the title in the browser tab
    page_icon="☀️",
    # Use "wide" layout to maximize chart width across the entire screen
    layout="wide",
    # Start with the sidebar expanded (not collapsed) when the page loads
    initial_sidebar_state="expanded",
)

# Clear cache to ensure fresh data loads from updated CSV files
st.cache_data.clear()

# ═══════════════════════════════════════════════════════════════════════════════
# CUSTOM CSS STYLING
# Defines the dark theme, colors, animations, and visual appearance of all elements
# This creates the premium, professional look of the dashboard
# ═══════════════════════════════════════════════════════════════════════════════
# Apply custom CSS styles using Streamlit's markdown HTML feature
st.markdown("""
<style>
    /* Import a modern, professional sans-serif font from Google Fonts */
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&display=swap');

    /* Apply the imported font to all text elements on the page */
    html, body, [class*="css"] {
        font-family: 'Inter', sans-serif;
    }

    /* Dark gradient background - creates a sleek, space-like atmosphere */
    .stApp {
        /* Gradient: dark blue on left → darker blue in middle → dark purple on right */
        background: linear-gradient(135deg, #0a0f1e 0%, #0d1b2a 40%, #1a0a2e 100%);
        /* Light gray text color for contrast against dark background */
        color: #e2e8f0;
    }

    /* Sidebar background with gradient and accent border */
    section[data-testid="stSidebar"] {
        /* Gradient: darker blue at top → dark purple at bottom */
        background: linear-gradient(180deg, #0d1b2a 0%, #1a0a2e 100%);
        /* Thin golden border on the right edge of sidebar */
        border-right: 1px solid rgba(255,181,0,0.15);
    }

    /* Metric cards (the KPI boxes showing avg solar, peak, forecast, etc.) */
    .metric-card {
        /* Subtle golden/orange gradient background */
        background: linear-gradient(135deg, rgba(255,181,0,0.08) 0%, rgba(255,100,0,0.05) 100%);
        /* Golden border around the card */
        border: 1px solid rgba(255,181,0,0.25);
        /* Rounded corners for a modern look */
        border-radius: 16px;
        /* Padding inside the card for text spacing */
        padding: 20px 24px;
        /* Center all text within the card */
        text-align: center;
        /* Background blur effect for depth */
        backdrop-filter: blur(10px);
        /* Smooth animation when hovering or changing */
        transition: transform 0.3s ease, border-color 0.3s ease;
    }
    /* Hover effect: cards float up slightly and brighten border */
    .metric-card:hover {
        /* Move card up by 3 pixels on hover */
        transform: translateY(-3px);
        /* Brighten the border color on hover */
        border-color: rgba(255,181,0,0.6);
    }
    /* Styling for the large value number in each metric card */
    .metric-value {
        /* Large, bold text for the number */
        font-size: 2.2rem;
        font-weight: 800;
        /* Golden to orange gradient for the number */
        background: linear-gradient(90deg, #ffb500, #ff6b00);
        /* Clip the gradient to the text shape */
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
        /* Compact line height for visual hierarchy */
        line-height: 1.1;
    }
    /* Small label text below the metric value (e.g., "Avg Solar Energy") */
    .metric-label {
        /* Small font size for secondary text */
        font-size: 0.78rem;
        /* Gray color for subdued appearance */
        color: #94a3b8;
        font-weight: 500;
        /* Add spacing between letters for elegance */
        letter-spacing: 0.05em;
        /* Convert to uppercase for emphasis */
        text-transform: uppercase;
        /* Space from the value above */
        margin-top: 6px;
    }
    /* Smaller text below the label (e.g., unit like "MJ/m²") */
    .metric-sub {
        /* Smaller than label */
        font-size: 0.82rem;
        /* Even more subdued gray color */
        color: #64748b;
        /* Spacing from value above */
        margin-top: 4px;
    }

    /* Hero banner - the large introductory header at the top */
    .hero-banner {
        /* Gradient background with golden, orange, and purple tints */
        background: linear-gradient(135deg, rgba(255,181,0,0.12) 0%, rgba(255,100,0,0.06) 50%, rgba(80,0,200,0.08) 100%);
        /* Subtle golden border */
        border: 1px solid rgba(255,181,0,0.2);
        /* Rounded corners */
        border-radius: 20px;
        /* Internal spacing */
        padding: 32px 40px;
        /* Space between banner and content below */
        margin-bottom: 24px;
    }
    /* Main title in the hero banner */
    .hero-title {
        /* Large, bold text */
        font-size: 2.4rem;
        font-weight: 800;
        /* Gradient from golden through orange to purple */
        background: linear-gradient(90deg, #ffb500 0%, #ff6b00 50%, #a855f7 100%);
        /* Apply gradient to text */
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
        /* Moderate line height */
        line-height: 1.2;
        /* Remove default margin */
        margin: 0;
    }
    /* Subtitle text in the hero banner */
    .hero-subtitle {
        /* Light gray color */
        color: #94a3b8;
        /* Medium font size */
        font-size: 1rem;
        /* Space from title above */
        margin-top: 10px;
        /* Regular font weight (not bold) */
        font-weight: 400;
    }
    /* Small badge label (e.g., "Final Year Research Project") */
    .hero-badge {
        /* Display as an inline element */
        display: inline-block;
        /* Subtle golden background */
        background: rgba(255,181,0,0.15);
        /* Golden border */
        border: 1px solid rgba(255,181,0,0.3);
        /* Pill-shaped with rounded corners */
        border-radius: 100px;
        /* Compact padding */
        padding: 4px 14px;
        /* Small font size */
        font-size: 0.75rem;
        /* Bold weight */
        font-weight: 600;
        /* Golden text color */
        color: #ffb500;
        /* Space below badge */
        margin-bottom: 12px;
        /* Letter spacing for an elegant look */
        letter-spacing: 0.06em;
        /* Uppercase for emphasis */
        text-transform: uppercase;
    }

    /* Section headers for each chart/analysis area */
    .section-header {
        /* Medium-large font size */
        font-size: 1.25rem;
        /* Bold weight */
        font-weight: 700;
        /* Light color for contrast */
        color: #f1f5f9;
        /* Golden left border for visual hierarchy */
        border-left: 4px solid #ffb500;
        /* Padding inside the left border */
        padding-left: 12px;
        /* Spacing around the header */
        margin: 24px 0 16px 0;
    }

    /* Tab container styling */
    .stTabs [data-baseweb="tab-list"] {
        /* Subtle background for tab container */
        background: rgba(255,255,255,0.03);
        /* Rounded corners */
        border-radius: 12px;
        /* Internal padding */
        padding: 4px;
        /* Spacing between tabs */
        gap: 4px;
        /* Subtle border */
        border: 1px solid rgba(255,181,0,0.1);
    }
    /* Individual tab styling */
    .stTabs [data-baseweb="tab"] {
        /* Rounded tab corners */
        border-radius: 10px;
        /* Internal padding */
        padding: 10px 20px;
        /* Gray text for inactive tabs */
        color: #64748b;
        /* Medium font weight */
        font-weight: 500;
        /* Small font size */
        font-size: 0.9rem;
        /* Smooth transition animation */
        transition: all 0.3s;
    }
    /* Active (selected) tab styling */
    .stTabs [aria-selected="true"] {
        /* Gradient background for active tab */
        background: linear-gradient(135deg, #ffb500, #ff6b00) !important;
        /* Dark text on bright background */
        color: #0a0f1e !important;
        /* Bold font for emphasis */
        font-weight: 700;
    }

    /* Info box styling (informational/warning boxes) */
    .info-box {
        /* Purple-tinted background */
        background: rgba(168,85,247,0.08);
        /* Purple border */
        border: 1px solid rgba(168,85,247,0.25);
        /* Rounded corners */
        border-radius: 12px;
        /* Internal padding */
        padding: 16px 20px;
        /* Spacing around box */
        margin: 12px 0;
    }
    /* Info box specific to solar data */
    .info-box-solar {
        /* Golden-tinted background */
        background: rgba(255,181,0,0.06);
        /* Golden border */
        border: 1px solid rgba(255,181,0,0.2);
        /* Rounded corners */
        border-radius: 12px;
        /* Internal padding */
        padding: 16px 20px;
        /* Spacing around box */
        margin: 12px 0;
    }

    /* Season badge colors - different color for each monsoon season */
    /* NE Monsoon badge - warm amber color */
    .season-ne { background: rgba(251,191,36,0.15); color:#fbbf24; border:1px solid rgba(251,191,36,0.3); }
    /* SW Monsoon badge - green color */
    .season-sw { background: rgba(34,197,94,0.15); color:#4ade80; border:1px solid rgba(34,197,94,0.3); }
    /* Inter-Monsoon badge - orange color */
    .season-im { background: rgba(251,146,60,0.15); color:#fb923c; border:1px solid rgba(251,146,60,0.3); }
    /* Common styling for all season badges */
    .season-badge {
        /* Inline display */
        display: inline-block;
        /* Pill-shaped */
        border-radius: 100px;
        /* Compact padding */
        padding: 3px 12px;
        /* Small font */
        font-size: 0.75rem;
        /* Bold weight */
        font-weight: 600;
        /* Letter spacing */
        letter-spacing: 0.04em;
    }

    /* Custom scrollbar styling */
    /* Set scrollbar width */
    ::-webkit-scrollbar { width: 6px; }
    /* Scrollbar track background */
    ::-webkit-scrollbar-track { background: rgba(255,255,255,0.03); }
    /* Scrollbar thumb styling */
    ::-webkit-scrollbar-thumb { background: rgba(255,181,0,0.3); border-radius: 3px; }

    /* Dataframe (table) styling */
    .stDataFrame { border-radius: 12px; overflow: hidden; }

    /* Plotly chart containers */
    .js-plotly-plot { border-radius: 16px !important; }

    /* Sidebar section labels */
    .sidebar-section {
        /* Very small font for section labels */
        font-size: 0.7rem;
        /* Bold weight */
        font-weight: 700;
        /* All uppercase */
        text-transform: uppercase;
        /* Letter spacing for elegance */
        letter-spacing: 0.08em;
        /* Golden color */
        color: #ffb500;
        /* Spacing around label */
        margin: 20px 0 8px 0;
    }

    /* Selectbox, multiselect, slider, and date input labels */
    div[data-testid="stSelectbox"] label,
    div[data-testid="stMultiSelect"] label,
    div[data-testid="stSlider"] label,
    div[data-testid="stDateInput"] label {
        /* Light gray label text */
        color: #94a3b8 !important;
        /* Medium font size */
        font-size: 0.82rem !important;
        /* Medium font weight */
        font-weight: 500 !important;
    }

    /* Selectbox and multiselect input field styling */
    .stSelectbox > div > div,
    .stMultiSelect > div > div {
        /* Subtle semi-transparent background */
        background: rgba(255,255,255,0.04) !important;
        /* Golden border */
        border: 1px solid rgba(255,181,0,0.2) !important;
        /* Rounded corners */
        border-radius: 8px !important;
        /* Light text color */
        color: #e2e8f0 !important;
    }
</style>
""", unsafe_allow_html=True)

# ═══════════════════════════════════════════════════════════════════════════════
# PLOTLY CHART TEMPLATE & COLOR CONFIGURATIONS
# Defines reusable styling for all Plotly charts to maintain visual consistency
# ═══════════════════════════════════════════════════════════════════════════════
# Dictionary containing layout settings applied to every chart for consistency
PLOT_TEMPLATE = dict(
    layout=dict(
        # Transparent background so charts blend seamlessly with dashboard background
        paper_bgcolor="rgba(0,0,0,0)",
        # Very subtle grid background (almost invisible, just slight tint for structure)
        plot_bgcolor="rgba(255,255,255,0.03)",
        # Use the same font family (Inter) and text color as the dashboard
        font=dict(family="Inter", color="#94a3b8"),
        # Chart title styling: light color, small size
        title=dict(font=dict(color="#f1f5f9", size=15, family="Inter"), x=0.02),
        # X-axis grid lines: very subtle, almost invisible
        xaxis=dict(gridcolor="rgba(255,255,255,0.06)", linecolor="rgba(255,255,255,0.1)"),
        # Y-axis grid lines: very subtle, almost invisible
        yaxis=dict(gridcolor="rgba(255,255,255,0.06)", linecolor="rgba(255,255,255,0.1)"),
        # Legend box styling: semi-transparent dark background with subtle border
        legend=dict(bgcolor="rgba(0,0,0,0.3)", bordercolor="rgba(255,255,255,0.1)", borderwidth=1),
        # Tight margins to maximize chart area: left=10, right=10, top=50, bottom=10
        margin=dict(l=10, r=10, t=50, b=10),
    )
)

# Custom color scale for heatmaps showing solar intensity (dark = low, bright = high)
# Used in heatmaps to visually represent solar energy levels
SOLAR_COLORSCALE = [
    [0.0, "#1a0a2e"],    # 0%: Dark purple (low solar energy)
    [0.25, "#4a1b7a"],   # 25%: Medium purple
    [0.5, "#d97706"],    # 50%: Orange (medium solar energy)
    [0.75, "#f59e0b"],   # 75%: Bright orange
    [1.0, "#fde68a"],    # 100%: Bright yellow (high solar energy)
]

# Color palette for distinguishing the 10 different Colombo regions in charts
# Uses qualitative colors from Plotly's Set3 palette for maximum distinction
REGION_COLORS = px.colors.qualitative.Set3

# ═══════════════════════════════════════════════════════════════════════════════
# DATA LOADING FUNCTIONS
# Load CSV files with @st.cache_data decorator to read data only once per session
# This improves performance by caching the data instead of reloading on every interaction
# ═══════════════════════════════════════════════════════════════════════════════

# Cache decorator: Streamlit caches function output so CSV is loaded only once
@st.cache_data
# Function to load historical solar data from 2021-2025
def load_historical():
    # Read the CSV file containing daily solar data for all 10 Colombo districts
    # parse_dates=["datetime"] parses the datetime column (column is already named datetime in this file)
    df = pd.read_csv(r"C:\Final Year prject dashboard\Colombo_01_10_Daily_Data_Combined.csv", parse_dates=["datetime"])
    # Remove accidental leading/trailing whitespace from all column names
    df.columns = df.columns.str.strip()
    
    # Extract derived time-based columns used for grouping and filtering in charts
    # Year: extract year from datetime (2021, 2022, 2023, 2024, 2025)
    df["year"]        = df["datetime"].dt.year
    # Month: extract month number from datetime (1-12)
    df["month"]       = df["datetime"].dt.month
    # Month name: extract abbreviated month name from datetime (Jan, Feb, etc.)
    df["month_name"]  = df["datetime"].dt.strftime("%b")
    # Day of year: day number within the year (1-365)
    df["day_of_year"] = df["datetime"].dt.dayofyear
    # Week: week number within the year (1-52)
    df["week"]        = df["datetime"].dt.isocalendar().week.astype(int)
    # Quarter: which quarter of the year (1-4)
    df["quarter"]     = df["datetime"].dt.quarter
    
    # Return the processed dataframe to the caller
    return df

# Cache decorator: load forecast data only once per session
@st.cache_data
# Function to load 2026 monthly solar forecast data for the entire Colombo district
def load_forecast():
    # Read the CSV file containing predicted solar data for 2026 (monthly) with historical context
    df = pd.read_csv(r"C:\Final Year prject dashboard\Forecast_2026_with_Historical.csv")
    # Remove accidental whitespace from column names
    df.columns = df.columns.str.strip()
    # Remove rows where the predicted solar value is missing (NaN)
    df = df.dropna(subset=["predicted_solar"])
    # Standardize month names to 3-letter abbreviations (Jan, Feb, etc.) for consistency
    df["month_name"] = df["month_name"].astype(str).str[:3]
    # Return the processed dataframe to the caller
    return df

# Load both datasets into module-level variables for access across all tabs and functions
# This is done once at app startup, then the cached data is reused
hist = load_historical()  # Load historical 2021-2025 data
fore = load_forecast()    # Load 2026 forecast data

# ── GLOBAL REFERENCE LISTS ──────────────────────────────────────────────────
# Create lists of unique values for use in sidebar filter dropdowns
# Extract all unique regions from the historical data and sort alphabetically
ALL_REGIONS = sorted(hist["region"].unique())
# Extract all unique years from the historical data and sort numerically
ALL_YEARS   = sorted(hist["year"].unique())
# Months in calendar order for proper chart ordering (not alphabetical)
MONTH_ORDER = ["Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec"]

# ═══════════════════════════════════════════════════════════════════════════════
# SIDEBAR – INTERACTIVE FILTERS
# Left panel where users select years, regions, and date ranges
# All selections here dynamically filter the data shown in charts
# ═══════════════════════════════════════════════════════════════════════════════
# Create a sidebar context using "with" statement – everything inside goes to sidebar
with st.sidebar:
    # Display the dashboard logo and title in the sidebar header
    st.markdown("""
    <div style='text-align:center; padding: 16px 0 20px;'>
        <!-- Dashboard icon/emoji -->
        <div style='font-size:2.5rem;'>☀️</div>
        <!-- Dashboard name/title -->
        <div style='font-size:1rem; font-weight:700; color:#ffb500; margin-top:6px;'>Solar Irradiation Forecasting</div>
        <!-- Subtitle showing location -->
        <div style='font-size:0.72rem; color:#64748b; margin-top:4px;'>Colombo District (01-10) · Sri Lanka</div>
    </div>
    """, unsafe_allow_html=True)

    # ── YEAR FILTER CONTROL ──────────────────────────────────────────────────
    # Display a section label for the time filter
    st.markdown('<div class="sidebar-section">🗓 Time Filter</div>', unsafe_allow_html=True)
    # Multiselect: user can pick multiple years to include in analysis
    # "options": List of all available years from the data
    # "default": Start with all years selected (user sees full dataset)
    # "help": Tooltip text shown when user hovers over the label
    selected_years = st.multiselect(
        "Select Years",
        options=ALL_YEARS,
        default=ALL_YEARS,    # All years selected by default
        help="Filter historical data by year"
    )

    # ── REGION FILTER CONTROL ────────────────────────────────────────────────
    # Display a section label for the region filter
    st.markdown('<div class="sidebar-section">Region Filter</div>', unsafe_allow_html=True)
    # Multiselect: user can pick multiple Colombo sub-districts/regions
    # "options": List of all 10 available regions
    # "default": Start with all regions selected
    # "help": Tooltip text
    selected_regions = st.multiselect(
        "Select Regions",
        options=ALL_REGIONS,
        default=ALL_REGIONS,  # All regions selected by default
        help="Select Colombo sub-districts"
    )

    # ── DATE RANGE PICKER CONTROL ────────────────────────────────────────────
    # Display a section label for the date range filter
    st.markdown('<div class="sidebar-section">Date Range</div>', unsafe_allow_html=True)
    
    # Find the earliest date in the entire historical dataset (global boundary)
    min_date = hist["datetime"].min().date()
    # Find the latest date in the historical dataset (global boundary)
    max_date = hist["datetime"].max().date()
    
    # ── SMART AUTO-UPDATING DATE RANGE ──────────────────────────────────────
    # Calculate smart default dates based on selected years
    if selected_years:
        # Find minimum year from the selected years
        min_year_selected = min(selected_years)
        # Find maximum year from the selected years
        max_year_selected = max(selected_years)
        # Set default start date to January 1st of the minimum selected year
        default_start_date = pd.Timestamp(year=min_year_selected, month=1, day=1).date()
        # Set default end date to December 31st of the maximum selected year
        default_end_date = pd.Timestamp(year=max_year_selected, month=12, day=31).date()
        # Ensure default dates are within the actual data boundaries
        default_start_date = max(default_start_date, min_date)
        default_end_date = min(default_end_date, max_date)
    else:
        # Fallback: use entire dataset range if no years are selected
        default_start_date = min_date
        default_end_date = max_date
    
    # Date range picker with smart defaults and help text
    date_range = st.date_input(
        "Date Range",
        # Default: Jan 1 of min selected year to Dec 31 of max selected year
        value=(default_start_date, default_end_date),
        # Absolute minimum date boundary (earliest data in dataset)
        min_value=min_date,
        # Absolute maximum date boundary (latest data in dataset)
        max_value=max_date,
        # Help text explaining the auto-update feature
        help="Auto-set based on selected years. You can manually adjust if needed.",
        # Force widget recreation when years change so default values update
        key=f"date_range_{min(selected_years) if selected_years else 'all'}_{max(selected_years) if selected_years else 'all'}"
    )

    # Add a visual separator (horizontal line)
    st.markdown("---")
    
    # Display information about data sources and the project
    st.markdown("""
    <div style='font-size:0.72rem; color:#475569; line-height:1.6;'>
        <!-- Data sources section -->
        <b style='color:#ffb500'>Data Sources</b><br>
        Historical: 2021–2025 Daily<br>
        Forecast: 2026 Monthly<br>
        Regions: Colombo 01–10<br><br>
        <!-- Research project section -->
        <b style='color:#ffb500'>Research</b><br>
        Final Year Project<br>
        Solar Irradiation Forecasting
    </div>
    """, unsafe_allow_html=True)

# ═══════════════════════════════════════════════════════════════════════════════
# APPLY FILTERS TO DATA
# Use sidebar selections to create a filtered dataframe that all charts use
# This is the single source of truth for which data appears in the dashboard
# ═══════════════════════════════════════════════════════════════════════════════

# Safety check: if user deselects all years, revert to showing all years
# This prevents charts from disappearing when user accidentally clears the filter
if not selected_years:
    selected_years = ALL_YEARS

# Safety check: if user deselects all regions, revert to showing all regions
# This prevents charts from disappearing when user accidentally clears the filter
if not selected_regions:
    selected_regions = ALL_REGIONS

# Apply year and region filters simultaneously using boolean indexing
# hist["year"].isin(selected_years): True for rows where year is in selected list
# hist["region"].isin(selected_regions): True for rows where region is in selected list
# The & operator combines both conditions (both must be true)
filtered = hist[
    (hist["year"].isin(selected_years)) &
    (hist["region"].isin(selected_regions))
]

# Apply the date range filter only if the user has selected both start and end dates
# len(date_range) == 2 means user picked both dates (not just one or none)
if len(date_range) == 2:
    # Extract start date (first element)
    start_d = date_range[0]
    # Extract end date (second element)
    end_d = date_range[1]
    # Filter to keep only rows between start and end dates (inclusive)
    # filtered["datetime"].dt.date converts datetime to date for comparison
    filtered = filtered[
        (filtered["datetime"].dt.date >= start_d) &
        (filtered["datetime"].dt.date <= end_d)
    ]

# ═══════════════════════════════════════════════════════════════════════════════
# HERO BANNER – DASHBOARD TITLE AND INTRODUCTION
# Large, eye-catching header at the top of the page to introduce the dashboard
# ═══════════════════════════════════════════════════════════════════════════════
# Render custom HTML banner using Streamlit's markdown with unsafe HTML allowed
st.markdown("""
<div class="hero-banner">
    <!-- Small badge label at the top -->
    <div class="hero-badge">☀️ Final Year Research Project</div>
    <!-- Main title spanning two lines for visual impact -->
    <p class="hero-title">Solar Irradiation Forecasting<br>Dashboard</p>
    <!-- Subtitle with key information about the dashboard -->
    <p class="hero-subtitle">
        <strong>District-wide Averages (Colombo 01–10)</strong> · Sri Lanka · Historical Data 2021–2025 · 2026 Forecast
    </p>
</div>
""", unsafe_allow_html=True)

# ═══════════════════════════════════════════════════════════════════════════════
# KEY PERFORMANCE INDICATOR (KPI) METRICS
# Compute summary statistics from the filtered dataset
# Display them as styled cards at the top of the page
# ═══════════════════════════════════════════════════════════════════════════════

# Calculate statistics from the filtered historical data
# Average daily solar energy across all selected years/regions/dates
avg_solar = filtered["solarenergy"].mean()
# Peak (highest) single-day solar energy value in the selection
max_solar = filtered["solarenergy"].max()
# Lowest single-day solar energy value (calculated but not shown in cards)
min_solar = filtered["solarenergy"].min()
# Average UV index across the selection
avg_uv = filtered["uvindex"].mean()
# Average cloud cover percentage across the selection
avg_cloud = filtered["cloudcover"].mean()
# Average relative humidity across the selection (calculated but not shown)
avg_hum = filtered["humidity"].mean()
# Total count of data points (days) in the filtered selection
total_rec = len(filtered)
# Overall average of the 2026 forecast across all 12 months
fore_annual_avg = fore["predicted_solar"].mean()
# Calculate average forecast deviation from historical average
avg_deviation = fore["percent_difference"].mean()

# Create 6 equal columns to display the metric cards side-by-side
c1, c2, c3, c4, c5,= st.columns(5)

# Define the metric cards as a list of tuples
# Each tuple contains: (column_object, value_to_display, unit_label, description)
cards = [
    # Card 1: Average solar energy
    (c1, f"{avg_solar:.2f}", "MJ/m²", "Avg Solar Energy (Solar Irradiation)"),
    # Card 2: Peak solar energy
    (c2, f"{max_solar:.2f}", "MJ/m²", "Peak Solar Energy (Solar Irradiation)"),
    # Card 3: Average UV index
    (c3, f"{avg_uv:.1f}", "/10", "Avg UV Index"),
    # Card 4: Average cloud cover
    (c4, f"{avg_cloud:.1f}%", "", "Avg Cloud Cover"),
    # Card 6: Total data points
    (c5, f"{total_rec:,}", "records", "Data Points"),
]

# Loop through each card tuple and render it in its designated column
for col, val, unit, label in cards:
    # Render the metric card using custom HTML styling
    col.markdown(f"""
    <div class="metric-card">
        <!-- Display the metric value in large, bold text -->
        <div class="metric-value">{val}</div>
        <!-- Display the unit below the value -->
        <div class="metric-sub">{unit}</div>
        <!-- Display the metric label (description) -->
        <div class="metric-label">{label}</div>
    </div>
    """, unsafe_allow_html=True)

# Add spacing below the metric cards for visual separation
st.markdown("<br>", unsafe_allow_html=True)

# ─────────────────────────────────────────────────────────
#  TABS
#  Main analysis sections the user can switch between
# ─────────────────────────────────────────────────────────
tab1, tab2 = st.tabs([
    " Historical Trends",
    " 2026 District-Wide Forecast",
])

# ═══════════════════════════════════════════════════════
#  TAB 1 - HISTORICAL TRENDS
#  Lets the user explore 2021-2025 solar data with multiple
#  chart types: time series, heatmap, and box plots
# ═══════════════════════════════════════════════════════
with tab1:

    # -- Time Series -------------------------------------------
    # Radio button switches the aggregation level of the time-series chart
    st.markdown('<div class="section-header">Solar Energy (Solar Irradiation) Time Series</div>', unsafe_allow_html=True)

    view_mode = st.radio(
        "Aggregation",
        ["Daily (All Regions Avg)", "Monthly Average", "Yearly Average"],
        horizontal=True,
        label_visibility="collapsed",
    )

    if view_mode == "Daily (All Regions Avg)":
        # Average all selected regions per day to produce one representative line
        ts = filtered.groupby("datetime")["solarenergy"].mean().reset_index()
        fig_ts = px.line(ts, x="datetime", y="solarenergy",
                         labels={"solarenergy": "Solar Energy (Solar Irradiation) (MJ/m²)", "datetime": ""},
                         title="Daily Average Solar Energy (Solar Irradiation)- All Selected Regions")
        fig_ts.update_traces(line=dict(color="#ffb500", width=1.5))
        # 30-day rolling average smooths noise and highlights seasonal trends
        ts["rolling30"] = ts["solarenergy"].rolling(30, center=True).mean()
        fig_ts.add_scatter(x=ts["datetime"], y=ts["rolling30"], mode="lines",
                           name="30-day MA", line=dict(color="#ff6b00", width=2.5, dash="dot"))

    elif view_mode == "Monthly Average":
        # Group by year+month so each bar represents one calendar month
        ts = filtered.groupby(["year", "month", "month_name"])["solarenergy"].mean().reset_index()
        ts["date"] = pd.to_datetime(ts["year"].astype(str) + "-" + ts["month"].astype(str) + "-01")
        ts = ts.sort_values("date")
        # Format date as "Mon YYYY" for proper x-axis display (e.g., "Jan 2021")
        ts["date_label"] = ts["date"].dt.strftime("%b %Y")
        # Convert year to string so it appears as discrete values (2021, 2022) not decimals (2021.5, 2022.5)
        ts["year_str"] = ts["year"].astype(str)
        fig_ts = px.bar(ts, x="date_label", y="solarenergy", color="year_str",
                        labels={"solarenergy": "Solar Energy (Solar Irradiation) (MJ/m²)", "date_label": "Month", "year_str": "Year"},
                        title="Monthly Average Solar Energy (Solar Irradiation) by Year",
                        color_discrete_sequence=px.colors.sequential.YlOrRd)
    else:
        # Single bar per year - shows long-term trend at a glance
        ts = filtered.groupby("year")["solarenergy"].mean().reset_index()
        ts["year_str"] = ts["year"].astype(str)
        fig_ts = px.bar(ts, x="year_str", y="solarenergy",
                        labels={"solarenergy": "Solar Energy (Solar Irradiation) (MJ/m²)", "year_str": "Year"},
                        title="Yearly Average Solar Energy (Solar Irradiation)",
                        color="solarenergy",
                        color_continuous_scale=SOLAR_COLORSCALE)

    fig_ts.update_layout(**PLOT_TEMPLATE["layout"], height=360, xaxis_tickangle=-45)
    st.plotly_chart(fig_ts, use_container_width=True)

    # -- Monthly Heatmap ---------------------------------------
    # Colour grid showing solar intensity per month for quick pattern spotting
    st.markdown('<div class="section-header">Monthly Solar Energy (Solar Irradiation) Heatmap</div>', unsafe_allow_html=True)
    col_a, col_b = st.columns([3, 1])
    with col_b:
        hm_dim = st.selectbox("Heatmap Rows", ["Region x Month", "Year x Month"])

    if hm_dim == "Region x Month":
        # Rows=regions, columns=months: see which area gets the most sun each month
        hm = filtered.groupby(["region", "month_name"])["solarenergy"].mean().reset_index()
        hm["month_name"] = pd.Categorical(hm["month_name"], categories=MONTH_ORDER, ordered=True)
        hm = hm.sort_values("month_name")
        hm_pivot = hm.pivot(index="region", columns="month_name", values="solarenergy")
    else:
        # Rows=years, columns=months: spot year-over-year seasonal change
        hm = filtered.groupby(["year", "month_name"])["solarenergy"].mean().reset_index()
        hm["month_name"] = pd.Categorical(hm["month_name"], categories=MONTH_ORDER, ordered=True)
        hm = hm.sort_values("month_name")
        hm_pivot = hm.pivot(index="year", columns="month_name", values="solarenergy")

    # px.imshow renders the pivot table as a colour grid (heatmap)
    fig_hm = px.imshow(
        hm_pivot,
        color_continuous_scale=SOLAR_COLORSCALE,
        labels={"color": "Solar Energy (Solar Irradiation) (MJ/m²)"},
        title="Average Solar Energy (Solar Irradiation) Heatmap",
        aspect="auto",
    )
    fig_hm.update_layout(**PLOT_TEMPLATE["layout"], height=380)
    st.plotly_chart(fig_hm, use_container_width=True)

    # -- Seasonal Boxplot --------------------------------------
    # Box plot reveals spread, median and outliers per month -
    # useful for understanding variability in solar output
    st.markdown('<div class="section-header">Monthly Distribution (Box Plot)</div>', unsafe_allow_html=True)
    box_df = filtered.copy()
    # Cast month_name to Categorical so months appear in correct calendar order
    box_df["month_name"] = pd.Categorical(box_df["month_name"], categories=MONTH_ORDER, ordered=True)
    fig_box = px.box(
        box_df.sort_values("month_name"),
        x="month_name", y="solarenergy",
        color="month_name",
        color_discrete_sequence=px.colors.sequential.YlOrRd,
        labels={"solarenergy": "Solar Energy (Solar Irradiation) (MJ/m²)", "month_name": "Month"},
        title="Monthly Solar Energy (Solar Irradiation) Distribution",
    )
    fig_box.update_layout(**PLOT_TEMPLATE["layout"], height=360, showlegend=False)
    st.plotly_chart(fig_box, use_container_width=True)


# ═══════════════════════════════════════════════════════
#  TAB 2 – 2026 FORECAST
#  Shows the ML-predicted district-wide solar values for 2026
#  with a drilldown panel, historical comparison, and download
# ═══════════════════════════════════════════════════════
with tab2:

    st.markdown('<div class="section-header">2026 Monthly District-Wide Solar Irradiation Forecast</div>', unsafe_allow_html=True)

    # Split into two columns: left = monthly details panel, right = bar chart
    t2_col1, t2_col2 = st.columns([1, 2.5])

    with t2_col1:
        st.markdown('<div style="font-size:0.9rem; font-weight:700; color:#ffb500; margin-bottom:8px; text-transform:uppercase; letter-spacing:0.05em;">Monthly Drilldown</div>', unsafe_allow_html=True)
        # Dropdown lets user pick a specific month to inspect its weather details
        sel_month = st.selectbox("Select Month", options=["All Months"] + MONTH_ORDER, label_visibility="collapsed")

        if sel_month != "All Months":
            # Fetch the single row for the selected month from the forecast data
            m_data = fore[fore["month_name"] == sel_month].iloc[0]
            # Render a styled card with all weather metrics for that month
            st.markdown(f"""
            <div class="metric-card" style="text-align:left; padding:20px; margin-top:12px;">
                <div style="font-size:1.4rem; font-weight:800; color:#f1f5f9; margin-bottom:4px;">{sel_month} 2026</div>
                <div style="font-size:0.8rem; color:#a855f7; font-weight:600; margin-bottom:16px;">{m_data['season']}</div>
                <div style="font-size:2rem; font-weight:800; background:linear-gradient(90deg,#ffb500,#ff6b00); -webkit-background-clip:text; -webkit-text-fill-color:transparent; line-height:1;">
                    {m_data['predicted_solar']:.2f} <span style="font-size:0.9rem; -webkit-text-fill-color:#94a3b8; font-weight:500;">MJ/m²</span>
                </div>
                <div style="font-size:0.75rem; color:#64748b; margin-top:4px; text-transform:uppercase; font-weight:600;">Predicted Solar</div>
                <hr style="border:0; height:1px; background:rgba(255,255,255,0.08); margin:16px 0;">
                <div style="display:grid; grid-template-columns: 1fr 1fr; gap:12px;">
                    <div>
                        <div style="font-size:1.1rem; font-weight:700; color:#e2e8f0;">{m_data['cloudcover']:.1f}%</div>
                        <div style="font-size:0.7rem; color:#94a3b8; text-transform:uppercase;">Cloud Cover</div>
                    </div>
                    <div>
                        <div style="font-size:1.1rem; font-weight:700; color:#e2e8f0;">{m_data['uvindex']:.1f}</div>
                        <div style="font-size:0.7rem; color:#94a3b8; text-transform:uppercase;">UV Index</div>
                    </div>
                    <div>
                        <div style="font-size:1.1rem; font-weight:700; color:#e2e8f0;">{m_data['humidity']:.1f}%</div>
                        <div style="font-size:0.7rem; color:#94a3b8; text-transform:uppercase;">Humidity</div>
                    </div>
                    <div>
                        <div style="font-size:1.1rem; font-weight:700; color:#e2e8f0;">{m_data['temp']:.1f}°F</div>
                        <div style="font-size:0.7rem; color:#94a3b8; text-transform:uppercase;">Temperature</div>
                    </div>
                </div>
            </div>
            """, unsafe_allow_html=True)
        else:
            # Prompt the user to select a month when none is chosen
            st.markdown("""
            <div class="info-box" style="margin-top:12px;">
                <strong style="color:#e2e8f0;">Select a month</strong> above to view specific details such as Cloud Cover, UV Index, Temp, and Humidity for that month.
            </div>
            """, unsafe_allow_html=True)

    with t2_col2:
        # Colour each bar by its meteorological season for quick reading
        SEASON_COLORS = {
            "NE Monsoon":      "#fbbf24",   # Warm amber – dry, sunny period
            "SW Monsoon":      "#4ade80",   # Green – wet season
            "Inter-Monsoon 1": "#fb923c",   # Orange – transitional period
            "Inter-Monsoon 2": "#f472b6",   # Pink – second transitional period
        }
        fore["color"] = fore["season"].map(SEASON_COLORS).fillna("#94a3b8")

        # Build grouped bar chart – one group per season so the legend is meaningful
        fig_fore = go.Figure()
        for season, grp in fore.groupby("season"):
            fig_fore.add_bar(
                x=grp["month_name"],
                y=grp["predicted_solar"],
                name=season,
                marker_color=SEASON_COLORS.get(season, "#94a3b8"),
                text=grp["predicted_solar"].round(2),
                textposition="outside",    # Show value labels above each bar
                textfont=dict(color="#f1f5f9", size=11),
            )
        fig_fore.update_layout(
            **PLOT_TEMPLATE["layout"],
            barmode="group",
            height=420,
            title_text="2026 Predicted Monthly Solar Energy (Solar Irradiation)by Season"
        )
        fig_fore.update_xaxes(categoryorder="array", categoryarray=MONTH_ORDER)  # Force Jan→Dec order
        fig_fore.update_yaxes(title_text="Predicted Solar Energy (Solar Irradiation) (MJ/m²)")
        st.plotly_chart(fig_fore, use_container_width=True)

    # ── Forecast vs Historical Comparison ────────────────
    st.markdown('<div class="section-header">2026 District-Wide Forecast vs Historical Average</div>', unsafe_allow_html=True)

    hist_monthly = hist.groupby("month")["solarenergy"].mean().reset_index()
    hist_monthly["month_name"] = hist_monthly["month"].apply(lambda x: MONTH_ORDER[x-1])

    comp = pd.merge(
        fore[["month_name", "predicted_solar", "season"]],
        hist_monthly[["month_name", "solarenergy"]],
        on="month_name", how="left"
    )
    comp["month_name"] = pd.Categorical(comp["month_name"], categories=MONTH_ORDER, ordered=True)
    comp = comp.sort_values("month_name")
    comp["delta"] = comp["predicted_solar"] - comp["solarenergy"]

    fig_comp = go.Figure()
    fig_comp.add_bar(x=comp["month_name"], y=comp["solarenergy"],
                     name="Historical Avg (2021-2025)",
                     marker_color="rgba(148,163,184,0.5)",
                     marker_line=dict(color="rgba(148,163,184,0.8)", width=1))
    fig_comp.add_bar(x=comp["month_name"], y=comp["predicted_solar"],
                     name="2026 Forecast",
                     marker_color="rgba(255,181,0,0.7)",
                     marker_line=dict(color="#ffb500", width=1))
    fig_comp.update_layout(
        **PLOT_TEMPLATE["layout"],
        barmode="group", height=380,
        title_text="Historical Average vs 2026 Forecast"
    )
    fig_comp.update_yaxes(title_text="Solar Energy (Solar Irradiation) (MJ/m²)")
    st.plotly_chart(fig_comp, use_container_width=True)

    # ── Delta Chart ─────────────────────────────────────
    st.markdown('<div class="section-header">Forecast Deviation from Historical Average</div>', unsafe_allow_html=True)
    colors_delta = ["#4ade80" if d >= 0 else "#f87171" for d in comp["delta"]]
    fig_delta = go.Figure(go.Bar(
        x=comp["month_name"], y=comp["delta"],
        marker_color=colors_delta,
        text=comp["delta"].round(2),
        textposition="outside",
        textfont=dict(color="#f1f5f9"),
    ))
    fig_delta.add_hline(y=0, line_dash="dot", line_color="rgba(255,255,255,0.3)")
    fig_delta.update_layout(
        **PLOT_TEMPLATE["layout"],
        height=320,
        title_text="2026 Forecast Δ vs Historical Average"
    )
    fig_delta.update_yaxes(title_text="Δ Solar Energy (Solar Irradiation) (MJ/m²)")
    st.plotly_chart(fig_delta, use_container_width=True)

    # ── Season Summary Cards ─────────────────────────────
    st.markdown('<div class="section-header">2026 Season Summary</div>', unsafe_allow_html=True)
    season_summary = fore.groupby("season").agg(
        avg_solar=("predicted_solar", "mean"),
        avg_uv=("uvindex", "mean"),
        avg_cloud=("cloudcover", "mean"),
        avg_hum=("humidity", "mean"),
        months=("month_name", lambda x: ", ".join(x))
    ).reset_index()

    SEASON_CSS_CLASS = {
        "NE Monsoon": "season-ne",
        "SW Monsoon": "season-sw",
        "Inter-Monsoon 1": "season-im",
        "Inter-Monsoon 2": "season-im",
    }

    scols = st.columns(len(season_summary))
    for col, (_, row) in zip(scols, season_summary.iterrows()):
        cls = SEASON_CSS_CLASS.get(row["season"], "season-im")
        col.markdown(f"""
        <div class="metric-card" style="text-align:left; padding:18px;">
            <span class="season-badge {cls}">{row['season']}</span>
            <div style="margin-top:10px; font-size:1.6rem; font-weight:800;
                        background:linear-gradient(90deg,#ffb500,#ff6b00);
                        -webkit-background-clip:text; -webkit-text-fill-color:transparent;">
                {row['avg_solar']:.2f} <span style="font-size:0.85rem; font-weight:400; -webkit-text-fill-color:#94a3b8;">MJ/m²</span>
            </div>
            <div style="font-size:0.76rem; color:#64748b; margin-top:8px;">
                UV: {row['avg_uv']:.1f} &nbsp;|&nbsp; Cloud: {row['avg_cloud']:.1f}%<br>
                Humidity: {row['avg_hum']:.1f}%<br>
                Months: {row['months']}
            </div>
        </div>
        """, unsafe_allow_html=True)

    # ── Forecast Table ───────────────────────────────────
    with st.expander("📋 Full 2026 District-Wide Forecast Data Table"):
        display_fore = fore.copy()
        display_fore = display_fore[["month_name","season","predicted_solar","uvindex","cloudcover","humidity","temp","precipcover"]]
        display_fore.columns = ["Month","Season","Pred. Solar (MJ/m²)","UV Index","Cloud Cover (%)","Humidity (%)","Temp (°F)","Precip Cover (%)"]
        display_fore["Pred. Solar (MJ/m²)"] = display_fore["Pred. Solar (MJ/m²)"].round(3)
        st.dataframe(display_fore, use_container_width=True, hide_index=True)

    # ── Best & Worst Month Highlights ────────────────────
    st.markdown('<div class="section-header">Best & Worst Performing Months</div>', unsafe_allow_html=True)
    best_month = fore.loc[fore["predicted_solar"].idxmax()]
    worst_month = fore.loc[fore["predicted_solar"].idxmin()]
    
    col_b, col_w = st.columns(2)
    col_b.info(f"**🌟 Best Month: {best_month['month_name']}**\n\nExpected Solar Energy: **{best_month['predicted_solar']:.2f} MJ/m²**\n\nSeason: {best_month['season']}")
    col_w.warning(f"**⚠️ Worst Month: {worst_month['month_name']}**\n\nExpected Solar Energy: **{worst_month['predicted_solar']:.2f} MJ/m²**\n\nSeason: {worst_month['season']}")

    # ── Practical Interpretation ────────────────────────
    st.markdown('<div class="section-header">Practical Interpretation</div>', unsafe_allow_html=True)
    st.markdown(f"""
    <div class="info-box-solar">
        <strong>What this means for solar generation:</strong><br><br>
        • High-yield months (like <b>{best_month['month_name']}</b>) are optimal for maximizing energy production and storing excess power.<br>
        • Low-yield months (like <b>{worst_month['month_name']}</b>) will require reliance on grid power or backup storage due to lower solar irradiation.<br>
        • Overall, the district-wide forecast provides a comprehensive outlook for solar grid planning across Colombo 01-10.
    </div>
    """, unsafe_allow_html=True)

    # ── Prominent Download Section ────────────────────────
    st.markdown('<div class="section-header">⬇️ Download District-Wide Data</div>', unsafe_allow_html=True)
    st.info("Download the complete 2026 District-wide forecast data for further analysis.")
    csv_data = fore.to_csv(index=False).encode('utf-8')
    st.download_button(
        label="📥 Download 2026 District-Wide Forecast Data (CSV)",
        data=csv_data,
        file_name="Forecast_2026_with_Historical.csv",
        mime="text/csv",
        type="primary",
        use_container_width=True
    )

# ─────────────────────────────────────────────────────────
#  FOOTER
# ─────────────────────────────────────────────────────────
st.markdown("---")
st.markdown("""
<div style='text-align:center; padding:20px 0; color:#475569; font-size:0.78rem;'>
    ☀️ <b style='color:#ffb500'>Solar Irradiation Forecasting Dashboard</b> &nbsp;|&nbsp;
    Colombo District, Sri Lanka &nbsp;|&nbsp;
    Final Year Research Project &nbsp;|&nbsp;
    Data: 2021–2025 Historical + 2026 Forecast
</div>
""", unsafe_allow_html=True)
