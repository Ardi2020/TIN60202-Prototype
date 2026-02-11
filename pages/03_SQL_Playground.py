import streamlit as st
import pandas as pd
import duckdb
from utils.ui_components import inject_custom_css, theory_card, insight_panel
from utils.data_engine import get_data

st.set_page_config(page_title="Modul 03: SQL Playground", layout="wide")
inject_custom_css()

st.title("🗄️ Modul 03: SQL Query Playground")

theory_card("SQL dalam Ilmu Data", """
SQL (Structured Query Language) adalah bahasa standar untuk berinteraksi dengan database.
Dalam data science, SQL digunakan untuk 'Data Wrangling' awal: Filter, Grouping, dan Aggregation.
""")

df = get_data()

st.write("### 🛠️ Try It: Tulis Query SQL Anda")
st.markdown("Backend menggunakan **DuckDB** yang memungkinkan query langsung ke DataFrame pandas (`df`).")

default_query = """SELECT 
    plant_id, 
    shift, 
    AVG(temp_c) as avg_temp, 
    COUNT(*) as total_produksi
FROM df 
GROUP BY plant_id, shift
ORDER BY avg_temp DESC"""

query = st.text_area("SQL Editor:", default_query, height=150)

if st.button("Jalankan Query"):
    try:
        result = duckdb.query(query).to_df()
        st.success("Query berhasil!")
        st.dataframe(result, use_container_width=True)
        
        insight_panel("Perhatikan bagaimana kita bisa merangkum ribuan baris data menjadi tabel agregat sederhana hanya dengan beberapa baris SQL.")
        
    except Exception as e:
        st.error(f"Terjadi kesalahan pada query Anda: {e}")

st.divider()
st.caption("Tip: Gunakan `SELECT * FROM df LIMIT 5` untuk melihat semua kolom.")
