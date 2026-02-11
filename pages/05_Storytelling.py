import streamlit as st
import pandas as pd
import plotly.express as px
from utils.ui_components import inject_custom_css, theory_card, insight_panel
from utils.data_engine import get_data

st.set_page_config(page_title="Modul 05: Storytelling", layout="wide")
inject_custom_css()

st.title("📊 Modul 05: Visualization & Storytelling")

theory_card("Visualisasi & Dashboarding", """
Data yang banyak tidak berguna jika tidak bisa dikomunikasikan. 
Storytelling berarti memilih visual yang tepat agar audiens (manajemen) bisa mengambil keputusan dengan cepat.
""")

df = get_data()

st.write("### 🛠️ Try It: Rancang Dashboard Produksi")

plant_filter = st.multiselect("Pilih Pabrik:", options=df['plant_id'].unique(), default=df['plant_id'].unique())
filtered_df = df[df['plant_id'].isin(plant_filter)]

col1, col2 = st.columns(2)

with col1:
    # Chart 1: Trend Defect
    fig1 = px.histogram(filtered_df, x='shift', color='plant_id', barmode='group', 
                        title="Distribusi Shift per Pabrik", color_discrete_sequence=px.colors.qualitative.Prism)
    st.plotly_chart(fig1, use_container_width=True)

with col2:
    # Chart 2: Defect per Grade
    avg_refect = filtered_df.groupby('material_grade')['y_defect_rate'].mean().reset_index()
    fig2 = px.bar(avg_refect, x='material_grade', y='y_defect_rate', 
                  title="Rata-rata Defect per Grade Material", color='y_defect_rate')
    st.plotly_chart(fig2, use_container_width=True)

insight_panel("Dashboard yang baik mengikuti prinsip 'Overview first, zoom and filter, then details-on-demand'.")
