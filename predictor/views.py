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
from django.shortcuts import render, redirect
from django.contrib.auth.forms import UserCreationForm
from .apps import PredictorConfig
from .models import PatientRecord 
from rest_framework.permissions import IsAuthenticated
from rest_framework.decorators import permission_classes
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def dashboard_api(request):
    """Fetches all records for the logged-in user and returns them as JSON."""
    my_records = PatientRecord.objects.filter(user=request.user).order_by('-created_at')
    
    records_list = []
    for record in my_records:
        records_list.append({
            'id': record.id,
            'age': record.age,
            'bmi': record.bmi,
            'children': record.children,
            'sex': record.sex,
            'smoker': record.smoker,
            'region': record.region,
            'predicted_bill': record.predicted_bill,
            'created_at': record.created_at.strftime("%b %d, %Y") # Formats date nicely
        })

    return Response({"status": "success", "records": records_list})


@api_view(['DELETE'])
@permission_classes([IsAuthenticated])
def delete_prediction_api(request, record_id):
    """Deletes a specific record."""
    record = get_object_or_404(PatientRecord, id=record_id, user=request.user)
    record.delete()

    return Response({"status": "success", "message": "Record deleted successfully."})


@api_view(['PUT'])
@permission_classes([IsAuthenticated])
def edit_prediction_api(request, record_id):
    """Updates a record, runs the ML model again, and saves the new prediction."""
    record = get_object_or_404(PatientRecord, id=record_id, user=request.user)

    record.age = int(request.data.get('age'))
    record.bmi = float(request.data.get('bmi'))
    record.children = int(request.data.get('children'))
    record.sex = request.data.get('sex')
    record.smoker = request.data.get('smoker')
    record.region = request.data.get('region')

    patient_data = {
        'age' : [record.age],
        'bmi' : [record.bmi],
        'children' : [record.children],
        'sex_male': [1 if record.sex == 'male' else 0],
        'smoker_yes': [1 if record.smoker == 'yes' else 0],
        'region_northwest': [1 if record.region == 'northwest' else 0],
        'region_southeast': [1 if record.region == 'southeast' else 0],
        'region_southwest': [1 if record.region == 'southwest' else 0]
    }

    new_patient_df = pd.DataFrame(patient_data)
    log_prediction = PredictorConfig.model.predict(new_patient_df, verbose=0)
    dollar_prediction = np.exp(log_prediction[0][0])
    
    record.predicted_bill = dollar_prediction
    record.save()
    
    return Response({
        "status": "success", 
        "message": "Record updated successfully.",
        "new_prediction": float(dollar_prediction)
    })

@api_view(['POST'])
@permission_classes([IsAuthenticated])
def predict_bill_api(request):
    """
    Receives JSON data from React, runs the Keras model, and returns the predicted cost.
    """
    data = request.data
    
    try:
        age = float(data.get('age', 0))
        bmi = float(data.get('bmi', 0.0))
        children = int(data.get('children', 0))
        smoker = data.get('smoker', 'no')
        sex = data.get('sex', 'male')
        region = data.get('region', 'southwest')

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
        log_prediction = PredictorConfig.model.predict(new_patient_df, verbose=0)
        dollar_prediction = np.exp(log_prediction[0][0])

        final_cost = dollar_prediction

        return Response({
            "status": "success",
            "predicted_cost": round(final_cost, 2)
        }, status=200)

    except Exception as e:
        return Response({
            "status": "error",
            "message": f"Prediction failed: {str(e)}"
        }, status=400)