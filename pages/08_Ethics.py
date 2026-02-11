import streamlit as st
import pandas as pd
from sklearn.metrics import recall_score, precision_score
from utils.ui_components import inject_custom_css, theory_card, insight_panel
from utils.data_engine import get_data

st.set_page_config(page_title="Modul 08: Ethics", layout="wide")
inject_custom_css()

st.title("⚖️ Modul 08: Data Ethics & Fairness")

theory_card("Etika dalam AI", """
Algoritma tidak bebas nilai. Model bisa memiliki bias terhadap kelompok tertentu jika data historisnya bias.
Kita harus memastikan 'Fairness' (Keadilan) dan transparansi (Model Card).
""")

df = get_data()

st.write("### 🛠️ Try It: Cek Keadilan Model (Bias Check)")

if 'latest_model' not in st.session_state:
    st.warning("Silakan latih model klasifikasi di Modul 06 untuk melihat analisis fairness.")
else:
    m = st.session_state['latest_model']
    
    st.write("#### Analisis Performa Berdasarkan Group")
    sensitive_group = st.selectbox("Pilih Kelompok untuk Cek Bias:", ["shift", "plant_id"])
    
    # Merge test data with original groups
    test_idx = m['y_test'].index
    eval_df = df.loc[test_idx].copy()
    eval_df['y_true'] = m['y_test']
    eval_df['y_pred'] = m['y_pred']
    
    # Calculate metrics per group
    records = []
    for grp_name, group in eval_df.groupby(sensitive_group):
        if m['type'] == "Klasifikasi":
            prec = precision_score(group['y_true'], group['y_pred'], zero_division=0)
            rec = recall_score(group['y_true'], group['y_pred'], zero_division=0)
            records.append({'Group': grp_name, 'Precision': prec, 'Recall': rec})
    
    if records:
        metrics_df = pd.DataFrame(records).set_index('Group')
        st.bar_chart(metrics_df)
        
        insight_panel("Jika terdapat selisih Recall/Precision yang besar antar kelompok, model Anda mungkin tidak adil (biased).")

st.divider()

st.write("### 📜 Model Card Generator")
if st.button("Generate Model Card"):
    st.markdown(f"""
    ---
    ### 🛡️ MODEL CARD
    **Model Name:** {st.session_state.get('latest_model', {}).get('type', 'N/A')} Prototype  
    **Purpose:** Educational demonstrator for TIN60202.  
    **Intended User:** Mahasiswa Teknik Industri S1.  
    **Dataset:** Synthetic Manufacturing Quality (1000 samples).  
    **Limitations:** Data sintetis, tidak cocok untuk penggunaan industri nyata.  
    **Ethics Note:** Evaluasi fairness dilakukan pada level {sensitive_group if 'latest_model' in st.session_state else 'N/A'}.
    ---
    """)
