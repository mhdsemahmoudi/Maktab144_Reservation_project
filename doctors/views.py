
from django.shortcuts import render, get_object_or_404
from django.db.models import Q
from django.core.paginator import Paginator

from .models import DoctorProfile, MedicalSpecialties


def doctor_list(request):
    doctors = DoctorProfile.objects.select_related(
        "user", "specialities"
    ).all()

    
    search = request.GET.get("search", "").strip()

    if search:
        doctors = doctors.filter(
            Q(user__first_name__icontains=search)
            | Q(user__last_name__icontains=search)
            | Q(medical_number__icontains=search)
        )

    
    specialty_id = request.GET.get("specialty", "").strip()

    if specialty_id:
        doctors = doctors.filter(
            specialities_id=specialty_id
        )

    
    ordering = request.GET.get("ordering", "name")

    ordering_options = {
        "name": "user__first_name",
        "-name": "-user__first_name",
        "specialty": "specialities__title",
        "-specialty": "-specialities__title",
    }

    doctors = doctors.order_by(
        ordering_options.get(ordering, "user__first_name")
    )

    
    paginator = Paginator(doctors, 10)
    page_number = request.GET.get("page")
    page_obj = paginator.get_page(page_number)

    specialties = MedicalSpecialties.objects.all()

    context = {
        "page_obj": page_obj,
        "doctors": page_obj,
        "specialties": specialties,
        "search": search,
        "selected_specialty": specialty_id,
        "ordering": ordering,
    }

    return render(request, "doctors/doctor_list.html", context)


def doctor_detail(request, pk):
    doctor = get_object_or_404(
        DoctorProfile.objects.select_related(
            "user", "specialities"
        ),
        pk=pk,
    )

    return render(
        request,
        "doctors/doctor_detail.html",
        {"doctor": doctor},
    )


def specialty_list(request):
    specialties = MedicalSpecialties.objects.filter(
        parent__isnull=True
    )

    return render(
        request,
        "doctors/specialty_list.html",
        {"specialties": specialties},
    )