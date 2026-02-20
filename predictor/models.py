from django.db import models

class PatientRecord(models.Model):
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