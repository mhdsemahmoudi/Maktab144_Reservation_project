from django.views.generic import TemplateView


from django.conf import settings
from django.urls import path

from .views import doctor_slot_create,doctor_free_times,reserve_slot,test_reserve_page,public_reserve_request

if settings.DEBUG:
    urlpatterns = [
        path(
            "doctors/slots/add/",
            doctor_slot_create,
            name="dev_doctor_slot_add",

        ),
        path('doctors/<int:doctor_id>/free-times',doctor_free_times),

        path('reserve/<int:reservation_id>/',reserve_slot,name = 'reserve_slot'),
        path('test-reserve/', test_reserve_page, name='test_reserve_page'),
        path("reserve/request/", public_reserve_request, name="public_reserve_request"),


    ]
