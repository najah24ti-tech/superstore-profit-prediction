
import streamlit as st
import pandas as pd
import plotly.express as px
from style import apply_style, page_header, footer

st.set_page_config(
    page_title="Evaluasi Model",
    page_icon="📈",
    layout="wide"
)

apply_style()

page_header(
    "Evaluasi Model",
    "Perbandingan performa lima algoritma Machine Learning.",
    "📈"
)

# Data evaluasi dari Google Colab
hasil = pd.DataFrame({
    "Model": [
        "Dummy Classifier",
        "Logistic Regression",
        "Decision Tree",
        "Random Forest",
        "Gradient Boosting"
    ],
    "Accuracy": [0.8064, 0.9410, 0.9290, 0.9445, 0.9500],
    "Precision": [0.4032, 0.9107, 0.8792, 0.9291, 0.9394],
    "Recall": [0.5000, 0.8976, 0.9010, 0.8880, 0.8963],
    "F1-Score": [0.4464, 0.9040, 0.8895, 0.9067, 0.9158],
    "ROC-AUC": [0.5000, 0.9827, 0.9034, 0.9776, 0.9849]
})

st.divider()

st.subheader("Model dengan Performa Terbaik")

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("""
    <div class="metric-card blue-card">
        <div class="metric-icon">🎯</div>
        <div class="metric-label">Accuracy Terbaik</div>
        <div class="metric-value">95.00%</div>
        <p>Gradient Boosting</p>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="metric-card purple-card">
        <div class="metric-icon">⚖️</div>
        <div class="metric-label">F1-Score Terbaik</div>
        <div class="metric-value">91.58%</div>
        <p>Gradient Boosting</p>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown("""
    <div class="metric-card green-card">
        <div class="metric-icon">📊</div>
        <div class="metric-label">ROC-AUC Terbaik</div>
        <div class="metric-value">98.49%</div>
        <p>Gradient Boosting</p>
    </div>
    """, unsafe_allow_html=True)

st.divider()

st.subheader("Tabel Perbandingan Hasil Evaluasi")

st.dataframe(
    hasil.style.format({
        "Accuracy": "{:.4f}",
        "Precision": "{:.4f}",
        "Recall": "{:.4f}",
        "F1-Score": "{:.4f}",
        "ROC-AUC": "{:.4f}"
    }).background_gradient(
        subset=[
            "Accuracy", "Precision", "Recall",
            "F1-Score", "ROC-AUC"
        ],
        cmap="PuBu"
    ),
    use_container_width=True,
    hide_index=True
)

st.divider()

st.subheader("Grafik Perbandingan Performa Model")

hasil_grafik = hasil.melt(
    id_vars="Model",
    var_name="Metrik",
    value_name="Nilai"
)

warna_metrik = {
    "Accuracy": "#829DD1",
    "Precision": "#B39ACF",
    "Recall": "#83B9A5",
    "F1-Score": "#E5B6A5",
    "ROC-AUC": "#78AFAF"
}

fig = px.bar(
    hasil_grafik,
    x="Model",
    y="Nilai",
    color="Metrik",
    barmode="group",
    color_discrete_map=warna_metrik,
    text_auto=".3f",
    range_y=[0, 1.08]
)

fig.update_layout(
    template="plotly_white",
    height=480,
    xaxis_title="Algoritma",
    yaxis_title="Nilai Evaluasi",
    font=dict(color="#414960"),
    paper_bgcolor="#FFFFFF",
    plot_bgcolor="#FFFFFF",
    legend_title="Metrik",
    margin=dict(l=20, r=20, t=30, b=40)
)

st.plotly_chart(
    fig,
    use_container_width=True
)

st.divider()

st.subheader("Kesimpulan Evaluasi")

st.success(
    "Gradient Boosting memiliki performa terbaik pada "
    "Accuracy (95%), Precision (93,94%), F1-Score (91,58%), "
    "dan ROC-AUC (98,49%). Decision Tree memiliki Recall "
    "tertinggi sebesar 90,10%."
)

st.write(
    "Berdasarkan hasil perbandingan, Gradient Boosting dipilih "
    "sebagai model untuk fitur prediksi keuntungan pada aplikasi."
)

footer()
