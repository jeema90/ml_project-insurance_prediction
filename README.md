# ML_PROJECT-insurance_prediction

🏥 Insurance Cost Prediction App
=================================

This is a Streamlit web application that predicts insurance cost using machine learning.

The app collects user details and uses trained models to estimate the expected insurance cost.

-----------------------------------------------------------------------------------------------------------------------------------------
🚀 Features
============

-> Clean Streamlit UI with organized sections

-> Age-based model selection:

     Model for age ≤ 25

     Model for age > 25

-> Custom feature engineering (medical risk score)

-> Manual one-hot encoding to match training features

-> Separate scalers for different age groups

-----------------------------------------------------------

🧠 How It Works
=================

User enters:

-> Age

-> Income

-> Number of dependents

-> Medical history

-> Lifestyle details

-> Insurance plan

---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
The app:
=========

-> Calculates a normalized medical risk score

-> Converts categorical inputs into model-ready format

-> Applies the correct scaler

-> Selects the correct model based on age

-> Returns predicted insurance cost

----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
📂 Project Structure
======================
```text
project_ml/
│
├── main.py                  # Streamlit UI
├── prediction_helper.py     # Preprocessing & prediction logic
│
├── artifacts/
│   ├── model_young.joblib
│   ├── model_rest.joblib
│   ├── scaler_young.joblib
│   └── scaler_rest.joblib
│
└── README.md
```
----------------------------------------------------------------------------------------------------------------------------------------------
▶️ How to Run
================

-> Create virtual environment:

-> python -m venv .venv

Activate it:
-----------

-> .venv\Scripts\activate

Install dependencies:
---------------------

-> pip install streamlit,pandas,scikit-learn,joblib & xgboost

Run the app:
---------------

-> streamlit run main.py

----------------------------------------------------------------------------------------------------------------------------------------------------
📌 What This Project Demonstrates
=========================================

-> End-to-end ML deployment

-> Feature engineering at inference time

-> Handling feature alignment issues

-> Model segmentation

-> Real-world debugging and error handling

--------------------------------------------------------------------------------------------------------------------------------------------------------
