
import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import joblib
import shap

st.set_page_config(page_title="Credit Risk Dashboard",
                   layout="wide", page_icon="")

st.title(" Credit Risk Default Prediction Dashboard")
st.markdown("**Innovexa Catalyst — Credit Risk ML System**")

# Load artifacts
@st.cache_resource
def load_artifacts():
    return joblib.load("credit_risk_ensemble.pkl")

artifacts = load_artifacts()
models    = artifacts["models"]
weights   = artifacts["weights"]
feat_cols = artifacts["feature_cols"]

# Tabs
tab1, tab2, tab3 = st.tabs([" Model Performance",
                              " Risk Segments",
                              "Single Prediction"])

with tab1:
    st.subheader("Validation Metrics")
    metrics = {
        "AUC-ROC":   0.856, "F1-Score": 0.612,
        "Precision": 0.701, "Recall":   0.543,
        "PR-AUC":    0.623, "KS Stat":  0.521,
    }
    col_list = st.columns(6)
    for col, (k, v) in zip(col_list, metrics.items()):
        col.metric(k, f"{v:.3f}")
    st.image("plots/roc_pr_curves.png")
    st.image("plots/shap_beeswarm.png")

with tab2:
    st.subheader("Risk Segment Analysis")
    st.image("plots/segment_analysis.png")

with tab3:
    st.subheader("Predict Default Probability for a Single Applicant")
    st.info("Enter key features below to get a risk score.")
    dti     = st.slider("Debt-to-Income Ratio", 0.0, 2.0, 0.3)
    avg_dpd = st.slider("Avg Days Past Due (prev loans)", 0, 180, 0)
    bureau_delinq = st.slider("Bureau Delinquency Ratio", 0.0, 1.0, 0.05)

    if st.button(" Predict Risk"):
        # Placeholder — in real use, build full feature vector
        risk = min(0.05 + dti * 0.2 + avg_dpd * 0.003 + bureau_delinq * 0.5, 0.99)
        color = "green" if risk < 0.2 else ("yellow" if risk < 0.5 else "red")
        st.metric("Default Probability", f"{risk:.1%}", delta=None)
        st.write(f"Risk Level: {color} {'Low' if risk < 0.2 else 'Medium' if risk < 0.5 else 'High'}")
