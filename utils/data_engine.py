import pandas as pd
import numpy as np
from datetime import datetime, timedelta

def generate_synthetic_data(n_rows=1000, seed=42):
    """
    Generates a synthetic manufacturing quality dataset for educational purposes.
    """
    np.random.seed(seed)
    
    # 1. Base Categorical Data
    plants = ['Plant A', 'Plant B', 'Plant C']
    shifts = ['Pagi', 'Siang', 'Malam']
    lines = ['Line-1', 'Line-2', 'Line-3', 'Line-4']
    
    data = {
        'timestamp': [datetime.now() - timedelta(minutes=15*i) for i in range(n_rows)],
        'plant_id': np.random.choice(plants, n_rows),
        'line_id': np.random.choice(lines, n_rows),
        'shift': np.random.choice(shifts, n_rows),
        'operator_id': [f'OP-{np.random.randint(100, 999)}' for _ in range(n_rows)],
        'material_grade': np.random.randint(1, 6, n_rows),
    }
    
    df = pd.DataFrame(data)
    
    # 2. Sensor Data (Numerical)
    # Adding some logic/correlation
    df['temp_c'] = np.random.normal(70, 10, n_rows)
    df['pressure_bar'] = np.random.normal(5, 1, n_rows)
    df['vibration_hz'] = np.random.normal(50, 5, n_rows)
    df['cycle_time'] = np.random.normal(120, 20, n_rows)
    
    # 3. Target Generation with Logic
    # Defect rate increases if temp > 85 or pressure > 6.5
    noise = np.random.normal(0, 0.02, n_rows)
    df['y_defect_rate'] = (
        (df['temp_c'] > 85).astype(int) * 0.1 + 
        (df['pressure_bar'] > 6.5).astype(int) * 0.05 + 
        (df['material_grade'] == 1).astype(int) * 0.03 + 
        0.02 + noise
    )
    df['y_defect_rate'] = df['y_defect_rate'].clip(0, 1)
    
    # Binary Target for Classification: is_defect if defect_rate > 0.1
    df['y_is_defect'] = (df['y_defect_rate'] > 0.1).astype(int)
    
    # Introduce some outliers
    outlier_indices = np.random.choice(df.index, size=int(n_rows * 0.02), replace=False)
    df.loc[outlier_indices, 'temp_c'] = df.loc[outlier_indices, 'temp_c'] * 2
    
    # Introduce some missing values
    missing_indices = np.random.choice(df.index, size=int(n_rows * 0.03), replace=False)
    df.loc[missing_indices, 'pressure_bar'] = np.nan
    
    return df

def get_data():
    """
    Singleton-like pattern for data loading in Streamlit.
    """
    import streamlit as st
    if 'main_df' not in st.session_state:
        st.session_state['main_df'] = generate_synthetic_data()
    return st.session_state['main_df']
