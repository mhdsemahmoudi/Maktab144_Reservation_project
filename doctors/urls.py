from django.urls import path

from .views import (
    DoctorDetailView,
    DoctorListView,
    DoctorOwnProfileDetailView,
    MedicalSpecialtyListView,
)

app_name = "doctors"

urlpatterns = [
    path("", DoctorListView.as_view(), name="doctor-list"),
    path("specialties/", MedicalSpecialtyListView.as_view(), name="specialty-list"),
    path(
        "specialties/<int:specialty_id>/",
        DoctorListView.as_view(),
        name="doctors-by-specialty",
    ),
    path("me/", DoctorOwnProfileDetailView.as_view(), name="doctor-own-profile"),
    path("<int:pk>/", DoctorDetailView.as_view(), name="doctor-detail"),
]
