from django.db import models
from datetime import date
from accounts.models import CustomUser
from django.utils import timezone


def current_year():
    return timezone.now().year


class MedicalSpecialties(models.Model):
    title = models.CharField(max_length=50)
    title_key = models.CharField(max_length=50, unique=True, editable=False)

    parent = models.ForeignKey(
        "self", blank=True, null=True, related_name="children", on_delete=models.CASCADE
    )

    def save(self, *args, **kwargs):
        text = self.title.replace("ي", "ی").replace("ك", "ک")
        self.title_key = "".join(char for char in text if char.isalpha()).casefold()
        super().save(*args, **kwargs)

    def __str__(self):
        return self.title

    class Meta:
        ordering = ["-title"]


class DoctorProfile(models.Model):
    user = models.OneToOneField(
        CustomUser, on_delete=models.CASCADE, related_name="doctor_profile"
    )
    specialities = models.ForeignKey(
        MedicalSpecialties, on_delete=models.PROTECT, related_name="doctors"
    )
    medical_number = models.CharField(max_length=10, unique=True)
    university = models.CharField(max_length=100)
    reserve_number_limit = models.PositiveIntegerField(default=0)

    def __str__(self):
        return (
            f"Dr.{self.user.first_name} {self.user.last_name} - {self.medical_number} "
        )

    class Meta:
        ordering = ["-medical_number"]


class CapacityRequest(models.Model):
    class Status(models.TextChoices):
        ACCEPT = "ACCEPT", "Accept"
        PENDING = "PENDING", "Pending"
        REJECTED = "REJECTED", "Rejected"

    class Month(models.IntegerChoices):
        JANUARY = 1, "January"
        FEBRUARY = 2, "February"
        MARCH = 3, "March"
        APRIL = 4, "April"
        MAY = 5, "May"
        JUNE = 6, "June"
        JULY = 7, "July"
        AUGUST = 8, "August"
        SEPTEMBER = 9, "September"
        OCTOBER = 10, "October"
        NOVEMBER = 11, "November"
        DECEMBER = 12, "December"

    doctor = models.ForeignKey(
        DoctorProfile, on_delete=models.CASCADE, related_name="capacity_requests"
    )
    requested_capacity = models.PositiveIntegerField()
    reason = models.TextField(blank=True)
    admin_note = models.TextField(blank=True)
    status = models.CharField(
        max_length=10, choices=Status.choices, default=Status.PENDING
    )
    year = models.IntegerField(default=current_year)
    month = models.PositiveSmallIntegerField(choices=Month.choices)
