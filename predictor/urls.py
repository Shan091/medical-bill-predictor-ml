
from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [
    path('', views.landing_page, name="landing"),
    path("predict", views.predict_bill, name="predict"),
    path('dashboard/', views.user_dashboard, name='dashboard'),
    path('delete/<int:record_id>/', views.delete_prediction, name='delete'),
    path('edit/<int:record_id>/', views.edit_prediction, name='edit'),
    path('api/predict/', views.predict_bill_api, name='api_predict')
]