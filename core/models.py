from django.db import models


class Config(models.Model):
    allow_patient_signup = models.BooleanField(default=True)
    allow_doctor_signup = models.BooleanField(default=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Config"
        verbose_name_plural = "Configs"

    def save(self, *args, **kwargs):
        self.pk = 1  
        super().save(*args, **kwargs)

    @classmethod
    def load(cls):
        obj, created = cls.objects.get_or_create(pk=1)
        return obj

    def __str__(self):
        return "Site Configuration"