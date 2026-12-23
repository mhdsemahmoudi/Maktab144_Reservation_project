from django.db import models

import patients.models
from doctors.models import DoctorProfile
from patients.models import PatientProfile

# Create your models here.


class Reservation(models.Model):
    class Status(models.TextChoices):
        FREE = "FR", "FREE"
        PENDING = "PD", "Pending"
        APPROVED = "AP", "Approved"
        REJECTED = "RJ", "Rejected"
        CANCELED = "CL", "Canceled"
        COMPLETED = "CP", "Completed"
        CHANGED = "CH", "CHANGED"

    status = models.CharField(
        max_length=10, choices=Status.choices, default=Status.FREE
    )
    patient = models.ForeignKey(
        PatientProfile,
        null=True,
        on_delete=models.CASCADE,
        related_name="reservation_requests",
    )
    doctor = models.ForeignKey(
        DoctorProfile, on_delete=models.CASCADE, related_name="reservation_requests"
    )
    requested_date = models.DateField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    date_time = models.DateTimeField()
    rejection_reason = models.CharField(max_length=200, blank=True, null=True)
    review = models.ForeignKey(
        "Review", default=None, null=True, blank=True, on_delete=models.SET_NULL
    )

    @property
    def is_urgent(self):
        from django.utils import timezone

        delta = self.requested_date - timezone.now().date()
        return delta.days <= 2


class Review(models.Model):
    class Rating(models.IntegerChoices):
        ONE = 1, "ONE"
        TWO = 2, "TWO"
        THREE = 3, "THREE"
        FOUR = 4, "FOUR"
        FIVE = 5, "FIVE"

    rating = models.PositiveSmallIntegerField(
        choices=Rating.choices, default=Rating.FIVE
    )
    description = models.TextField()
