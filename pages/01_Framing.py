import streamlit as st
from utils.ui_components import inject_custom_css, theory_card, insight_panel
from utils.data_engine import get_data

st.set_page_config(page_title="Modul 01: Framing", layout="wide")
inject_custom_css()

st.title("🎯 Modul 01: Data & Problem Framing")

theory_card("Apa itu Framing?", """
Framing adalah tahapan mendefinisikan masalah bisnis/industri ke dalam bentuk masalah data. 
Misalnya, 'Bagaimana cara mengurangi produk cacat?' menjadi 'Prediksi probabilitas kecacatan berdasarkan sensor mesin'.
""")

st.write("### 🛠️ Try It: Definisikan Target Anda")

col1, col2 = st.columns([1, 2])

with col1:
    st.markdown('<div class="try-it-panel">', unsafe_allow_html=True)
    target_type = st.radio(
        "Pilih Jenis Prediksi:",
        ["Regresi (Defect Rate)", "Klasifikasi (Is Defect?)"]
    )
    st.markdown('</div>', unsafe_allow_html=True)

df = get_data()

with col2:
    if target_type == "Regresi (Defect Rate)":
        st.success("Anda memilih target numerik kontinyu (0.0 - 1.0).")
        st.write("Target Column: `y_defect_rate`")
        st.line_chart(df['y_defect_rate'].head(100))
        insight_panel("Regresi digunakan saat kita ingin memprediksi **'berapa banyak'** atau **'seberapa besar'**.")
    else:
        st.success("Anda memilih target kategori biner (Cacat vs Tidak).")
        st.write("Target Column: `y_is_defect`")
        comp = df['y_is_defect'].value_counts()
        st.bar_chart(comp)
        insight_panel("Klasifikasi digunakan saat kita ingin memprediksi **'kategori'** atau **'label'**.")

st.divider()
st.write("### Dataset Preview")
st.dataframe(df.head(5))
