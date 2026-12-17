from django.contrib import admin
from .models import Reservation, Review


@admin.register(Reservation)
class ReservationAdmin(admin.ModelAdmin):
    list_display = ('id', 'patient', 'doctor', 'date_time', 'status', 'requested_date')
    list_filter = ('status', 'doctor')
    search_fields = ('patient__user__first_name', 'patient__user__last_name', 'doctor__user__first_name')
    raw_id_fields = ('patient', 'doctor', 'review')  


@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = ('id', 'rating', 'description')