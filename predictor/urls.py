
from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [
    path('api/dashboard/', views.dashboard_api, name='api_dashboard'),
    path('api/delete/<int:record_id>/', views.delete_prediction_api, name='api_delete'),
    path('api/edit/<int:record_id>/', views.edit_prediction_api, name='api_edit'),
    path('api/predict/', views.predict_bill_api, name='api_predict')
]