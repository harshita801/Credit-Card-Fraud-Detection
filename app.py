import streamlit as st
import pandas as pd
import joblib

# -----------------------------
# PAGE CONFIG
# -----------------------------
st.set_page_config(
    page_title="Credit Card Fraud Detection",
    page_icon="💳",
    layout="wide"
)

# -----------------------------
# LOAD MODEL
# -----------------------------
model = joblib.load("fraud_detection_model.pkl")

# -----------------------------
# EXPECTED COLUMNS
# -----------------------------
expected_columns = [
    'Time', 'V1', 'V2', 'V3', 'V4', 'V5',
    'V6', 'V7', 'V8', 'V9', 'V10',
    'V11', 'V12', 'V13', 'V14', 'V15',
    'V16', 'V17', 'V18', 'V19', 'V20',
    'V21', 'V22', 'V23', 'V24', 'V25',
    'V26', 'V27', 'V28', 'Amount'
]

# -----------------------------
# SIDEBAR
# -----------------------------
st.sidebar.title("Model Information")

st.sidebar.info("""
Random Forest Classifier

F1 Score: 0.8285
ROC AUC: 0.9653

Detects fraudulent credit card transactions using machine learning.
""")

# -----------------------------
# MAIN PAGE
# -----------------------------
st.title("💳 Credit Card Fraud Detection System")

st.write(
    """
    Upload a CSV file containing transaction data.
    The model will predict whether each transaction is Fraud or Legitimate.
    """
)

uploaded_file = st.file_uploader(
    "Upload Transaction CSV File",
    type=["csv"]
)

# -----------------------------
# PROCESS FILE
# -----------------------------
if uploaded_file is not None:

    try:

        df = pd.read_csv(uploaded_file)

        # Remove hidden index columns
        df = df.loc[:, ~df.columns.str.contains('^Unnamed')]

        st.subheader("Uploaded Data")
        st.dataframe(df.head())

        # Check missing columns
        missing_cols = [
            col for col in expected_columns
            if col not in df.columns
        ]

        if missing_cols:

            st.error(
                f"Missing Columns: {missing_cols}"
            )

        else:

            # Keep only required columns
            df = df[expected_columns]

            # Force numeric values
            df = df.apply(pd.to_numeric)

            # Predictions
            predictions = model.predict(df)

            probabilities = model.predict_proba(df)[:, 1]

            # Results dataframe
            result_df = pd.DataFrame({
                "Time": df["Time"],
                "Amount": df["Amount"],
                "Fraud_Probability (%)": (probabilities * 100).round(2),
                "Prediction": [
                    "Fraud" if pred == 1 else "Legitimate"
                    for pred in predictions
                ]   
            })
            # -----------------------------
            # RESULTS
            # -----------------------------
            st.subheader("Prediction Results")

            st.dataframe(result_df)
            # -----------------------------
            # DOWNLOAD
            # -----------------------------
            csv = result_df.to_csv(
                index=False
            ).encode("utf-8")

            st.download_button(
                label="📥 Download Predictions",
                data=csv,
                file_name="fraud_predictions.csv",
                mime="text/csv"
            )
            

    except Exception as e:

        st.error(f"Error: {str(e)}")