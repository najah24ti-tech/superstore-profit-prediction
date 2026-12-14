
import streamlit as st
import pandas as pd
import plotly.express as px

# ==========================================
# CUSTOM CSS - SOFT MODERN PASTEL
# ==========================================

st.markdown("""
<style>

/* Background utama */
.stApp {
    background-color: #F7F8FC;
    color: #30364A;
}

/* Area konten */
.block-container {
    padding: 2rem 3rem 3rem 3rem;
    max-width: 1500px;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background: linear-gradient(
        180deg,
        #E6EAF8 0%,
        #EDE8F5 100%
    );
    border-right: 1px solid #D9DDED;
}

[data-testid="stSidebar"] p {
    color: #39435C;
    font-weight: 500;
}

/* Judul utama */
.main-title {
    font-size: 34px;
    font-weight: 800;
    color: #30364A;
    margin-bottom: 5px;
}

.subtitle {
    color: #777F96;
    font-size: 15px;
    margin-bottom: 25px;
}

/* Section title */
.section-title {
    font-size: 21px;
    font-weight: 750;
    color: #343B52;
    margin-top: 15px;
    margin-bottom: 18px;
}

/* Kartu statistik */
.metric-card {
    padding: 22px;
    border-radius: 18px;
    min-height: 135px;
    box-shadow: 0 4px 14px rgba(62, 73, 112, 0.06);
    border: 1px solid rgba(255,255,255,0.8);
}

.metric-blue {
    background: #DFE9FA;
}

.metric-purple {
    background: #EAE1F5;
}

.metric-green {
    background: #DDEEE5;
}

.metric-peach {
    background: #F7E7DA;
}

.metric-label {
    font-size: 13px;
    color: #65708A;
    font-weight: 600;
    margin-bottom: 12px;
}

.metric-value {
    font-size: 27px;
    font-weight: 800;
    color: #30364A;
}

.metric-icon {
    font-size: 23px;
    margin-bottom: 10px;
}

/* Chart container */
[data-testid="stPlotlyChart"] {
    background: #FFFFFF;
    border-radius: 16px;
    padding: 10px;
    border: 1px solid #E9EBF2;
    box-shadow: 0 3px 12px rgba(62, 73, 112, 0.04);
}

/* Divider */
hr {
    border-color: #E4E7F0;
}

/* Tombol */
.stButton button,
.stDownloadButton button {
    border-radius: 10px;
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


# ==========================================
# MEMBACA DATASET
# ==========================================

@st.cache_data
def load_data():
    df = pd.read_csv(
        "data/Sample - Superstore.csv",
        encoding="latin1"
    )

    df["Order Date"] = pd.to_datetime(df["Order Date"])

    df["Profit_Status"] = df["Profit"].apply(
        lambda x: "Menguntungkan" if x > 0 else "Merugi"
    )

    df["Order_Month"] = (
        df["Order Date"].dt.to_period("M").astype(str)
    )

    return df


df = load_data()


# ==========================================
# HEADER DASHBOARD
# ==========================================

st.markdown("""
<div class="main-title">
    📊 Superstore Analytics
</div>

<div class="subtitle">
    Dashboard analisis penjualan dan prediksi keuntungan
    menggunakan Machine Learning.
</div>
""", unsafe_allow_html=True)

st.divider()


# ==========================================
# RINGKASAN DATA
# ==========================================

st.markdown(
    '<div class="section-title">Ringkasan Data Transaksi</div>',
    unsafe_allow_html=True
)

total_transaksi = len(df)
total_penjualan = df["Sales"].sum()
total_keuntungan = df["Profit"].sum()
total_produk = df["Product ID"].nunique()

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.markdown(f"""
    <div class="metric-card metric-blue">
        <div class="metric-icon">🧾</div>
        <div class="metric-label">Total Transaksi</div>
        <div class="metric-value">{total_transaksi:,}</div>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown(f"""
    <div class="metric-card metric-purple">
        <div class="metric-icon">💰</div>
        <div class="metric-label">Total Penjualan</div>
        <div class="metric-value">${total_penjualan:,.0f}</div>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown(f"""
    <div class="metric-card metric-green">
        <div class="metric-icon">📈</div>
        <div class="metric-label">Total Keuntungan</div>
        <div class="metric-value">${total_keuntungan:,.0f}</div>
    </div>
    """, unsafe_allow_html=True)

with col4:
    st.markdown(f"""
    <div class="metric-card metric-peach">
        <div class="metric-icon">📦</div>
        <div class="metric-label">Total Produk</div>
        <div class="metric-value">{total_produk:,}</div>
    </div>
    """, unsafe_allow_html=True)


st.markdown("<br>", unsafe_allow_html=True)
st.divider()


# ==========================================
# GRAFIK PENJUALAN DAN KEUNTUNGAN
# ==========================================

st.markdown(
    '<div class="section-title">Analisis Penjualan dan Keuntungan</div>',
    unsafe_allow_html=True
)

warna_kategori = {
    "Furniture": "#8EA9DB",
    "Office Supplies": "#B8A1D9",
    "Technology": "#78B6A5"
}

col1, col2 = st.columns(2)

# Grafik penjualan kategori
with col1:
    sales_category = (
        df.groupby("Category", as_index=False)["Sales"]
        .sum()
    )

    fig_sales = px.bar(
        sales_category,
        x="Category",
        y="Sales",
        color="Category",
        color_discrete_map=warna_kategori,
        title="Penjualan Berdasarkan Kategori",
        text_auto=".2s"
    )

    fig_sales.update_layout(
        template="plotly_white",
        showlegend=False,
        height=380,
        margin=dict(l=20, r=20, t=65, b=30),
        font=dict(color="#414960"),
        plot_bgcolor="#FFFFFF",
        paper_bgcolor="#FFFFFF"
    )

    fig_sales.update_traces(
        marker_line_width=0,
        textposition="outside"
    )

    st.plotly_chart(
        fig_sales,
        use_container_width=True
    )


# Grafik keuntungan kategori
with col2:
    profit_category = (
        df.groupby("Category", as_index=False)["Profit"]
        .sum()
    )

    fig_profit = px.bar(
        profit_category,
        x="Category",
        y="Profit",
        color="Category",
        color_discrete_map=warna_kategori,
        title="Keuntungan Berdasarkan Kategori",
        text_auto=".2s"
    )

    fig_profit.update_layout(
        template="plotly_white",
        showlegend=False,
        height=380,
        margin=dict(l=20, r=20, t=65, b=30),
        font=dict(color="#414960"),
        plot_bgcolor="#FFFFFF",
        paper_bgcolor="#FFFFFF"
    )

    fig_profit.update_traces(
        marker_line_width=0,
        textposition="outside"
    )

    st.plotly_chart(
        fig_profit,
        use_container_width=True
    )


# ==========================================
# TREN PENJUALAN BULANAN
# ==========================================

st.divider()

st.markdown(
    '<div class="section-title">Tren Penjualan Bulanan</div>',
    unsafe_allow_html=True
)

monthly_sales = (
    df.groupby("Order_Month", as_index=False)["Sales"]
    .sum()
)

fig_monthly = px.line(
    monthly_sales,
    x="Order_Month",
    y="Sales",
    markers=True,
    title="Perkembangan Penjualan Januari 2014 - Desember 2017"
)

fig_monthly.update_traces(
    line=dict(color="#829DD1", width=3),
    marker=dict(color="#829DD1", size=7)
)

fig_monthly.update_layout(
    template="plotly_white",
    height=400,
    margin=dict(l=20, r=20, t=65, b=30),
    font=dict(color="#414960"),
    plot_bgcolor="#FFFFFF",
    paper_bgcolor="#FFFFFF",
    xaxis_title="Bulan",
    yaxis_title="Total Penjualan"
)

st.plotly_chart(
    fig_monthly,
    use_container_width=True
)


# ==========================================
# DISTRIBUSI STATUS KEUNTUNGAN
# ==========================================

st.divider()

st.markdown(
    '<div class="section-title">Distribusi Status Keuntungan</div>',
    unsafe_allow_html=True
)

col1, col2 = st.columns([1.2, 1])

with col1:
    status_data = (
        df["Profit_Status"]
        .value_counts()
        .reset_index()
    )

    status_data.columns = ["Status", "Jumlah"]

    fig_status = px.pie(
        status_data,
        names="Status",
        values="Jumlah",
        hole=0.62,
        color="Status",
        color_discrete_map={
            "Menguntungkan": "#78B6A5",
            "Merugi": "#E7A5A5"
        },
        title="Perbandingan Transaksi"
    )

    fig_status.update_traces(
        textposition="inside",
        textinfo="percent+label"
    )

    fig_status.update_layout(
        template="plotly_white",
        height=390,
        margin=dict(l=20, r=20, t=65, b=20),
        font=dict(color="#414960"),
        paper_bgcolor="#FFFFFF"
    )

    st.plotly_chart(
        fig_status,
        use_container_width=True
    )

with col2:
    jumlah_untung = (
        df["Profit_Status"] == "Menguntungkan"
    ).sum()

    jumlah_rugi = (
        df["Profit_Status"] == "Merugi"
    ).sum()

    persen_untung = jumlah_untung / len(df) * 100
    persen_rugi = jumlah_rugi / len(df) * 100

    st.markdown("<br><br>", unsafe_allow_html=True)

    st.markdown(f"""
    <div class="metric-card metric-green">
        <div class="metric-icon">✅</div>
        <div class="metric-label">Transaksi Menguntungkan</div>
        <div class="metric-value">{jumlah_untung:,}</div>
        <p>{persen_untung:.1f}% dari seluruh transaksi</p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    st.markdown(f"""
    <div class="metric-card metric-peach">
        <div class="metric-icon">⚠️</div>
        <div class="metric-label">Transaksi Merugi</div>
        <div class="metric-value">{jumlah_rugi:,}</div>
        <p>{persen_rugi:.1f}% dari seluruh transaksi</p>
    </div>
    """, unsafe_allow_html=True)


# ==========================================
# FOOTER
# ==========================================

st.markdown("""
<div class="footer">
    Superstore Analytics & Profit Prediction System
    <br>
    Proyek UAS Machine Learning
</div>
""", unsafe_allow_html=True)
