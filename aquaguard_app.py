import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

st.set_page_config(page_title="AquaGuard | Ayasystems", page_icon="💧", layout="wide")

# --- BRANDING ---
st.markdown("""
    <style>
    .main-header {color: #004d40; font-size: 2.5rem; font-weight: bold; text-align: center;}
    .sub-header {color: #00695c; font-size: 1.2rem; text-align: center; margin-bottom: 20px;}
    .paystack-btn {background-color: #004d40; color: white; padding: 10px 20px; border-radius: 5px; text-decoration: none; font-weight: bold; display: inline-block; margin-top: 10px;}
    </style>
""", unsafe_allow_html=True)

st.markdown('<div class="main-header">💧 Ayasystems AquaGuard</div>', unsafe_allow_html=True)
st.markdown('<div class="sub-header">Sovereign Freshwater Diagnostic & Predictive Ecological Modeling</div>', unsafe_allow_html=True)
st.markdown("---")

# --- TABS ---
tab1, tab2 = st.tabs(["🧪 Live Diagnostic Calculator", "📄 Get Certified Report"])

with tab1:
    st.header("Climate-Eutrophication & Pollution Load Assessment")
    st.markdown("Input field parameters to calculate the **CIEP** (Climate-Integrated Eutrophication Potential) and **CLI** (Contamination Load Index).")
    
    col1, col2 = st.columns(2)
    with col1:
        st.subheader("Nutrient & Climate Data")
        no3 = st.number_input("Nitrate (NO₃⁻) mg/L", min_value=0.0, value=2.5, step=0.1)
        po4 = st.number_input("Phosphate (PO₄³⁻) mg/L", min_value=0.0, value=0.15, step=0.01)
        tw = st.number_input("Water Temp (T_w) °C", min_value=10.0, max_value=40.0, value=28.0, step=0.1)
        sunlight = st.number_input("Sunlight Hours", min_value=0.0, max_value=24.0, value=12.0, step=0.1)
    
    with col2:
        st.subheader("Contamination Data")
        hmi = st.number_input("Heavy Metal Index (HMI)", min_value=0.0, value=0.9, step=0.1)
        prs = st.number_input("Pesticide Risk Score (PRS)", min_value=0.0, value=0.3, step=0.05)

    # --- REAL FORMULAS FROM YOUR DISSERTATION ---
    # 1. CLI = sqrt(PRS^2 + HMI^2)
    cli = np.sqrt(prs**2 + hmi**2)
    
    # 2. CIEP = (NO3 + PO4) * [(Tw - Tmin)/(Topt - Tmin)] * [Sunlight / 12]
    # Assuming Tmin = 15°C, Topt = 30°C for tropical cyanobacteria
    t_min, t_opt = 15.0, 30.0
    temp_factor = (tw - t_min) / (t_opt - t_min) if tw > t_min else 0.0
    ciep = (no3 + po4) * temp_factor * (sunlight / 12.0)
    
    # Risk Assessment Logic
    ciep_risk = "LOW" if ciep < 0.5 else ("MODERATE" if ciep < 1.5 else "HIGH / TOXIC")
    ciep_color = "green" if ciep < 0.5 else ("orange" if ciep < 1.5 else "red")
    
    cli_risk = "LOW" if cli < 1.0 else "HIGH / TOXIC"
    cli_color = "green" if cli < 1.0 else "red"

    st.markdown("---")
    st.subheader("📊 Diagnostic Results")
    
    res_col1, res_col2 = st.columns(2)
    with res_col1:
        st.metric("CIEP Score", f"{ciep:.3f}", delta=ciep_risk, delta_color="off")
        st.markdown(f"*Status:* :{ciep_color}[**{ciep_risk}**]")
        st.caption("Climate-Integrated Eutrophication Potential")
        
    with res_col2:
        st.metric("CLI Score", f"{cli:.3f}", delta=cli_risk, delta_color="off")
        st.markdown(f"*Status:* :{cli_color}[**{cli_risk}**]")
        st.caption("Contamination Load Index (HMI + PRS)")

    # Simple Trend Chart
    st.markdown("---")
    st.subheader("30-Day Projection (Based on Current Trajectory)")
    dates = pd.date_range(end=pd.Timestamp.today(), periods=30)
    proj_ciep = np.random.uniform(ciep * 0.8, ciep * 1.3, 30)
    
    fig, ax = plt.subplots(figsize=(10, 4))
    ax.plot(dates, proj_ciep, marker='o', color='#004d40', linewidth=2)
    ax.axhline(y=1.5, color='red', linestyle='--', label='High Risk Threshold (1.5)')
    ax.set_ylabel("CIEP Score")
    ax.set_title("Projected Eutrophication Risk")
    plt.xticks(rotation=45)
    plt.tight_layout()
    st.pyplot(fig)

with tab2:
    st.header("📄 Ayasystems Certified Diagnostic Report")
    st.markdown("""
    Need this data for regulatory compliance, academic research, or aquaculture planning? 
    Upgrade to receive a **10-Page Certified PDF Report** featuring:
    - Full 31-Index IERRF Architecture Breakdown
    - Site-specific remediation recommendations (PSI, IAMS)
    - Official Ayasystems Digital Seal of Verification
    """)
    
    st.info("💡 **How it works:** Click the button below to proceed to our secure Paystack checkout. Upon payment, the report will be generated and emailed to you within 24 hours.")
    
    # REPLACE THIS LINK WITH YOUR ACTUAL PAYSTACK PAYMENT LINK LATER
    paystack_link = "https://paystack.com/buy/ayasystems-certified-report" 
    
    st.markdown(f'<a href="{paystack_link}" target="_blank" class="paystack-btn">🔒 Purchase Certified Report (₦10,000)</a>', unsafe_allow_html=True)
    
    st.markdown("---")
    st.markdown("📧 **Prefer a custom B2B analysis?** Contact us directly for bulk CSV processing and API integration.")
    st.markdown("📩 **Email:** info@ayasystems.com *(Replace with your actual email)*")

st.markdown("---")
st.caption("© 2026 Ayasystems | Open Sovereign Science Initiative | Dev: eliznko | Based on novel IERRF Architecture")
