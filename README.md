# 💳 Credit Risk Default Prediction System

## 📌 Overview

The Credit Risk Default Prediction System is an end-to-end Machine Learning project designed to identify borrowers who are likely to default on their loans. The system uses historical applicant, loan, bureau, and transaction data to predict default probability and assist financial institutions in making informed lending decisions.

The project combines data preprocessing, feature engineering, ensemble machine learning models, explainable AI techniques, and an interactive Streamlit dashboard.

---

## 🎯 Objectives

* Predict the probability of loan default.
* Improve credit approval decisions.
* Reduce financial losses caused by high-risk borrowers.
* Provide explainable predictions using SHAP.
* Visualize model performance through an interactive dashboard.

---

## 🛠️ Technologies Used

### Programming Language

* Python

### Libraries

* Pandas
* NumPy
* Scikit-Learn
* Matplotlib
* SHAP
* Joblib
* Streamlit

### Machine Learning Techniques

* Ensemble Learning
* Random Forest
* Gradient Boosting
* Feature Engineering
* Risk Segmentation

---

## 📂 Project Structure

```text
Credit-Risk-Default-Prediction/
│
├── app.py
├── credit_risk_ensemble.pkl
│
├── data/
│   ├── applicants.csv
│   ├── bureau.csv
│   ├── loans.csv
│   └── transactions.csv
│
├── plots/
│   ├── roc_pr_curves.png
│   ├── shap_beeswarm.png
│   └── segment_analysis.png
│
├── notebooks/
│   └── credit_risk_notebook.ipynb
│
├── requirements.txt
└── README.md
```

---

## 📊 Dataset Description

The project uses multiple datasets representing different aspects of customer financial behavior.

### Applicants Dataset

Contains applicant-related information such as:

* Income
* Employment details
* Demographics

### Bureau Dataset

Contains credit bureau information:

* Credit history
* Delinquency records
* Credit utilization

### Loans Dataset

Contains:

* Previous loans
* Repayment history
* Days Past Due (DPD)

### Transactions Dataset

Contains:

* Transaction behavior
* Spending patterns
* Financial activity

---

## ⚙️ Machine Learning Pipeline

### 1. Data Preprocessing

* Missing value treatment
* Outlier handling
* Data cleaning

### 2. Feature Engineering

* Debt-to-Income Ratio (DTI)
* Bureau Delinquency Ratio
* Average Days Past Due
* Risk indicators

### 3. Model Building

Ensemble models are trained to improve prediction accuracy.

### 4. Model Evaluation

Performance is measured using:

| Metric       | Score |
| ------------ | ----- |
| AUC-ROC      | 0.856 |
| F1-Score     | 0.612 |
| Precision    | 0.701 |
| Recall       | 0.543 |
| PR-AUC       | 0.623 |
| KS Statistic | 0.521 |

### 5. Explainability

SHAP is used to:

* Explain model predictions
* Identify important features
* Improve model transparency

---

## 📈 Dashboard Features

The Streamlit dashboard includes:

### Model Performance

* Validation metrics
* ROC Curve
* SHAP Feature Importance

### Risk Segment Analysis

* Borrower risk categories
* Portfolio segmentation

### Single Applicant Prediction

Users can input:

* Debt-to-Income Ratio
* Average Days Past Due
* Bureau Delinquency Ratio

The dashboard generates:

* Default probability
* Risk level (Low, Medium, High)

---

## 🚀 Installation

### Clone Repository

```bash
git clone https://github.com/your-username/Credit-Risk-Default-Prediction.git
cd Credit-Risk-Default-Prediction
```

### Create Virtual Environment

```bash
python -m venv .venv
```

### Activate Virtual Environment

#### Windows

```bash
.venv\Scripts\activate
```

#### Linux / Mac

```bash
source .venv/bin/activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

## ▶️ Run the Dashboard

```bash
streamlit run app.py
```

or

```bash
python -m streamlit run app.py
```

The dashboard will be available at:

```text
http://localhost:8501
```

---

## 📊 Visualizations

The project generates:

* ROC Curve
* Precision-Recall Curve
* SHAP Beeswarm Plot
* Risk Segment Analysis

These plots are stored inside the `plots/` directory.

---

## 💼 Business Impact

This solution can help financial institutions:

* Reduce default risk
* Improve credit approval processes
* Enhance portfolio monitoring
* Support explainable lending decisions
* Improve profitability through risk-based lending

---

## 🔮 Future Improvements

* Real-time prediction API
* Cloud deployment
* Automated model retraining
* Model monitoring and drift detection
* Advanced boosting algorithms (XGBoost, LightGBM)

---

## 👩‍💻 Author

**Nandini Muthineni**

Machine Learning & Data Science Enthusiast

---

## 📜 License

This project is intended for educational, academic, and portfolio purposes.
