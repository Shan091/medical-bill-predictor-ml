from django.db import models
from django.contrib.auth.models import User

class PatientRecord(models.Model):

    user = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True)
    age = models.IntegerField()
    bmi = models.FloatField()
    children = models.IntegerField()
    sex = models.CharField(max_length=10)
    smoker = models.CharField(max_length=5)
    region = models.CharField(max_length=20)
    predicted_bill = models.FloatField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.age}yo {self.sex} - Predicted: ${self.predicted_bill:,.2f}"
    

class PredictionHistory(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    
    age = models.IntegerField()
    bmi = models.FloatField()
    children = models.IntegerField()
    smoker = models.CharField(max_length=10)
    sex = models.CharField(max_length=10)
    region = models.CharField(max_length=20)
    
    predicted_cost = models.FloatField()
    
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} - ${self.predicted_cost}"