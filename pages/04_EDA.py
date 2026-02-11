import streamlit as st
import pandas as pd
import plotly.express as px
from utils.ui_components import inject_custom_css, theory_card, insight_panel
from utils.data_engine import get_data

st.set_page_config(page_title="Modul 04: EDA", layout="wide")
inject_custom_css()

st.title("🔍 Modul 04: Exploratory Data Analysis (EDA)")

theory_card("Mengenal EDA", """
EDA adalah proses investigasi awal pada data untuk menemukan pola, anomali, serta menguji hipotesis melalui ringkasan statistik dan representasi grafis.
Tujuannya: 'Mendengar' apa yang ingin dicayakan oleh data sebelum kita melakukan modeling.
""")

df = get_data()

st.write("### 🛠️ Try It: Eksplorasi Hubungan Variabel")

col1, col2 = st.columns([1, 2])

with col1:
    st.markdown('<div class="try-it-panel">', unsafe_allow_html=True)
    x_axis = st.selectbox("Sumbu X (Numerik):", ['temp_c', 'pressure_bar', 'vibration_hz', 'cycle_time'])
    y_axis = st.selectbox("Sumbu Y (Target):", ['y_defect_rate', 'y_is_defect'])
    color_by = st.selectbox("Warna Berdasarkan:", ['plant_id', 'shift', 'material_grade'])
    st.markdown('</div>', unsafe_allow_html=True)

with col2:
    fig = px.scatter(df, x=x_axis, y=y_axis, color=color_by, 
                     title=f"Hubungan {x_axis} vs {y_axis}",
                     template="plotly_white")
    st.plotly_chart(fig, use_container_width=True)

st.divider()

st.write("### Korelasi Matriks")
# Only numeric for correlation
numeric_df = df.select_dtypes(include=['float64', 'int64'])
corr = numeric_df.corr()
fig_corr = px.imshow(corr, text_auto=True, color_continuous_scale='RdBu_r', title="Matriks Korelasi")
st.plotly_chart(fig_corr, use_container_width=True)

insight_panel("Variabel dengan korelasi mendekati 1 atau -1 terhadap target adalah kandidat fitur yang kuat untuk model Machine Learning.")
