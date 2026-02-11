import streamlit as st
from utils.ui_components import inject_custom_css, theory_card, insight_panel
from utils.data_engine import get_data
import pandas as pd

st.set_page_config(page_title="Modul 02: Cleaning", layout="wide")
inject_custom_css()

st.title("🧹 Modul 02: Data Cleaning/ETL")

theory_card("Data Cleaning", """
Data di lapangan jarang sekali bersih. Kita harus menangani:
1. **Missing Values**: Data yang hilang/kosong.
2. **Outliers**: Data yang nilainya sangat menyimpang (bisa jadi error sensor).
3. **Consistency**: Format data yang seragam.
""")

df = get_data()

st.write("### 📊 Profil Kualitas Data")
col1, col2, col3 = st.columns(3)
col1.metric("Total Baris", len(df))
col2.metric("Missing Values (Pressure)", df['pressure_bar'].isna().sum())
col3.metric("Potensi Outliers (Temp)", (df['temp_c'] > 120).sum())

st.divider()

st.write("### 🛠️ Try It: Bersihkan Data Anda")
col_clean1, col_clean2 = st.columns(2)

with col_clean1:
    st.markdown('<div class="try-it-panel">', unsafe_allow_html=True)
    strategy = st.selectbox("Strategi Missing Value (Pressure):", ["Biarkan Saja", "Hapus Baris", "Isi dengan Rata-rata"])
    outlier_threshold = st.slider("Threshold Outlier Suhu (Max Temp):", 80, 200, 120)
    st.markdown('</div>', unsafe_allow_html=True)

# Processing Logic
df_cleaned = df.copy()

if strategy == "Hapus Baris":
    df_cleaned = df_cleaned.dropna(subset=['pressure_bar'])
elif strategy == "Isi dengan Rata-rata":
    df_cleaned['pressure_bar'] = df_cleaned['pressure_bar'].fillna(df_cleaned['pressure_bar'].mean())

df_cleaned = df_cleaned[df_cleaned['temp_c'] <= outlier_threshold]

with col_clean2:
    st.success(f"Selesai! Data pasca cleaning: **{len(df_cleaned)} baris**.")
    st.write("Distribusi Suhu Pasca Cleaning:")
    st.hist_chart = st.bar_chart(df_cleaned['temp_c'].head(100))
    
    if strategy == "Biarkan Saja" and df['pressure_bar'].isna().sum() > 0:
        st.warning("Hati-hati: Model ML biasanya tidak bisa menerima input NaN (Kosong).")

insight_panel("Cleaning bukan berarti menghapus data sesuka hati, tapi memastikan integritas data untuk pemodelan.")
