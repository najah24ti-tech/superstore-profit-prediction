
import streamlit as st
import pandas as pd
from style import apply_style, page_header, footer

st.set_page_config(
    page_title="Data Transaksi",
    page_icon="📋",
    layout="wide"
)

apply_style()

@st.cache_data
def load_data():
    df = pd.read_csv(
        "data/Sample - Superstore.csv",
        encoding="latin1"
    )
    df["Profit_Status"] = df["Profit"].apply(
        lambda x: "Menguntungkan" if x > 0 else "Merugi"
    )
    return df

df = load_data()

page_header(
    "Data Transaksi",
    "Jelajahi, cari, dan filter seluruh data transaksi Superstore.",
    "📋"
)

st.divider()

st.subheader("Filter Data Transaksi")

col1, col2, col3 = st.columns(3)

with col1:
    kategori = st.multiselect(
        "Kategori Produk",
        sorted(df["Category"].unique())
    )

with col2:
    wilayah = st.multiselect(
        "Wilayah",
        sorted(df["Region"].unique())
    )

with col3:
    status = st.selectbox(
        "Status Keuntungan",
        ["Semua", "Menguntungkan", "Merugi"]
    )

kata_kunci = st.text_input(
    "🔎 Cari ID Transaksi atau Nama Produk",
    placeholder="Masukkan ID transaksi atau nama produk..."
)

data_filter = df.copy()

if kategori:
    data_filter = data_filter[
        data_filter["Category"].isin(kategori)
    ]

if wilayah:
    data_filter = data_filter[
        data_filter["Region"].isin(wilayah)
    ]

if status != "Semua":
    data_filter = data_filter[
        data_filter["Profit_Status"] == status
    ]

if kata_kunci:
    data_filter = data_filter[
        data_filter["Order ID"].str.contains(
            kata_kunci, case=False, na=False
        )
        |
        data_filter["Product Name"].str.contains(
            kata_kunci, case=False, na=False
        )
    ]

st.divider()

st.subheader("Hasil Data")

col1, col2 = st.columns(2)

with col1:
    st.markdown(f"""
    <div class="metric-card blue-card">
        <div class="metric-icon">🧾</div>
        <div class="metric-label">Jumlah Transaksi Ditemukan</div>
        <div class="metric-value">{len(data_filter):,}</div>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown(f"""
    <div class="metric-card green-card">
        <div class="metric-icon">💰</div>
        <div class="metric-label">Total Penjualan Hasil Filter</div>
        <div class="metric-value">${data_filter["Sales"].sum():,.2f}</div>
    </div>
    """, unsafe_allow_html=True)

kolom_tampil = [
    "Order ID",
    "Order Date",
    "Customer Name",
    "Category",
    "Sub-Category",
    "Product Name",
    "Sales",
    "Quantity",
    "Profit",
    "Profit_Status"
]

st.dataframe(
    data_filter[kolom_tampil],
    use_container_width=True,
    hide_index=True
)

csv = data_filter.to_csv(index=False).encode("utf-8")

st.download_button(
    "📥 Download Data CSV",
    data=csv,
    file_name="data_transaksi_superstore.csv",
    mime="text/csv",
    use_container_width=True
)

footer()
