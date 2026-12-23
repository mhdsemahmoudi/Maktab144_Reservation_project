from django.contrib.auth.mixins import LoginRequiredMixin
from django.shortcuts import get_object_or_404
from django.views.generic import DetailView, ListView

from .models import DoctorProfile, MedicalSpecialties


class MedicalSpecialtyListView(ListView):
    model = MedicalSpecialties
    template_name = "doctors/specialty_list.html"
    context_object_name = "specialties"

    def get_queryset(self):
        queryset = super().get_queryset()
        self.search_query = self.request.GET.get("q", "").strip()
        self.kind = self.request.GET.get("kind", "")

        if self.search_query:
            queryset = queryset.filter(title__icontains=self.search_query)

        if self.kind == "parent":
            queryset = queryset.filter(parent__isnull=True)
        elif self.kind == "child":
            queryset = queryset.filter(parent__isnull=False)

        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["search_query"] = self.search_query
        context["kind"] = self.kind
        return context


class DoctorListView(ListView):
    model = DoctorProfile
    template_name = "doctors/doctor_list.html"
    context_object_name = "doctors"

    def get_queryset(self):
        queryset = DoctorProfile.objects.filter(
            user__is_active=True
        ).select_related("user", "specialities")

        self.specialty = None
        specialty_id = self.kwargs.get("specialty_id")

        if specialty_id is not None:
            self.specialty = get_object_or_404(
                MedicalSpecialties, pk=specialty_id
            )
            queryset = queryset.filter(specialities=self.specialty)

        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["specialty"] = self.specialty
        return context


class DoctorDetailView(DetailView):
    queryset = DoctorProfile.objects.filter(
        user__is_active=True
    ).select_related("user", "specialities")
    template_name = "doctors/doctor_detail.html"
    context_object_name = "doctor"


class DoctorOwnProfileDetailView(LoginRequiredMixin, DetailView):
    login_url = "login"
    template_name = "doctors/doctor_own_profile.html"
    context_object_name = "doctor"

    def get_object(self, queryset=None):
        return get_object_or_404(DoctorProfile, user=self.request.user)
