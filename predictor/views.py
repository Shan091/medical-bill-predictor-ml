from django.shortcuts import render
import tensorflow as tf
import numpy as np
import pandas as pd
import os
from django.conf import settings

# 1. IMPORT YOUR NEW DATABASE MODEL HERE
from .models import PatientRecord 

MODEL_PATH = os.path.join(settings.BASE_DIR, 'predictor', 'final_insurance_model.keras')
model = tf.keras.models.load_model(MODEL_PATH)

def predict_bill(request):
    predicted_bill = None

    if request.method == 'POST':
        age = float(request.POST.get('age'))
        bmi = float(request.POST.get('bmi'))
        children = float(request.POST.get('children'))
        sex = request.POST.get('sex')
        smoker = request.POST.get('smoker')
        region = request.POST.get('region')

        patient_data = {
            'age': [age],
            'bmi': [bmi],
            'children': [children],
            'sex_male': [1 if sex == 'male' else 0],
            'smoker_yes': [1 if smoker == 'yes' else 0],
            'region_northwest': [1 if region == 'northwest' else 0],
            'region_southeast': [1 if region == 'southeast' else 0],
            'region_southwest': [1 if region == 'southwest' else 0]
        }
        
        new_patient_df = pd.DataFrame(patient_data)
        log_prediction = model.predict(new_patient_df, verbose=0)
        dollar_prediction = np.exp(log_prediction[0][0])
        
        
        PatientRecord.objects.create(
            age=age,
            bmi=bmi,
            children=children,
            sex=sex,
            smoker=smoker,
            region=region,
            predicted_bill=dollar_prediction
        )
        
        predicted_bill = f"{dollar_prediction:,.2f}"

    return render(request, 'index.html', {'prediction': predicted_bill})