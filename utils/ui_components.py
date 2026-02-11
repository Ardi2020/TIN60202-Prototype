import streamlit as st

def inject_custom_css():
    st.markdown("""
        <style>
        .main {
            background-color: #F5F7F9;
        }
        .stMetric {
            background-color: #ffffff;
            padding: 15px;
            border-radius: 10px;
            box-shadow: 0 2px 4px rgba(0,0,0,0.05);
        }
        .theory-card {
            background-color: #ffffff;
            padding: 20px;
            border-radius: 12px;
            border-left: 5px solid #1A237E;
            margin-bottom: 25px;
            box-shadow: 0 4px 6px rgba(0,0,0,0.05);
        }
        .insight-panel {
            background-color: #E0F2F1;
            padding: 15px;
            border-radius: 8px;
            border-left: 5px solid #00695C;
            margin-top: 20px;
        }
        .try-it-panel {
            background-color: #FFF8E1;
            padding: 20px;
            border-radius: 12px;
            border: 1px dashed #FF8F00;
            margin-top: 20px;
        }
        h1, h2, h3 {
            color: #1A237E;
            font-family: 'Inter', sans-serif;
        }
        </style>
    """, unsafe_allow_html=True)

def theory_card(title, content):
    st.markdown(f"""
    <div class="theory-card">
        <h3>📘 {title}</h3>
        <p>{content}</p>
    </div>
    """, unsafe_allow_html=True)

def insight_panel(content):
    st.markdown(f"""
    <div class="insight-panel">
        <strong>💡 Insight:</strong><br>{content}
    </div>
    """, unsafe_allow_html=True)
