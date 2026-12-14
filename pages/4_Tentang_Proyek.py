
import streamlit as st
from style import apply_style, page_header, footer

st.set_page_config(
    page_title="Tentang Proyek",
    page_icon="ℹ️",
    layout="wide"
)

apply_style()

page_header(
    "Tentang Proyek",
    "Informasi mengenai sistem, dataset, metode, dan teknologi yang digunakan.",
    "ℹ️"
)

st.divider()

st.markdown("""
<div class="soft-card">
    <h3>📊 Superstore Analytics & Profit Prediction System</h3>
    <p>
        Aplikasi berbasis web yang dibuat untuk menganalisis data
        transaksi Sample Superstore dan memprediksi status keuntungan
        menggunakan Machine Learning.
    </p>
</div>
""", unsafe_allow_html=True)

st.subheader("🎯 Tujuan Proyek")

col1, col2 = st.columns(2)

with col1:
    st.markdown("""
    <div class="soft-card">
        <h4>📈 Analisis Data</h4>
        <p>Menganalisis data transaksi penjualan Superstore.</p>
    </div>
    <div class="soft-card">
        <h4>📊 Visualisasi</h4>
        <p>Menampilkan informasi penjualan dan keuntungan dalam dashboard.</p>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="soft-card">
        <h4>🤖 Perbandingan Model</h4>
        <p>Membandingkan performa beberapa algoritma Machine Learning.</p>
    </div>
    <div class="soft-card">
        <h4>🔮 Prediksi</h4>
        <p>Membangun model untuk memprediksi status keuntungan transaksi.</p>
    </div>
    """, unsafe_allow_html=True)

st.divider()

st.subheader("📁 Informasi Dataset")

col1, col2 = st.columns(2)

with col1:
    st.markdown("""
    <div class="metric-card blue-card">
        <div class="metric-icon">🧾</div>
        <div class="metric-label">Jumlah Transaksi</div>
        <div class="metric-value">9.994</div>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="metric-card purple-card">
        <div class="metric-icon">📑</div>
        <div class="metric-label">Jumlah Kolom Awal</div>
        <div class="metric-value">21</div>
    </div>
    """, unsafe_allow_html=True)

st.divider()

st.subheader("🧠 Algoritma Machine Learning")

algoritma = [
    ("Dummy Classifier", "Model pembanding dasar."),
    ("Logistic Regression", "Algoritma klasifikasi berbasis regresi logistik."),
    ("Decision Tree", "Model klasifikasi berbentuk struktur pohon."),
    ("Random Forest", "Gabungan beberapa pohon keputusan."),
    ("Gradient Boosting", "Model ensemble yang dipilih untuk prediksi.")
]

for nama, deskripsi in algoritma:
    st.markdown(f"""
    <div class="soft-card">
        <b>{nama}</b>
        <p>{deskripsi}</p>
    </div>
    """, unsafe_allow_html=True)

st.divider()

st.subheader("🏆 Model Terpilih")

st.markdown("""
<div class="metric-card green-card">
    <div class="metric-icon">✨</div>
    <div class="metric-label">Gradient Boosting</div>
    <div class="metric-value">95.00% Accuracy</div>
    <p>F1-Score: 91,58% | ROC-AUC: 98,49%</p>
</div>
""", unsafe_allow_html=True)

st.divider()

st.subheader("🛠️ Teknologi yang Digunakan")

teknologi = [
    "Python",
    "Streamlit",
    "Pandas",
    "Plotly",
    "Scikit-learn",
    "Joblib"
]

col1, col2, col3 = st.columns(3)

for i, nama in enumerate(teknologi):
    with [col1, col2, col3][i % 3]:
        st.markdown(f"""
        <div class="soft-card" style="text-align:center;">
            <b>{nama}</b>
        </div>
        """, unsafe_allow_html=True)

footer()
