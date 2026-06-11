# 💳 Credit Card Fraud Detection System

A Machine Learning-based web application that detects fraudulent credit card transactions using a Random Forest Classifier. The application allows users to upload transaction data in CSV format and predicts whether each transaction is fraudulent or legitimate.

---

## 📌 Project Overview

Credit card fraud is one of the major challenges faced by financial institutions. Due to the highly imbalanced nature of transaction data, traditional machine learning approaches often struggle to identify fraudulent transactions effectively.

This project aims to build a robust fraud detection system by:

- Performing Exploratory Data Analysis (EDA)
- Handling class imbalance using SMOTE
- Training and comparing multiple machine learning models
- Selecting the best-performing model based on evaluation metrics
- Deploying the final model using Streamlit

---

## Deployment Link :- https://credit-card-fraud-detection-jbzzzaigcekdkzgarpw6tz.streamlit.app/

---

## 🚀 Features

- Upload transaction data using CSV files
- Predict fraudulent and legitimate transactions
- Display fraud probability for each transaction
- Download prediction results as CSV
- User-friendly Streamlit interface
- Handles real-world imbalanced datasets

---

## 📂 Dataset

Dataset Used:

**Credit Card Fraud Detection Dataset**

Dataset Characteristics:

- 284,807 transactions
- 492 fraud transactions
- Highly imbalanced dataset
- Features:
  - Time
  - V1 – V28 (PCA-transformed features)
  - Amount
  - Class (Target Variable)

Target Variable:

- 0 → Legitimate Transaction
- 1 → Fraudulent Transaction

---

## 🔄 Project Workflow

### 1. Data Collection

- Loaded the credit card transaction dataset
- Inspected data types and structure

### 2. Exploratory Data Analysis (EDA)

- Checked missing values
- Analyzed class distribution
- Correlation analysis
- Visualized transaction patterns

### 3. Data Preprocessing

- Feature-target separation
- Train-test split
- Handled class imbalance using SMOTE

### 4. Model Training

The following models were trained and evaluated:

- Logistic Regression
- Random Forest Classifier
- XGBoost Classifier

### 5. Model Evaluation

Evaluation Metrics:

- Accuracy
- Precision
- Recall
- F1 Score
- ROC-AUC Score
- Confusion Matrix
- ROC Curve

### 6. Model Selection

Random Forest was selected as the final model based on its superior F1 Score and balanced fraud detection performance.

### 7. Deployment

- Saved trained model using Joblib
- Built interactive Streamlit application
- Enabled CSV upload and bulk prediction

---

## 📊 Model Performance

| Model | Precision | Recall | F1 Score | ROC-AUC |
|---------|---------|---------|---------|---------|
| Logistic Regression | 0.13 | 0.87 | 0.23 | 0.97 |
| Random Forest | 0.85 | 0.80 | **0.83** | 0.97 |
| XGBoost | 0.80 | 0.82 | 0.81 | 0.98 |

### Final Model

**Random Forest Classifier**

Reasons for Selection:

- Highest F1 Score
- Strong precision-recall balance
- Robust performance on imbalanced data
- Lower false positive rate

---

## 🖥️ Streamlit Application

### Application Features

- Upload transaction CSV file
- Predict fraud probability
- View fraud predictions
- Download prediction results

### Sample Output

| Time | Amount | Fraud Probability (%) | Prediction |
|--------|--------|--------|--------|
| 406 | 0.00 | 49 | Legitimate |
| 4462 | 239.93 | 100 | Fraud |

---

## 🛠️ Technologies Used

### Programming Language

- Python

### Libraries

- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-Learn
- Imbalanced-Learn (SMOTE)
- Joblib
- Streamlit

---

## 📁 Project Structure

```text
Credit_Card_Fraud_Detection/

│
├── app.py
├── fraud_detection_model.pkl
├── requirements.txt
├── README.md
│
├── notebooks/
│   ├── EDA.ipynb
│   └── Model_Training.ipynb
│
└── screenshots/
```

## 🎯 Future Improvements

- Hyperparameter tuning using GridSearchCV
- Real-time fraud detection
- Explainable AI using SHAP
- Integration with cloud databases
- REST API deployment using FastAPI

---

## 👩‍💻 Author

**Karra Harshita**

Electronics and Telecommunication Engineering Student

Interested in:
- Machine Learning
- Data Science
- Software Development

---

## ⭐ Acknowledgements

- Scikit-Learn
- Streamlit
- Kaggle Credit Card Fraud Detection Dataset