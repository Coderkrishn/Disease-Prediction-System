import joblib
import pandas as pd
from statistics import mode

rf_model = joblib.load("rf_model.pkl")
nb_model = joblib.load("nb_model.pkl")
svm_model = joblib.load("svm_model.pkl")
encoder = joblib.load("encoder.pkl")
symptom_index = joblib.load("symptom_index.pkl")
symptoms = joblib.load("symptoms.pkl")


def predict_disease(input_symptoms: str):
    input_symptoms = [s.strip().lower() for s in input_symptoms.split(",")]
    input_data = [0] * len(symptom_index)

    for symptom in input_symptoms:
        if symptom in symptom_index:
            input_data[symptom_index[symptom]] = 1

    
    if sum(input_data) == 0:
        return {
            "Error": "No valid symptoms detected",
            "Message": "Please enter symptoms from the known symptom list."
        }

    input_df = pd.DataFrame([input_data], columns=symptoms)

    rf_pred = encoder.classes_[rf_model.predict(input_df)[0]]
    nb_pred = encoder.classes_[nb_model.predict(input_df)[0]]
    svm_pred = encoder.classes_[svm_model.predict(input_df)[0]]

    predictions = [rf_pred, nb_pred, svm_pred]
    final_pred = mode(predictions)

    agreement = predictions.count(final_pred)
    confidence = round((agreement / len(predictions)) * 100, 2)

    return {
        "Random Forest": rf_pred,
        "Naive Bayes": nb_pred,
        "SVM": svm_pred,
        "Final Prediction": final_pred,
        "Confidence (%)": confidence,
        "Agreement": f"{agreement} out of {len(predictions)} models agree"
    }
