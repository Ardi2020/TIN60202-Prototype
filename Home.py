import streamlit as st
from utils.ui_components import inject_custom_css, theory_card
from utils.data_engine import get_data

st.set_page_config(
    page_title="TIN60202 — Ilmu & Analitika Data",
    page_icon="📊",
    layout="wide"
)

inject_custom_css()

st.title("🚀 Prototype Pembelajaran TIN60202")
st.subheader("Selamat Datang, Mahasiswa Teknik Industri!")

st.markdown("""
Aplikasi ini dirancang untuk memvisualisasikan alur **Ilmu dan Analitika Data** secara praktis. 
Gunakan navigasi di sebelah kiri untuk mengikuti tahapan proses data dari awal (Framing) hingga akhir (Ethics).
""")

# Course Map Visualization
theory_card("Peta Jalan Mata Kuliah", """
Proses analitika data bukan sekadar 'ngoding', tapi sebuah siklus yang sistematis:
1. **Framing**: Memahami masalah bisnis.
2. **Data Work**: Mengumpulkan, membersihkan, dan menata data (ETL/SQL).
3. **Analytics**: Mengeksplorasi pola (EDA) dan bercerita (Storytelling).
4. **Machine Learning**: Membangun model prediksi dan mengevaluasi hasilnya.
5. **Responsibility**: Memastikan model adil dan etis.
""")

st.info("👈 Mulai kegiatan anda dengan memilih **01_Framing** pada menu di samping.")

# Preview Data current state
df = get_data()
st.write("### Preview Dataset Praktek (Manufacturing Quality)")
st.dataframe(df.head(10), use_container_width=True)
