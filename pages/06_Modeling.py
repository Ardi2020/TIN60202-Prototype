import streamlit as st
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier, RandomForestRegressor
from sklearn.linear_model import LinearRegression, LogisticRegression
from utils.ui_components import inject_custom_css, theory_card, insight_panel
from utils.data_engine import get_data

st.set_page_config(page_title="Modul 06: Modeling", layout="wide")
inject_custom_css()

st.title("🤖 Modul 06: Machine Learning Modeling")

theory_card("Membangun Model", """
Model Machine Learning belajar dari data masa lalu untuk mengenali pola.
- **Regresi**: Prediksi angka (e.g., Defect Rate).
- **Klasifikasi**: Prediksi label (e.g., Cacat vs Tidak).
""")

df = get_data().dropna() # Simple handling for model

st.write("### 🛠️ Try It: Latih Model Anda")

col_input, col_output = st.columns([1, 2])

with col_input:
    st.markdown('<div class="try-it-panel">', unsafe_allow_html=True)
    task = st.selectbox("Jenis Tugas ML:", ["Regresi", "Klasifikasi"])
    
    if task == "Regresi":
        model_type = st.selectbox("Pilih Algoritma:", ["Linear Regression", "Random Forest Regressor"])
        target_col = 'y_defect_rate'
    else:
        model_type = st.selectbox("Pilih Algoritma:", ["Logistic Regression", "Random Forest Classifier"])
        target_col = 'y_is_defect'
        
    features = st.multiselect("Pilih Fitur (Input):", 
                              ['temp_c', 'pressure_bar', 'vibration_hz', 'cycle_time', 'material_grade'],
                              default=['temp_c', 'pressure_bar'])
    
    train_size = st.slider("Data Training (%)", 50, 90, 80) / 100
    train_btn = st.button("Latih Model Sekarang")
    st.markdown('</div>', unsafe_allow_html=True)

if train_btn:
    if len(features) == 0:
        st.error("Silakan pilih minimal 1 fitur.")
    else:
        with col_output:
            with st.spinner("Melatih model..."):
                X = df[features]
                y = df[target_col]
                
                X_train, X_test, y_train, y_test = train_test_split(X, y, train_size=train_size, random_state=42)
                
                # Model selection
                if model_type == "Linear Regression": model = LinearRegression()
                elif model_type == "Random Forest Regressor": model = RandomForestRegressor(n_estimators=10)
                elif model_type == "Logistic Regression": model = LogisticRegression()
                elif model_type == "Random Forest Classifier": model = RandomForestClassifier(n_estimators=10)
                
                model.fit(X_train, y_train)
                
                st.success(f"Model {model_type} berhasil dilatih!")
                st.session_state['latest_model'] = {
                    'model': model,
                    'type': task,
                    'features': features,
                    'X_test': X_test,
                    'y_test': y_test,
                    'y_pred': model.predict(X_test)
                }
                
                st.write("### Model Coefficients / Importances")
                if "Forest" in model_type:
                    importance = pd.DataFrame({'Fitur': features, 'Importance': model.feature_importances_})
                    st.bar_chart(importance.set_index('Fitur'))
                else:
                    st.write("Model statistik sederhana telah dihasilkan.")

insight_panel("Data Training digunakan model untuk belajar, sedangkan Data Testing digunakan untuk menguji seberapa pintar model tersebut pada data baru.")
