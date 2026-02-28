from django.db import models

class SalaryPrediction(models.Model):
    MOE=models.FloatField()
    PS=models.FloatField()
    created_at=models.DateTimeField(auto_now_add=True)