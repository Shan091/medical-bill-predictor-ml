from django.shortcuts import render
import tensorflow as tf
import numpy as np
import pandas as pd
import os
from django.conf import settings
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required
from .models import PatientRecord 
from django.shortcuts import render, redirect, get_object_or_404


from .models import PatientRecord 

MODEL_PATH = os.path.join(settings.BASE_DIR, 'predictor', 'final_insurance_model.keras')
model = tf.keras.models.load_model(MODEL_PATH)

@login_required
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
            user=request.user if request.user.is_authenticated else None,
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


def register_user(request):
    if request.method == 'POST' :

        form = UserCreationForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('login')


    else:
        form = UserCreationForm()


from django.shortcuts import render, redirect
from django.contrib.auth.forms import UserCreationForm

def register_user(request):
    if request.method == 'POST':
        # 1. Pass the submitted data directly to the form
        form = UserCreationForm(request.POST)
        
        # 2. Django automatically checks if the username is taken and passwords match
        if form.is_valid():
            form.save() # This creates the user AND encrypts the password!
            return redirect('login') # Send them to the login page after success
    else:
        # If they are just clicking the link to visit the page, give them an empty form
        form = UserCreationForm()

    return render(request, 'register.html', {'form': form})



@login_required
def user_dashboard(request):
    my_records = PatientRecord.objects.filter(user=request.user).order_by('-created_at')

    return render(request, 'dashboard.html', {'records': my_records})



@login_required
def delete_prediction(request, record_id):
    record = get_object_or_404(PatientRecord, id=record_id, user=request.user)
    record.delete()

    return redirect('dashboard')