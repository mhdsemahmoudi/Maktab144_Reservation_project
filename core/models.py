from django.db import models

# Create your models here.

class Config(models.Model):
    allow_patient_signup = models.BooleanField(default=True)
    allow_doctor_signup = models.BooleanField(default=True)
    updated_at = models.DateTimeField(auto_now=True)
