Random Forest Strength Predictor

This Streamlit application predicts compressive strength of
alkali-activated concrete under
- Ambient curing
- Heat curing

Inputs include binder content, activator ratios, aggregate contents,
and extra water.

Two trained Random Forest models are used
- rf_ambient_model.pkl
- rf_heat_model.pkl

Run locally
python -m streamlit run rf_predict_app.py
