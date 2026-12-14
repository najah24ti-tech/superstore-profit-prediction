
import streamlit as st

def apply_style():
    st.markdown("""
    <style>
    /* Background */
    .stApp {
        background: #F7F8FC;
        color: #30364A;
    }

    .block-container {
        max-width: 1500px;
        padding: 2rem 3rem;
    }

    /* Sidebar */
    [data-testid="stSidebar"] {
        background: linear-gradient(
            180deg, #E6EAF8 0%, #EDE8F5 100%
        );
        border-right: 1px solid #D9DDED;
    }

    [data-testid="stSidebar"] p {
        color: #39435C;
        font-weight: 600;
    }

    /* Typography */
    h1, h2, h3 {
        color: #30364A !important;
        font-weight: 750 !important;
    }

    p, label, li {
        color: #58627A;
    }

    /* Header */
    .page-subtitle {
        color: #81899D;
        font-size: 15px;
        margin-top: -8px;
        margin-bottom: 25px;
    }

    /* Cards */
    .soft-card {
        background: #FFFFFF;
        border: 1px solid #E9EBF2;
        border-radius: 18px;
        padding: 22px;
        box-shadow: 0 4px 14px rgba(62,73,112,0.06);
        margin-bottom: 15px;
    }

    .metric-card {
        border-radius: 18px;
        padding: 20px;
        min-height: 135px;
        box-shadow: 0 4px 14px rgba(62,73,112,0.05);
        border: 1px solid rgba(255,255,255,0.8);
    }

    .blue-card { background: #DFE9FA; }
    .purple-card { background: #EAE1F5; }
    .green-card { background: #DDEEE5; }
    .peach-card { background: #F7E7DA; }

    .metric-label {
        color: #65708A;
        font-size: 13px;
        font-weight: 600;
        margin-bottom: 10px;
    }

    .metric-value {
        color: #30364A;
        font-size: 26px;
        font-weight: 800;
    }

    .metric-icon {
        font-size: 23px;
        margin-bottom: 9px;
    }

    /* Charts */
    [data-testid="stPlotlyChart"] {
        background: #FFFFFF;
        border: 1px solid #E9EBF2;
        border-radius: 16px;
        padding: 8px;
        box-shadow: 0 3px 12px rgba(62,73,112,0.04);
    }

    /* Inputs */
    .stTextInput input,
    .stNumberInput input,
    .stSelectbox div[data-baseweb="select"],
    .stMultiSelect div[data-baseweb="select"] {
        border-radius: 10px;
    }

    /* Buttons */
    .stButton button,
    .stDownloadButton button {
        border-radius: 11px;
        border: 1px solid #C9D5F0;
        background: #DCE7F7;
        color: #34415E;
        font-weight: 650;
        transition: 0.2s;
    }

    .stButton button:hover,
    .stDownloadButton button:hover {
        background: #C9D5F0;
        border-color: #AABCE0;
        color: #28344F;
    }

    /* Tables */
    [data-testid="stDataFrame"] {
        border: 1px solid #E5E8F0;
        border-radius: 13px;
        overflow: hidden;
    }

    /* Alerts */
    [data-testid="stAlert"] {
        border-radius: 13px;
    }

    /* Divider */
    hr {
        border-color: #E4E7F0;
    }

    /* Footer */
    .footer {
        text-align: center;
        color: #9299AA;
        font-size: 12px;
        padding: 25px 0 5px 0;
    }
    </style>
    """, unsafe_allow_html=True)


def page_header(title, subtitle, icon="📊"):
    st.markdown(
        f"""
        <h1>{icon} {title}</h1>
        <div class="page-subtitle">{subtitle}</div>
        """,
        unsafe_allow_html=True
    )


def footer():
    st.markdown("""
    <div class="footer">
        Superstore Analytics & Profit Prediction System
        <br>
        Proyek UAS Machine Learning
    </div>
    """, unsafe_allow_html=True)
