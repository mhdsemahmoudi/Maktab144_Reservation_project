from django.shortcuts import render
from doctors.models import MedicalSpecialties, DoctorProfile
from reservations.models import Reservation
from django.db.models import Q



def home(request):
    q = request.GET.get("q")
    search_specialties = MedicalSpecialties.objects.filter(
        title__icontains = q)if q else MedicalSpecialties.objects.none()
    
    search_doctors = DoctorProfile.objects.filter(
        Q(user__first_name__icontains = q) | Q (user__last_name__icontains = q)
        ) if q else DoctorProfile.objects.none()

    doctors_count = DoctorProfile.objects.count()

    specialties_count = MedicalSpecialties.objects.count()

    reservations_count = Reservation.objects.filter(
        status=Reservation.Status.APPROVED).count()

    specialties = MedicalSpecialties.objects.all()[:10]

    doctors = DoctorProfile.objects.all()[:10]

    return render(
        request,
        "core/home.html",
        {
            "search_specialties": search_specialties,
            "search_doctors": search_doctors,
            "doctors_count": doctors_count,
            "specialties_count": specialties_count,
            "reservations_count": reservations_count,
            "specialties": specialties,
            "doctors": doctors,
        }
    )



def search(request):
    q = request.GET.get("q")
    specialties = MedicalSpecialties.objects.filter(
        title__icontains = q)if q else MedicalSpecialties.objects.none()
    
    doctors = DoctorProfile.objects.filter(
        Q(user__first_name__icontains = q) | Q (user__last_name__icontains = q)
        ) if q else DoctorProfile.objects.none()
    
    return render(
        request,
        "core/home.html",
        {"doctors":doctors , "specialties":specialties}
    )



def count_doctors(request):
    doctors = DoctorProfile.objects.count()
    return render(
        request,
        "core/home.html",
        {"doctors":doctors}
    )


def count_specialties(request):
    specialties = MedicalSpecialties.objects.count()
    return render(
        request,
        "core/home.html",
        {"specialties":specialties}
    )



def count_successful_reservations(request):
    reservations = Reservation.objects.filter(status=Reservation.Status.APPROVED).count()
    return render(
        request,
        "core/home.html",
        {"reservations": reservations}
    )



def list_specialties(request):
    specialties = MedicalSpecialties.objects.all()[:10]
    return render(
        request,
        "core/home.html",
        {"specialties":specialties}
    )



def list_doctors(request):
    doctors = DoctorProfile.objects.all()[:10]
    return render(
        request,
        "core/home.html",
        {"doctors":doctors}
    )