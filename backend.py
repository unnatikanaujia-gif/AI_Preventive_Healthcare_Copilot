import requests
import json

# ==========================================================
# IBM CONFIGURATION
# ==========================================================

IBM_API_KEY = "c7Nv3fPg8a53UCX5HgT9ezUKGNIbp0tX9OgE_BRV-Uge"

IAM_URL = "https://iam.cloud.ibm.com/identity/token"

DIABETES_ENDPOINT = "https://au-syd.ml.cloud.ibm.com/ml/v4/deployments/dp/predictions?version=2021-05-01"

HEART_ENDPOINT = "https://au-syd.ml.cloud.ibm.com/ml/v4/deployments/hd/predictions?version=2021-05-01"

KIDNEY_ENDPOINT = "https://au-syd.ml.cloud.ibm.com/ml/v4/deployments/kd/predictions?version=2021-05-01"

HYPERTENSION_ENDPOINT = "https://au-syd.ml.cloud.ibm.com/ml/v4/deployments/hyper/predictions?version=2021-05-01"


# ==========================================================
# GET IBM TOKEN
# ==========================================================

def get_ibm_token():

    response = requests.post(

        IAM_URL,

        headers={
            "Content-Type":"application/x-www-form-urlencoded"
        },

        data={

            "apikey":IBM_API_KEY,

            "grant_type":"urn:ibm:params:oauth:grant-type:apikey"

        }

    )

    if response.status_code==200:

        return response.json()["access_token"]

    else:

        raise Exception("Unable to generate IBM Token")


# ==========================================================
# COMMON IBM PREDICTION FUNCTION
# ==========================================================

def predict(endpoint,fields,values):

    token=get_ibm_token()

    headers={

        "Authorization":f"Bearer {token}",

        "Content-Type":"application/json",

        "Accept":"application/json"

    }

    payload={

        "input_data":[

            {

                "fields":fields,

                "values":[values]

            }

        ]

    }

    response=requests.post(

        endpoint,

        headers=headers,

        json=payload

    )

    if response.status_code != 200:

     print("="*80)
     print("STATUS CODE:", response.status_code)
     print("="*80)
     print(response.text)
     print("="*80)

     raise Exception(response.text)


# ==========================================================
# EXTRACT PREDICTION
# ==========================================================

def extract_prediction(result):

    try:

        return result["predictions"][0]["values"][0][0]

    except:

        return "Unknown"
# ==========================================================
# DIABETES PREDICTION
# ==========================================================

def predict_diabetes(

    age,
    blood_pressure,
    bmi,
    diabetes_pedigree_function,
    glucose,
    insulin,
    pregnancies,
    skin_thickness

):

    fields=[

        "Age",
        "BloodPressure",
        "BMI",
        "DiabetesPedigreeFunction",
        "Glucose",
        "Insulin",
        "Pregnancies",
        "SkinThickness"

    ]

    values=[

        age,
        blood_pressure,
        bmi,
        diabetes_pedigree_function,
        glucose,
        insulin,
        pregnancies,
        skin_thickness

    ]

    result=predict(

        DIABETES_ENDPOINT,

        fields,

        values

    )

    return extract_prediction(result)



# ==========================================================
# HEART DISEASE PREDICTION
# ==========================================================

def predict_heart(

    age,
    ca,
    chol,
    cp,
    exang,
    fbs,
    oldpeak,
    restecg,
    sex,
    slope,
    thal,
    thalach,
    trestbps

):

    fields=[

        "age",
        "ca",
        "chol",
        "cp",
        "dataset",
        "exang",
        "fbs",
        "id",
        "oldpeak",
        "restecg",
        "sex",
        "slope",
        "thal",
        "thalch",
        "trestbps"

    ]

    values=[

        age,
        ca,
        chol,
        cp,

        "Cleveland",   # dataset

        exang,
        fbs,

        1,             # id

        oldpeak,
        restecg,
        sex,
        slope,
        thal,
        thalach,
        trestbps

    ]

    result=predict(

        HEART_ENDPOINT,

        fields,

        values

    )

    return extract_prediction(result)
# ==========================================================
# KIDNEY DISEASE PREDICTION
# ==========================================================

def predict_kidney(

    al,
    bp,
    bu,
    hemo,
    htn,
    pot,
    rbc,
    rbcc,
    sc,
    sg,
    sod,
    su,
    wbcc

):

    fields=[

        "Al",
        "Bp",
        "Bu",
        "Hemo",
        "Htn",
        "Pot",
        "Rbc",
        "Rbcc",
        "Sc",
        "Sg",
        "Sod",
        "Su",
        "Wbcc"

    ]

    values=[

        al,
        bp,
        bu,
        hemo,
        htn,
        pot,
        rbc,
        rbcc,
        sc,
        sg,
        sod,
        su,
        wbcc

    ]

    result=predict(

        KIDNEY_ENDPOINT,

        fields,

        values

    )

    return extract_prediction(result)



# ==========================================================
# HYPERTENSION PREDICTION
# ==========================================================

def predict_hypertension(

    age,
    bmi,
    bp_history,
    exercise_level,
    family_history,
    medication,
    salt_intake,
    sleep_duration,
    smoking_status,
    stress_score

):

    fields=[

        "Age",
        "BMI",
        "BP_History",
        "Exercise_Level",
        "Family_History",
        "Medication",
        "Salt_Intake",
        "Sleep_Duration",
        "Smoking_Status",
        "Stress_Score"

    ]

    values=[

        age,
        bmi,
        bp_history,
        exercise_level,
        family_history,
        medication,
        salt_intake,
        sleep_duration,
        smoking_status,
        stress_score

    ]

    result=predict(

        HYPERTENSION_ENDPOINT,

        fields,

        values

    )

    return extract_prediction(result)
# ==========================================================
# PREDICT ALL DISEASES
# ==========================================================

def predict_all(data):

    results={}

    try:

        results["diabetes"]=predict_diabetes(

            data["age"],
            data["blood_pressure"],
            data["bmi"],
            data["diabetes_pedigree"],
            data["glucose"],
            data["insulin"],
            data["pregnancies"],
            data["skin_thickness"]

        )

    except Exception as e:

        results["diabetes"]=f"Error: {e}"

    try:

        results["heart"]=predict_heart(

            data["age"],
            data["ca"],
            data["chol"],
            data["cp"],
            data["exang"],
            data["fbs"],
            data["oldpeak"],
            data["restecg"],
            data["sex"],
            data["slope"],
            data["thal"],
            data["thalach"],
            data["trestbps"]

        )

    except Exception as e:

        results["heart"]=f"Error: {e}"

    try:

        results["kidney"]=predict_kidney(

            data["al"],
            data["bp"],
            data["bu"],
            data["hemo"],
            data["htn"],
            data["pot"],
            data["rbc"],
            data["rbcc"],
            data["sc"],
            data["sg"],
            data["sod"],
            data["su"],
            data["wbcc"]

        )

    except Exception as e:

        results["kidney"]=f"Error: {e}"

    try:

        results["hypertension"]=predict_hypertension(

            data["age"],
            data["bmi"],
            data["bp_history"],
            data["exercise_level"],
            data["family_history"],
            data["medication"],
            data["salt_intake"],
            data["sleep_duration"],
            data["smoking_status"],
            data["stress_score"]

        )

    except Exception as e:

        results["hypertension"]=f"Error: {e}"

    return results