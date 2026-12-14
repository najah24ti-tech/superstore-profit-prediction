
import streamlit as st

# ==========================================
# KONFIGURASI HALAMAN
# ==========================================

st.set_page_config(
    page_title="Superstore Analytics",
    page_icon=":material/analytics:",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ==========================================
# NAVIGASI SIDEBAR
# ==========================================

dashboard = st.Page(
    "dashboard.py",
    title="Dashboard",
    icon=":material/home:",
    default=True
)

data_transaksi = st.Page(
    "pages/1_Data_Transaksi.py",
    title="Data Transaksi",
    icon=":material/receipt_long:"
)

prediksi = st.Page(
    "pages/2_Prediksi_Keuntungan.py",
    title="Prediksi Keuntungan",
    icon=":material/auto_awesome:"
)

evaluasi = st.Page(
    "pages/3_Evaluasi_Model.py",
    title="Evaluasi Model",
    icon=":material/analytics:"
)

tentang = st.Page(
    "pages/4_Tentang_Proyek.py",
    title="Tentang Proyek",
    icon=":material/info:"
)

# ==========================================
# MENJALANKAN NAVIGASI
# ==========================================

pages = {
    "MENU UTAMA": [
        dashboard,
        data_transaksi,
        prediksi,
        evaluasi,
        tentang
    ]
}

pg = st.navigation(
    pages,
    position="sidebar",
    expanded=True
)

pg.run()
