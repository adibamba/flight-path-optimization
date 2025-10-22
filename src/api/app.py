# src/api/app.py
import streamlit as st
import pandas as pd
from src.model.optimization_model import optimize_flight_path

st.set_page_config(page_title="Flight Path Optimization")
st.title("✈️ Flight Path Optimization (Demo by A.AJallow)")

st.markdown("Upload a CSV with a `fuel_estimate` column or use the sample dataset.")

uploaded = st.file_uploader("Upload CSV", type=["csv"])
if uploaded:
    df = pd.read_csv(uploaded)
else:
    df = pd.read_csv("data/flight_routes.csv")

st.dataframe(df)

if st.button("Run Optimization"):
    result = optimize_flight_path(df)
    st.success("Best route found")
    st.json(result)
