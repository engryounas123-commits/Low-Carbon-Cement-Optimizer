import streamlit as st
import numpy as np

st.set_page_config(page_title="Low Carbon Cement Optimizer", page_icon="🏗️", layout="wide")

st.title("🏗️ Low Carbon Cement Optimization (RSM Models)")
st.markdown("### Predict Cement Cost, CO₂ Emission, and 28-Day Strength")

# Inputs
calc_temp = st.number_input("Calcination Temperature (°C)", value=1400.0)
marl_ratio = st.number_input("Marl Ratio (%)", value=20.0)
blaine = st.number_input("Blaine Fineness (cm²/g)", value=3500.0)

if st.button("🔍 Predict"):
    # ---- Cost Model ----
    sqrt_cost = (
        3.41902
        + 5.32139e-05 * calc_temp
        + 1.83530e-03 * marl_ratio
        + 1.00686e-04 * blaine
        + 1.01425e-05 * calc_temp * marl_ratio
        - 5.12080e-09 * calc_temp * blaine
        - 1.64420e-07 * marl_ratio * blaine
        - 4.41702e-09 * calc_temp**2
        - 6.93918e-06 * marl_ratio**2
        - 7.86125e-10 * blaine**2
    )
    cost = sqrt_cost**2

    # ---- CO2 Model ----
    sqrt_co2 = (
        0.65803
        + 1.59871e-05 * calc_temp
        + 6.39485e-05 * marl_ratio
        - 6.14217e-20 * blaine
    )
    co2 = sqrt_co2**2

    # ---- Strength Model ----
    sqrt_strength = (
        -12.01562
        + 0.037692 * calc_temp
        + 0.29934 * marl_ratio
        - 2.07694e-04 * blaine
        - 7.48852e-05 * calc_temp * marl_ratio
        + 4.76818e-07 * calc_temp * blaine
        + 7.47419e-06 * marl_ratio * blaine
        - 2.31506e-05 * calc_temp**2
        - 6.02852e-03 * marl_ratio**2
        - 1.92311e-08 * blaine**2
    )
    strength = sqrt_strength**2

    # Results
    st.success(f"💰 Cement Cost: **{cost:.2f}**")
    st.success(f"🌍 CO₂ Emission: **{co2:.2f}**")
    st.success(f"🏋️ 28-Day Strength: **{strength:.2f} MPa**")


