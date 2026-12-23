from django.urls import path
from .views import (
    login_view,
    logout_view,
    patient_signup,
    doctor_signup,
    password_reset
)

app_name = "accounts"

urlpatterns = [
    path("login/", login_view, name="login"),
    path("logout/", logout_view, name="logout"),
    path("signup/patient/", patient_signup, name="patient_signup"),
    path("signup/doctor/", doctor_signup, name="doctor_signup"),
    path("password-reset/", password_reset, name="password_reset"),
]
