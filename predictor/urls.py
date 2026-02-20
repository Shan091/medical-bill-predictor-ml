
from django.urls import path
from . import views

urlpatterns = [
    path("", views.predict_bill, name="predict_bill")
]