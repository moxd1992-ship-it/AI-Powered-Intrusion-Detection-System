import streamlit as st
import pandas as pd
import os

# ==========================
# Page Configuration
# ==========================

st.set_page_config(
    page_title="AI-Powered Intrusion Detection System",
    page_icon="🛡️",
    layout="wide"
)

# ==========================
# Title
# ==========================

st.title("🛡️ AI-Powered Intrusion Detection System")

st.markdown("""
Machine Learning-based Intrusion Detection System
using the CICIDS2017 Web Attacks Dataset.
""")

# ==========================
# Dataset Information
# ==========================

st.header("Dataset Information")

st.write("Dataset: CICIDS2017 Web Attacks")

st.info("""
Dataset contains:
- BENIGN Traffic
- Brute Force Attacks
- XSS Attacks
- SQL Injection Attacks
""")

# ==========================
# Model Performance
# ==========================

st.header("Model Performance")

results = pd.DataFrame({
    "Model": [
        "Random Forest",
        "Decision Tree",
        "XGBoost"
    ],
    "Accuracy": [
        99.57,
        99.51,
        99.63
    ],
    "Precision": [
        99.56,
        99.56,
        99.62
    ],
    "Recall": [
        99.57,
        99.51,
        99.63
    ],
    "F1 Score": [
        99.56,
        99.53,
        99.62
    ]
})

st.dataframe(results)

st.subheader("Accuracy Comparison")

st.bar_chart(
    results.set_index("Model")["Accuracy"]
)

st.success(
    "Best Model: XGBoost (99.63%)"
)

# ==========================
# Feature Importance
# ==========================

st.header("Feature Importance")

feature_image = os.path.join(
    os.getcwd(),
    "AI-Powered-Intrusion-Detection-System",
    "results",
    "feature_importance.png"
)

if os.path.exists(feature_image):
    st.image(
        feature_image,
        caption="Top Features Used by Random Forest"
    )
else:
    st.error(
        f"Feature Importance image not found:\n{feature_image}"
    )

# ==========================
# Model Comparison
# ==========================

st.header("Model Comparison")
comparison_image = os.path.join(
    os.getcwd(),
    "AI-Powered-Intrusion-Detection-System",
    "results",
    "model_comparison.png"
)

if os.path.exists(comparison_image):
    st.image(
        comparison_image,
        caption="Comparison Between Machine Learning Models"
    )
else:
    st.error(
        f"Model Comparison image not found:\n{comparison_image}"
    )

# ==========================
# Research Summary
# ==========================

st.header("Research Summary")

st.markdown("""
### Key Findings

- XGBoost achieved the highest accuracy.
- Random Forest achieved competitive performance.
- Inter-arrival time features were the most important.
- Machine Learning can effectively detect web attacks.

### Dataset Statistics

- Total Records: 170,366
- Features: 78
- Classes: 4
""")

# ==========================
# Footer
# ==========================

st.markdown("---")

st.write(
    "Developed by Moawiah El-Dalahmeh"
)