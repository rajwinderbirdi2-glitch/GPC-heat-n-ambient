import streamlit as st
import pandas as pd
import joblib

# ==============================
# Load models
# ==============================
rf_ambient = joblib.load("rf_ambient_model.pkl")
rf_heat = joblib.load("rf_heat_model.pkl")

# ==============================
# Streamlit App
# ==============================
st.title("GPC Strength Predictor")
st.write(
    "Prediction of Ambient and Heat Cured Strength of GPC mixture."
)

# ==============================
# Input parameters
# ==============================
st.sidebar.header("Input Parameters")

binder_content = st.sidebar.number_input("Binder Content (kg/m3)", value=400.0)
aas_bc = st.sidebar.number_input("AAS : BC ratio", value=0.5)
na2sio3_naoh = st.sidebar.number_input("Na2SiO3 : NaOH ratio", value=2.0)
aas_content = st.sidebar.number_input("AAS Content (kg/m3)", value=200.0)
coarse_agg = st.sidebar.number_input("Coarse Aggregate Content (kg/m3)", value=800.0)
fine_agg = st.sidebar.number_input("Fine Aggregate Content (kg/m3)", value=600.0)
extra_water = st.sidebar.number_input("Extra Water (kg/m3)", value=50.0)

# ==============================
# Prepare input dataframe
# ==============================
input_df = pd.DataFrame(
    [[
        binder_content,
        aas_bc,
        na2sio3_naoh,
        aas_content,
        coarse_agg,
        fine_agg,
        extra_water
    ]],
    columns=[
        "Binder Content (kg/m3)",
        "AAS : BC",
        "Na2SiO3 : NaOH",
        "AAS Content (kg/m3)",
        "Coarse Agg Content (kg/m3)",
        "Fine Agg Content (kg/m3)",
        "Extra water (kg/m3)"
    ]
)

# ==============================
# Model selection
# ==============================
model_choice = st.radio(
    "Select Curing Type",
    ("Ambient Cured Strength", "Heat Cured Strength")
)

# ==============================
# Prediction
# ==============================
if st.button("Predict Strength"):
    if model_choice == "Ambient Cured Strength":
        prediction = rf_ambient.predict(input_df)[0]
    else:
        prediction = rf_heat.predict(input_df)[0]

    st.success(f"Predicted {model_choice}: {prediction:.2f} MPa")
st.markdown("---")
st.markdown(
    "<p style='text-align:center; font-size:16px;'>"
    "This GUI has been prepared by <b>Prabhjot Singh</b> and <b>Harpal Singh</b>."
    "</p>",
    unsafe_allow_html=True
)

