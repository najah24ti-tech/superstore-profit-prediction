
import streamlit as st
import pandas as pd
import joblib
from style import apply_style, page_header, footer

st.set_page_config(
    page_title="Prediksi Keuntungan",
    page_icon="🔮",
    layout="wide"
)

apply_style()

@st.cache_resource
def load_model():
    return joblib.load("models/gradient_boosting_pipeline.pkl")

model = load_model()

page_header(
    "Prediksi Keuntungan",
    "Prediksi status keuntungan transaksi menggunakan algoritma Gradient Boosting.",
    "🔮"
)

st.divider()

st.subheader("Input Data Transaksi")
st.write("Masukkan informasi transaksi yang ingin diprediksi.")

col1, col2 = st.columns(2)

with col1:
    sales = st.number_input(
        "💰 Nilai Penjualan ($)",
        min_value=0.01,
        value=100.0,
        step=10.0
    )

    quantity = st.number_input(
        "📦 Jumlah Produk",
        min_value=1,
        value=2,
        step=1
    )

with col2:
    discount = st.number_input(
        "🏷️ Diskon",
        min_value=0.0,
        max_value=1.0,
        value=0.0,
        step=0.05,
        format="%.2f"
    )

    order_month = st.selectbox(
        "📅 Bulan Transaksi",
        options=list(range(1, 13)),
        format_func=lambda x: [
            "Januari", "Februari", "Maret", "April",
            "Mei", "Juni", "Juli", "Agustus",
            "September", "Oktober", "November", "Desember"
        ][x - 1]
    )

st.divider()

st.subheader("Informasi Produk dan Pelanggan")

col3, col4 = st.columns(2)

with col3:
    category = st.selectbox(
        "Kategori Produk",
        ["Furniture", "Office Supplies", "Technology"]
    )

    sub_category = st.selectbox(
        "Sub-Kategori",
        [
            "Bookcases", "Chairs", "Labels", "Tables",
            "Storage", "Furnishings", "Art", "Phones",
            "Binders", "Appliances", "Paper", "Accessories",
            "Copiers", "Envelopes", "Fasteners",
            "Machines", "Supplies"
        ]
    )

with col4:
    segment = st.selectbox(
        "Segment Pelanggan",
        ["Consumer", "Corporate", "Home Office"]
    )

    region = st.selectbox(
        "Wilayah",
        ["Central", "East", "South", "West"]
    )

ship_mode = st.selectbox(
    "Metode Pengiriman",
    ["Standard Class", "Second Class", "First Class", "Same Day"]
)

st.divider()

if st.button(
    "🔍 Jalankan Prediksi",
    use_container_width=True
):
    input_data = pd.DataFrame([{
        "Sales": sales,
        "Quantity": quantity,
        "Discount": discount,
        "Order_Month": order_month,
        "Category": category,
        "Sub-Category": sub_category,
        "Segment": segment,
        "Region": region,
        "Ship Mode": ship_mode
    }])

    prediction = model.predict(input_data)[0]

    st.subheader("Hasil Prediksi")

    if prediction == "Menguntungkan":
        st.success(
            "✅ Transaksi diprediksi MENGUNTUNGKAN."
        )
    else:
        st.error(
            "⚠️ Transaksi diprediksi MERUGI."
        )

    if hasattr(model, "predict_proba"):
        probabilities = model.predict_proba(input_data)[0]
        kelas = list(model.classes_)
        confidence = probabilities[kelas.index(prediction)] * 100

        st.metric(
            "Tingkat Keyakinan Model",
            f"{confidence:.2f}%"
        )

    st.info(
        "Hasil ini merupakan prediksi model Gradient Boosting, "
        "bukan nilai keuntungan aktual transaksi."
    )

footer()
