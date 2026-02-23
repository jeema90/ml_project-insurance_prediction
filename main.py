import streamlit as st
import pandas as pd
from prediction_helper import predict

st.title("🏥 Insurance Prediction Form")

# ------------------ SECTION 1 ------------------
st.markdown(
    "<h4 style='margin-bottom:5px;'>📊 Basic Financial Details</h4>",
    unsafe_allow_html=True
)

col1, col2, col3 = st.columns(3)

with col1:
    age = st.number_input("Age", 18, 100, step=1)

with col2:
    number_of_dependents = st.number_input("Dependents", 0, 20, step=1)

with col3:
    income_lakhs = st.number_input("Income (Lakhs)", 0, 200, step=1)



# ------------------ SECTION 2 ------------------
st.markdown(
    "<h4 style='margin-bottom:5px;'>👤 Personal Details</h4>",
    unsafe_allow_html=True
)

col4, col5, col6 = st.columns(3)

with col4:
    gender = st.selectbox("Gender", ['Male', 'Female'])

with col5:
    marital_status = st.selectbox("Marital Status",
                                  ['Unmarried', 'Married'])

with col6:
    employment_status = st.selectbox("Employment Status",
                                     ['Self-Employed', 'Freelancer', 'Salaried'])



# ------------------ SECTION 3 ------------------
st.markdown(
    "<h4 style='margin-bottom:5px;'>🌍 Lifestyle & Health</h4>",
    unsafe_allow_html=True
)

col7, col8, col9 = st.columns(3)

with col7:
    region = st.selectbox("Region",
                          ['Northeast', 'Northwest', 'Southeast', 'Southwest'])

with col8:
    bmi_category = st.selectbox("BMI Category",
                                ['Overweight', 'Underweight', 'Normal', 'Obesity'])

with col9:
    smoking_status = st.selectbox("Smoking Status",
                                  ['Regular', 'No Smoking', 'Occasional'])



# ------------------ SECTION 4 ------------------
st.markdown(
    "<h4 style='margin-bottom:5px;'>🩺 Medical & Plan</h4>",
    unsafe_allow_html=True
)

col10, col11,col12 = st.columns(3)

with col10:
    medical_history = st.selectbox(
        "Medical History",
        ['High blood pressure',
         'No Disease',
         'Diabetes & High blood pressure',
         'Diabetes & Heart disease',
         'Diabetes',
         'Diabetes & Thyroid',
         'Heart disease',
         'Thyroid',
         'High blood pressure & Heart disease']
    )

with col11:
    insurance_plan = st.selectbox("Insurance Plan",
                                  ['Silver', 'Bronze', 'Gold'])

with col12:
    genetical_risk = st.number_input("Genetical Risk", 0, 18, step=1)


# ------------------ PREDICT BUTTON ------------------
input_dict = {
        "age": age,
        "number_of_dependants": number_of_dependents,
        "income_lakhs": income_lakhs,
        "gender": gender,
        "marital_status": marital_status,
        "employment_status": employment_status,
        "region": region,
        "bmi_category": bmi_category,
        "smoking_status": smoking_status,
        "medical_history": medical_history,
        "insurance_plan": insurance_plan,
        "genetical_risk":genetical_risk

    }

if st.button("Predict"):
    prediction=predict(input_dict)


    st.success(f"predicted premium:{prediction}")


    # Replace with actual model prediction


