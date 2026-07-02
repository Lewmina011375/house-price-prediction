import streamlit as st
import pandas as pd
from pathlib import Path

from src.predict import predict_materials
from src.train import train_model

st.set_page_config(page_title='Construction Cost Estimator', page_icon='🏗️', layout='wide')

st.markdown(
    """
    <style>
        * { margin: 0; padding: 0; }
        .main { background: linear-gradient(135deg, #f5f7fa 0%, #f0f4f8 100%); }
        .hero { 
            background: linear-gradient(135deg, #1a365d 0%, #2d5a8c 50%, #0f4c81 100%); 
            padding: 3rem 2rem; 
            border-radius: 20px; 
            color: white; 
            margin-bottom: 2rem; 
            box-shadow: 0 10px 40px rgba(15,76,129,0.25);
            text-align: center;
        }
        .hero h1 { font-size: 2.5rem; font-weight: 800; margin-bottom: 0.5rem; }
        .hero p { font-size: 1.1rem; opacity: 0.95; }
        .input-card {
            background: white;
            border: 1px solid #e0e8f0;
            border-radius: 16px;
            padding: 2rem;
            box-shadow: 0 4px 20px rgba(15,76,129,0.08);
            margin-bottom: 2rem;
        }
        .result-card {
            background: white;
            border-left: 5px solid #0f4c81;
            border-radius: 12px;
            padding: 1.5rem;
            box-shadow: 0 4px 16px rgba(0,0,0,0.06);
            margin-bottom: 1.5rem;
        }
        .material-metric {
            background: linear-gradient(135deg, #f5f7fa 0%, #e8f0fa 100%);
            border-radius: 12px;
            padding: 1.5rem;
            text-align: center;
            border: 1px solid #d4e4f7;
        }
        .material-value {
            font-size: 2.2rem;
            font-weight: 700;
            color: #0f4c81;
            margin-top: 0.5rem;
        }
        .material-label {
            font-size: 0.95rem;
            color: #64748b;
            font-weight: 600;
            text-transform: uppercase;
            letter-spacing: 0.5px;
        }
        .cost-display {
            background: linear-gradient(135deg, #10b981 0%, #059669 100%);
            color: white;
            border-radius: 16px;
            padding: 2rem;
            text-align: center;
            box-shadow: 0 8px 24px rgba(16,185,129,0.3);
            margin-top: 2rem;
        }
        .cost-label {
            font-size: 0.95rem;
            opacity: 0.95;
            text-transform: uppercase;
            letter-spacing: 0.5px;
            margin-bottom: 0.5rem;
        }
        .cost-value {
            font-size: 2.8rem;
            font-weight: 800;
        }
        .stButton > button {
            width: 100%;
            border-radius: 12px;
            padding: 1rem;
            background: linear-gradient(135deg, #0f4c81, #1d8f8f);
            color: white;
            border: none;
            font-weight: 700;
            font-size: 1.05rem;
            transition: all 0.3s ease;
        }
        .stButton > button:hover {
            transform: translateY(-2px);
            box-shadow: 0 8px 20px rgba(15,76,129,0.3);
        }
        .input-label {
            font-weight: 700;
            color: #1a365d;
            font-size: 1rem;
            margin-bottom: 0.5rem;
        }
        .section-title {
            font-size: 1.5rem;
            font-weight: 800;
            color: #1a365d;
            margin-top: 2rem;
            margin-bottom: 1.5rem;
            padding-bottom: 1rem;
            border-bottom: 3px solid #0f4c81;
        }
    </style>
    """,
    unsafe_allow_html=True,
)

st.markdown(
    """
    <div class="hero">
        <h1>🏗️ Construction Estimator</h1>
        <p>Professional material & cost prediction powered by machine learning</p>
    </div>
    """,
    unsafe_allow_html=True,
)

if 'model_ready' not in st.session_state:
    st.session_state.model_ready = False

if not st.session_state.model_ready:
    with st.spinner('Training the model...'):
        train_model()
    st.session_state.model_ready = True

st.markdown('<div class="section-title">Project Details</div>', unsafe_allow_html=True)

st.markdown('<div class="input-card">', unsafe_allow_html=True)
col1, col2, col3 = st.columns(3)

with col1:
    st.markdown('<p class="input-label">House Area (sqft)</p>', unsafe_allow_html=True)
    area_sqft = st.number_input('House Area', min_value=800, max_value=5000, value=1800, step=50, label_visibility='collapsed')

with col2:
    st.markdown('<p class="input-label">Number of Floors</p>', unsafe_allow_html=True)
    floors = st.number_input('Floors', min_value=1, max_value=4, value=2, step=1, label_visibility='collapsed')

with col3:
    st.markdown('<p class="input-label">Bedrooms</p>', unsafe_allow_html=True)
    bedrooms = st.number_input('Bedrooms', min_value=1, max_value=6, value=3, step=1, label_visibility='collapsed')

col4, col5, col6 = st.columns(3)

with col4:
    st.markdown('<p class="input-label">Bathrooms</p>', unsafe_allow_html=True)
    bathrooms = st.number_input('Bathrooms', min_value=1, max_value=4, value=2, step=1, label_visibility='collapsed')

with col5:
    st.markdown('<p class="input-label">Wall Type</p>', unsafe_allow_html=True)
    wall_type = st.selectbox('Wall Type', ['brick', 'concrete'], label_visibility='collapsed')

with col6:
    st.markdown('<p class="input-label">Roof Type</p>', unsafe_allow_html=True)
    roof_type = st.selectbox('Roof Type', ['concrete', 'tiles'], label_visibility='collapsed')

st.markdown('</div>', unsafe_allow_html=True)

if st.button('Generate Estimate', use_container_width=True):
    inputs = {
        'area_sqft': area_sqft,
        'floors': floors,
        'bedrooms': bedrooms,
        'bathrooms': bathrooms,
        'wall_type': wall_type,
        'roof_type': roof_type,
    }
    prediction = predict_materials(inputs)
    cement, bricks, steel, sand, gravel, cost = prediction
    
    st.markdown('<div class="section-title">Estimated Materials Required</div>', unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns(3)
    with col1:
        st.markdown(f'''
            <div class="material-metric">
                <div class="material-label">📦 Cement</div>
                <div class="material-value">{cement:.0f}</div>
                <div style="color: #94a3b8; font-size: 0.9rem; margin-top: 0.3rem;">bags</div>
            </div>
        ''', unsafe_allow_html=True)
    
    with col2:
        st.markdown(f'''
            <div class="material-metric">
                <div class="material-label">🧱 Bricks / Stones</div>
                <div class="material-value">{bricks:.0f}</div>
                <div style="color: #94a3b8; font-size: 0.9rem; margin-top: 0.3rem;">units</div>
            </div>
        ''', unsafe_allow_html=True)
    
    with col3:
        st.markdown(f'''
            <div class="material-metric">
                <div class="material-label">🔩 Steel Bars</div>
                <div class="material-value">{steel:.0f}</div>
                <div style="color: #94a3b8; font-size: 0.9rem; margin-top: 0.3rem;">kg</div>
            </div>
        ''', unsafe_allow_html=True)
    
    col4, col5 = st.columns(2)
    with col4:
        st.markdown(f'''
            <div class="material-metric">
                <div class="material-label">🏜️ Sand</div>
                <div class="material-value">{sand:.2f}</div>
                <div style="color: #94a3b8; font-size: 0.9rem; margin-top: 0.3rem;">cubic meters</div>
            </div>
        ''', unsafe_allow_html=True)
    
    with col5:
        st.markdown(f'''
            <div class="material-metric">
                <div class="material-label">⚫ Gravel</div>
                <div class="material-value">{gravel:.2f}</div>
                <div style="color: #94a3b8; font-size: 0.9rem; margin-top: 0.3rem;">cubic meters</div>
            </div>
        ''', unsafe_allow_html=True)
    
    st.markdown(f'''
        <div class="cost-display">
            <div class="cost-label">💰 Estimated Total Construction Cost</div>
            <div class="cost-value">LKR {cost:,.2f}</div>
        </div>
    ''', unsafe_allow_html=True)
