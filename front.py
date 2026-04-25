import streamlit as st
import requests

st.title('Diabetes Project')

api_url = 'http://127.0.0.1:8000/predict/'

Pregnancies = st.number_input(label='Pregnancies', min_value=0, value=4, step=1)
Glucose = st.number_input(label='Glucose', min_value=0.0, value=4.0, step=1.0)
BloodPressure = st.number_input(label='Blood Pressure', min_value=0.0, value=4.0, step=1.0)
SkinThickness = st.number_input(label='Skin Thickness', min_value=0.0, value=5.0, step=1.0)
Insulin = st.number_input(label='Insulin', min_value=0.0, value=4.0, step=1.0)
BMI = st.number_input(label='BMI', min_value=0.0, value=1.3, step=0.1)
DiabetesPedigreeFunction = st.number_input(label='Diabetes Pedigree Function', min_value=0.0, value=0.13, step=0.01)
Age = st.number_input(label='Age', min_value=0, value=6, step=1)

diabetes_data = {
    "Pregnancies": Pregnancies,
    "Glucose": Glucose,
    "BloodPressure": BloodPressure,
    "SkinThickness": SkinThickness,
    "Insulin": Insulin,
    "BMI": BMI,
    "DiabetesPedigreeFunction": DiabetesPedigreeFunction,
    "Age": Age
}

if st.button('Send'):
    try:
        answer = requests.post(api_url, json=diabetes_data, timeout=10)
        if answer.status_code == 200:
            result = answer.json()
            st.json(result)
        else:
            st.error(f'Ошибка: {answer.status_code}')
    except requests.exceptions.RequestException:
        st.error('Не удалось подключиться к API')