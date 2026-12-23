
from django import forms

from .models import Reservation
from  django.utils import  timezone



# class DoctorSlotForm(forms.ModelForm):
#
#     def __init__(self,*args,**kwargs):
#         super().__init__(*args,**kwargs)
#         now = timezone.now().strftime('%Y-%-%dT%H:%M')
#         self.fields['date_time'].widget.attrs['min'] = now
#
#
#     class Meta:
#         model = Reservation
#         fields = ("date_time",)
#
#         widgets = {
#             "date_time": forms.DateTimeInput(
#                 attrs={"type": "datetime-local"},
#                 format="%Y-%m-%dT%H:%M",
#             ),
#         }

# #======================================
class DoctorSlotForm(forms.ModelForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        now = timezone.now().strftime('%Y-%m-%dT%H:%M')
        self.fields['date_time'].widget.attrs['min'] = now

    class Meta:
        model = Reservation
        fields = ("date_time",)
        widgets = {
            "date_time": forms.DateTimeInput(
                attrs={"type": "datetime-local"},
                format="%Y-%m-%dT%H:%M",
            ),
        }

class PublicReserveRequestForm(forms.ModelForm):

    class Meta:
        model = Reservation
        fields = ("specialty", "date_time")
        widgets = {
            "date_time": forms.DateTimeInput(
                attrs={"type": "datetime-local"},
                format="%Y-%m-%dT%H:%M",
            ),
        }
