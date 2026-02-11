import streamlit as st
import pandas as pd
import numpy as np
from sklearn.metrics import mean_absolute_error, mean_squared_error, accuracy_score, confusion_matrix, classification_report
import plotly.figure_factory as ff
from utils.ui_components import inject_custom_css, theory_card, insight_panel

st.set_page_config(page_title="Modul 07: Evaluation", layout="wide")
inject_custom_css()

st.title("📈 Modul 07: Model Evaluation (Evaluasi)")

theory_card("Seberapa Bagus Model Anda?", """
Evaluasi adalah cara kita mengukur performa model. 
Kita tidak ingin model yang cuma 'hafal' data (overfitting) atau terlalu bodoh (underfitting).
""")

if 'latest_model' not in st.session_state:
    st.warning("Belum ada model yang dilatih. Silakan ke Modul 06 terlebih dahulu.")
else:
    m = st.session_state['latest_model']
    st.info(f"Mengevaluasi model: **{m['type']}**")
    
    col1, col2 = st.columns(2)
    
    if m['type'] == "Regresi":
        with col1:
            mae = mean_absolute_error(m['y_test'], m['y_pred'])
            rmse = np.sqrt(mean_squared_error(m['y_test'], m['y_pred']))
            st.metric("Mean Absolute Error (MAE)", f"{mae:.4f}")
            st.metric("Root Mean Squared Error (RMSE)", f"{rmse:.4f}")
        with col2:
            st.write("Actual vs Predicted")
            res_df = pd.DataFrame({'Actual': m['y_test'], 'Predicted': m['y_pred']}).head(50)
            st.line_chart(res_df)
    else:
        with col1:
            acc = accuracy_score(m['y_test'], m['y_pred'])
            st.metric("Accuracy Score", f"{acc:.2%}")
            st.write("### Confusion Matrix")
            cm = confusion_matrix(m['y_test'], m['y_pred'])
            z = cm.tolist()
            x = ['Pred: Aman', 'Pred: Cacat']
            y = ['Actual: Aman', 'Actual: Cacat']
            fig = ff.create_annotated_heatmap(z, x=x, y=y, colorscale='Viridis')
            st.plotly_chart(fig, use_container_width=True)
            
        with col2:
            st.write("### Try It: Thresholding")
            thresh = st.slider("Classification Threshold:", 0.0, 1.0, 0.5)
            # Re-predict with threshold if model supports predict_proba
            if hasattr(m['model'], "predict_proba"):
                probs = m['model'].predict_proba(m['X_test'])[:, 1]
                new_preds = (probs > thresh).astype(int)
                new_acc = accuracy_score(m['y_test'], new_preds)
                st.write(f"Akurasi pada threshold {thresh}: **{new_acc:.2%}**")

    insight_panel("Bagi industri, terkadang 'Recall' (menemukan semua cacat) lebih penting daripada 'Accuracy' secara umum.")
