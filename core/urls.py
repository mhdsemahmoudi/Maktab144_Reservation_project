from django.urls import path
from . import views

app_name = "core"

urlpatterns = [
    path("home", views.home, name="home"),
    
    path("home/search/", views.search, name="search"),
    path("home/count-doctors/", views.count_doctors, name="count_doctors"),
    path("home/count-specialties/", views.count_specialties, name="count_specialties"),
    path("home/count-reservations/", views.count_successful_reservations, name="count_reservations"),
    path("home/specialties/", views.list_specialties, name="list_specialties"),
    path("home/doctors/", views.list_doctors, name="list_doctors"),
    path("about/", views.about, name="about"),
    path("contact/", views.contact, name="contact"),

]