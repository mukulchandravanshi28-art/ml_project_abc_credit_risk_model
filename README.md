# 📊 ABC Finance - Credit Risk Modelling

An end-to-end Machine Learning application that predicts the probability of loan default and generates a credit score and risk rating for loan applicants.

The project demonstrates the complete ML lifecycle including data preprocessing, feature engineering, model training, model serialization, and deployment using Streamlit.

---

## 🚀 Live Demo

🔗 https://ml-project-abc-credit-risk-model.streamlit.app/

---

## 📌 Business Problem

Financial institutions must assess the risk associated with loan applicants before approving loans.

Incorrect lending decisions can result in:

* Increased defaults
* Financial losses
* Higher collection costs
* Poor portfolio quality

This project helps lenders estimate:

✅ Default Probability
✅ Credit Score
✅ Risk Rating

before loan approval.

---

# 🎯 Project Objective

Build a machine learning system that evaluates an applicant's financial and credit profile and predicts the likelihood of default.

The model provides:

* Probability of Default (PD)
* Credit Score
* Customer Risk Rating

---

# 🏗 Solution Architecture

```text
User Input
     │
     ▼
Feature Engineering
     │
     ▼
Data Scaling
     │
     ▼
Logistic Regression Model
     │
     ▼
Default Probability
     │
     ├── Credit Score
     └── Risk Rating
```

---

# 🧠 Machine Learning Model

### Algorithm Used

**Logistic Regression**

Why Logistic Regression?

* Highly interpretable
* Industry-standard model for credit risk
* Produces probability outputs
* Fast inference time
* Suitable for binary classification problems

Target Variable:

```text
0 → Non Default
1 → Default
```

---

# 📊 Features Used

### Applicant Information

| Feature        | Description             |
| -------------- | ----------------------- |
| Age            | Applicant age           |
| Residence Type | Owned, Rented, Mortgage |

### Loan Information

| Feature      | Description                     |
| ------------ | ------------------------------- |
| Loan Amount  | Requested loan amount           |
| Loan Tenure  | Loan duration in months         |
| Loan Purpose | Home, Education, Auto, Personal |
| Loan Type    | Secured / Unsecured             |

### Credit Behaviour

| Feature                  | Description                   |
| ------------------------ | ----------------------------- |
| Open Loan Accounts       | Active credit accounts        |
| Credit Utilization Ratio | Utilized credit percentage    |
| Delinquency Ratio        | Delinquent payment percentage |
| Average DPD              | Average Days Past Due         |

### Engineered Features

| Feature                | Description          |
| ---------------------- | -------------------- |
| Loan-to-Income Ratio   | Loan Amount ÷ Income |
| Encoded Residence Type | One-Hot Encoded      |
| Encoded Loan Purpose   | One-Hot Encoded      |
| Encoded Loan Type      | One-Hot Encoded      |

---

# ⚙️ Feature Engineering

The application automatically creates:

### Loan-to-Income Ratio

This is one of the most important lending indicators.

Formula:

```text
Loan Amount / Annual Income
```

Higher ratios generally indicate higher credit risk.

### One-Hot Encoding

Categorical variables are transformed into numerical features:

* Residence Type
* Loan Purpose
* Loan Type

### Feature Scaling

Numerical features are scaled before being passed to the model.

---

# 📈 Outputs

The application provides three outputs:

## 1. Default Probability

Probability that the customer may default on the loan.

Example:

```text
12.5%
```

---

## 2. Credit Score

A score derived from the predicted probability.

Example:

```text
742
```

---

## 3. Risk Rating

Example categories:

```text
Low Risk
Medium Risk
High Risk
```

---

# 💻 Technology Stack

## Programming Language

* Python

## Data Processing

* Pandas
* NumPy

## Machine Learning

* Scikit-Learn
* Logistic Regression

## Model Serialization

* Joblib

## Deployment

* Streamlit

## Version Control

* Git
* GitHub

---

# 📂 Project Structure

```text
ml_project_abc_credit_risk_model/

│
├── main.py
├── prediction_helper.py
│
├── artifacts/
│   ├── model_data.joblib
│
├── requirements.txt
├── runtime.txt
├── README.md
└── .gitignore
```

---

# ▶️ Running Locally

### Clone Repository

```bash
git clone https://github.com/yourusername/ml_project_abc_credit_risk_model.git

cd ml_project_abc_credit_risk_model
```

### Create Virtual Environment

```bash
python -m venv venv
```

### Activate Environment

Windows

```bash
venv\Scripts\activate
```

Linux / Mac

```bash
source venv/bin/activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Start Application

```bash
streamlit run main.py
```

---

# 📷 Application Preview

Add screenshots here.

### Home Screen

![Home Screen](images/home.png)

### Prediction Results

![Results](images/result.png)

---

# 🎓 Key Learning Outcomes

This project helped me strengthen my understanding of:

* Credit Risk Modelling
* Logistic Regression
* Probability-Based Classification
* Feature Engineering
* Data Scaling
* One-Hot Encoding
* Streamlit Development
* Model Deployment
* GitHub Project Management

---

# 🔮 Future Enhancements

* XGBoost Risk Model
* SHAP Explainability
* Feature Importance Dashboard
* Batch Prediction Support
* Loan Approval Recommendation Engine
* Model Monitoring Dashboard

---

# 👨‍💻 Author

**Mukul Chandravanshi**

* LinkedIn: https://www.linkedin.com/in/mukul-chandravanshi/
* GitHub: https://github.com/mukulchandravanshi28-art

---

# ⭐ Support

If you found this project useful, consider giving it a ⭐ on GitHub.
