# from django.urls import path
#
# from .views import (
#     DoctorDetailView,
#     DoctorListView,
#     DoctorOwnProfileDetailView,
#     MedicalSpecialtyListView,
# )
#
# app_name = "doctors"
#
# urlpatterns = [
#     path("", DoctorListView.as_view(), name="doctor-list"),
#     path("specialties/", MedicalSpecialtyListView.as_view(), name="specialty-list"),
#     path(
#         "specialties/<int:specialty_id>/",
#         DoctorListView.as_view(),
#         name="doctors-by-specialty",
#     ),
#     path("me/", DoctorOwnProfileDetailView.as_view(), name="doctor-own-profile"),
#     path("<int:pk>/", DoctorDetailView.as_view(), name="doctor-detail"),
# ]

from django.urls import path

from . import views

app_name = "doctors"

urlpatterns = [
    path("", views.doctor_list, name="doctor-list"),
    path("specialties/", views.medical_specialty_list, name="specialty-list"),
    path(
        "specialties/<int:specialty_id>/",
        views.doctor_list,
        name="doctors-by-specialty",
    ),
    path("me/", views.doctor_own_profile, name="doctor-own-profile"),
    path("<int:pk>/", views.doctor_detail, name="doctor-detail"),
]
