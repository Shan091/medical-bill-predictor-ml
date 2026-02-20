from django.contrib import admin
from .models import PatientRecord


@admin.register(PatientRecord)
class PatientRecordAdmin(admin.ModelAdmin):
    list_display = ('age', 'sex', 'smoker', 'bmi', 'predicted_bill', 'created_at')