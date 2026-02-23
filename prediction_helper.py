import pandas as pd
from joblib import load

model_rest=load("artifacts/model_rest.joblib")
model_young=load("artifacts/model_young.joblib")
scaler_rest=load("artifacts/scaler_rest.joblib")
scaler_young=load("artifacts/scaler_young.joblib")

def calculate_normalized_risk_score(medical_history):

    risk_scores = {
        "diabetes": 6,
        "heart disease": 8,
        "high blood pressure": 6,
        "thyroid": 5,
        "no disease": 0,
        "none": 0
    }

    # 🔹 Split diseases
    diseases = medical_history.lower().split("&")

    # 🔹 Clean each disease
    diseases = [d.strip() for d in diseases]

    # 🔹 If only one disease, add 'none'
    if len(diseases) == 1:
        diseases.append("none")

    # 🔹 Calculate total risk
    total_risk_score = 0
    for disease in diseases:
        total_risk_score += risk_scores.get(disease, 0)

    # 🔹 Use training min & max values (IMPORTANT)
    TRAIN_MIN_RISK = 0
    TRAIN_MAX_RISK = 14

    normalized_risk_score = (
        (total_risk_score - TRAIN_MIN_RISK)
        / (TRAIN_MAX_RISK - TRAIN_MIN_RISK)
    )

    return normalized_risk_score

def preprocess_input(input_dict):
    expected_columns=['age','number_of_dependants',
                      'income_lakhs','insurance_plan',
                      'normalized_risk_score','gender_Male',
                      'region_Northwest','region_Southeast',
                      'region_Southwest','marital_status_Unmarried',
                      'bmi_category_Obesity','bmi_category_Overweight',
                      'bmi_category_Underweight','smoking_status_Occasional',
                      'smoking_status_Regular','employment_status_Salaried',
                      'employment_status_Self-Employed']

    insurance_plan_encoding={'Bronze':1,'Silver':2,'Gold':3}

    df=pd.DataFrame(0,columns=expected_columns,index=[0])

    # 2️⃣ Fill numeric columns
    df['age'] = input_dict['age']
    df['number_of_dependants'] = input_dict['number_of_dependants']
    df['income_lakhs'] = input_dict['income_lakhs']
    df['insurance_plan'] = insurance_plan_encoding[input_dict['insurance_plan']]
    df['genetical_risk']=input_dict['genetical_risk']

    # 3️⃣ Handle categorical one-hot columns
    for key, value in input_dict.items():

        column_name = f"{key}_{value}"

        if column_name in df.columns:
            df[column_name] = 1

    df['normalized_risk_score']=calculate_normalized_risk_score(input_dict['medical_history'])

    df=handle_scaling(input_dict['age'],df)
    return df

def handle_scaling(age,df):
    if age<=25:
        scaler_object=scaler_young
    else:
        scaler_object=scaler_rest

    cols_to_scale=scaler_object['cols_to_scale']
    scaler=scaler_object['scaler']
    df['income_level']=None
    df[cols_to_scale]=scaler.transform(df[cols_to_scale])
    df.drop('income_level',axis=1,inplace=True)
    return df

def predict(input_dict):
    input_df=preprocess_input(input_dict)

    if input_dict['age'] <= 25:
        expected_columns = model_young.feature_names_in_
        input_df = input_df[expected_columns]
        prediction = model_young.predict(input_df)
    else:
        expected_columns = model_rest.feature_names_in_
        input_df = input_df[expected_columns]
        prediction = model_rest.predict(input_df)

    return int(prediction[0])