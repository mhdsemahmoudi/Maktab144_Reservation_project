from django.contrib import admin
from .models import CapacityRequest, DoctorProfile, MedicalSpecialties


@admin.register(MedicalSpecialties)
class MedicalSpecialtiesAdmin(admin.ModelAdmin):
    list_display = ('id', 'title', 'parent')
    search_fields = ('title',)


@admin.register(DoctorProfile)
class DoctorProfileAdmin(admin.ModelAdmin):
    list_display = ('id', 'user', 'specialities', 'medical_number', 'reserve_number_limit')
    search_fields = ('user__first_name', 'user__last_name', 'medical_number')
    list_filter = ('specialities',)


@admin.register(CapacityRequest)
class CapacityRequestAdmin(admin.ModelAdmin):
    list_display = ('id', 'doctor', 'year', 'month', 'requested_capacity', 'status')
    list_filter = ('status', 'year', 'month')