from django.urls import path
from views import doctor_detail, doctor_list, specialty_list

app_name="doctors"

urlpatterns=[
    path("",doctor_list, name="doctor_list"),
    path("<int:pk>/", doctor_detail, name="doctor_detail"),
    path("specialties/", specialty_list, name="specialty_list"),
]

