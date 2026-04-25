from fastapi import FastAPI
from pydantic import BaseModel
import uvicorn
import joblib

model = joblib.load('model.pkl')
scaler = joblib.load('scaler.pkl')

diabetes_app = FastAPI()


class DiabetesSchema(BaseModel):
    Pregnancies: int
    Glucose: float
    BloodPressure: float
    SkinThickness: float
    Insulin: float
    BMI: float
    DiabetesPedigreeFunction: float
    Age: int


@diabetes_app.post('/predict/', response_model=dict)
async def check_diabetes(diabetes: DiabetesSchema):
    diabetes_dict = diabetes.model_dump()

    diabetes_data = [
        diabetes_dict['Pregnancies'],
        diabetes_dict['Glucose'],
        diabetes_dict['BloodPressure'],
        diabetes_dict['SkinThickness'],
        diabetes_dict['Insulin'],
        diabetes_dict['BMI'],
        diabetes_dict['DiabetesPedigreeFunction'],
        diabetes_dict['Age']
    ]

    scaled_data = scaler.transform([diabetes_data])
    pred = model.predict(scaled_data)[0]
    prob = model.predict_proba(scaled_data)[0][1]

    final_pred = 'Diabetes' if pred == 1 else 'No Diabetes'
    return {
        'diabetes': final_pred,
        'probability': float(round(prob, 4))
    }


if __name__ == '__main__':
    uvicorn.run(diabetes_app, host='127.0.0.1', port=8000)