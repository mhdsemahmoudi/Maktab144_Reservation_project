# Create your views here.
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db import IntegrityError
from django.http import JsonResponse, HttpResponse
from django.shortcuts import render, get_object_or_404, redirect
from django.utils import timezone

from accounts.models import CustomUser
from doctors.models import DoctorProfile
from patients.models import PatientProfile
from .forms import DoctorSlotForm, PublicReserveRequestForm
from .models import Reservation


def get_doctor(request):
    user = request.user
    if not user.is_authenticated:
        print('auth error')
        return None

    if  user.role != CustomUser.Role.DOCTOR:
        
        return None

    return DoctorProfile.objects.filter(user=user).first()


def count_doctor_resevations(doctor, date_time):
    counts = Reservation.objects.filter(doctor=doctor, date_time__year=date_time.year,
                                        date_time__month=date_time.month).count()
    return counts


@login_required
def doctor_slot_create(request):
    template_name = "reservations/doctor_slot_form.html"

    doctor = get_doctor(request)

    print('doctor:', doctor)

    if doctor is None:
        messages.error(request, 'You are not a doctor.')
        return redirect('core:home')

    if request.method == "POST":

        form = DoctorSlotForm(request.POST)

        if form.is_valid():

            print('form is valid')

            date_time = form.cleaned_data['date_time']

            current_count = count_doctor_resevations(
                doctor, date_time
            )

            monthly_limit = getattr(
                doctor, 'reserve_number_limit', 26
            )
            print('LIMIT DEBUG:', monthly_limit, current_count, getattr(doctor, '__dict__', None))

            if date_time <= timezone.now():

                form.add_error(
                    'date_time',
                    'date and time must be in future'
                )

                print('date error....')

            elif current_count >= monthly_limit:

                form.add_error(
                    'date_time',
                    f'monthly reservation requests reached, '
                    f'your monthly limit: {monthly_limit} | '
                    f'your reservations: {current_count}'
                )

                print('limit error')



            else:

                try:

                    print('try test')

                    reservation = Reservation.objects.create(
                        doctor=doctor,
                        patient=None,
                        date_time=date_time,
                        status=Reservation.Status.FREE
                    )

                    print('reservation created successfully')
                    print('reservation id:', reservation.id)
                    print('doctor id:', reservation.doctor_id)
                    print('patient id:', reservation.patient_id)

                    return HttpResponse('free time added....')

                except IntegrityError as e:

                    print('DATABASE ERROR:', e)

                    form.add_error(
                        'date_time',
                        'Could not create reservation.'
                    )

        else:
            print('FORM ERROR:', form.errors)

    else:

        form = DoctorSlotForm()

    return render(request, template_name, {'form': form})


# @login_required
# def doctor_slot_create(request):
#     template_name = "reservations/doctor_slot_form.html"
#     doctor = get_doctor(request)
#
#     if request.method == "POST":
#         form = DoctorSlotForm(request.POST)
#         if form.is_valid():
#             date_time = form.cleaned_data['date_time']
#             current_count = count_doctor_resevations(doctor, date_time)
#             monthly_limit = getattr(doctor, 'reservation_number_limit', 26)
#             print('form is valid')
#
#             if date_time <= timezone.now():
#                 form.add_error('date_time', 'date and time must be in future')
#                 print('date error....')
#
#             elif current_count >= monthly_limit:
#                 form.add_error('date_time', f'monthly reservation requests reached, '
#                                             f'your monthly limit: {monthly_limit} | '
#                                             f'your reservations: {current_count}')
#
#                 print('limit error')
#
#             else:
#
#                 try:
#                     print('try test')
#
#                     Reservation.objects.create(doctor=doctor, patient=None, date_time=date_time,status=Reservation.Status.FREE)
#                     print('befor response')
#                     return  HttpResponse('free time added....')
#
#                 except IntegrityError:
#                     print('exept test')
#                     form.add_error(
#                         'date_time',
#                         'same reservation already added.....'
#                     )
#
#
#     else:
#         form = DoctorSlotForm()
#
#     return render(request, template_name, {'form': form})


#
# class DoctorSlotCreateView(View):
#     template_name = "reservations/doctor_slot_form.html"
#
#     def resolve_doctor(self, request, **kwargs):
#         doctor =...
#
#
#
#     def get(self, request):
#
#         # if get_doctor(request) is None:
#         #     return HttpResponseForbidden("doctors just are able to add free time....")
#
#         form = DoctorSlotForm()
#         return render(request, self.template_name, {'form': form})
#
#     def post(self, request,**kwargs):
#         # doctor = get_doctor(request)
#         doctor = self.resolve_doctor(request, **kwargs)
#
#
#         if doctor is None:
#             return HttpResponseForbidden("doctors just are able to add free time....")
#
#
#
#         form = DoctorSlotForm(request.POST)
#
#         if form.is_valid():
#             date_time = form.cleaned_data['date_time']
#             current_count = count_doctor_resevations(doctor, date_time)
#             monthly_limit = getattr(doctor, 'reserve_number_limit', 26)
#
#             if date_time <= timezone.now():
#                 form.add_error('date_time', 'date and time must be in future')
#
#
#             elif current_count >=monthly_limit:
#                 form.add_error('date_time',f'monthly reservation requests reached, your monthly limit:{monthly_limit} | your reservations: {current_count}')
#                 return  render(request,self.template_name,{'form':form})
#
#             else:
#                 try:
#
#                     Reservation.objects.create(
#                         doctor=doctor,
#                         patient=None,
#                         date_time=date_time,
#                         status=Reservation.Status.FREE
#                     )
#
#                     return HttpResponse('FREE time added....')
#                 except IntegrityError:
#                     form.add_error('date_time','same reservation already added.....')
#
#
#             return render(request, self.template_name, {"form": form})



def get_free_slots(doctor):
    return Reservation.objects.filter(
        doctor=doctor,
        status=Reservation.Status.FREE,
        patient__isnull=True,
        date_time__gt=timezone.now(),
    ).order_by("date_time")


# def doctor_free_times(request, doctor_id):
#     doctor = get_object_or_404(DoctorProfile, id=doctor_id)
#     free_times = list(Reservation.objects.filter(doctor=doctor, status=Reservation.Status.FREE, patient__isnull=True,
#                                                  date_time__gt=timezone.now()).order_by('date_time').values_list('id',
#                                                                                                                  'date_time'))
#
#     data = {'slots': free_times}
#     return JsonResponse(data)



def doctor_free_times(request, doctor_id):
    doctor = get_object_or_404(DoctorProfile, id=doctor_id)
    slots = list(get_free_slots(doctor).values("id", "date_time"))
    return JsonResponse({"doctor_id": doctor.id, "slots": slots})



#
# class DevDoctorSlotCreateView(DoctorSlotCreateView):
#     def dispatch(self, request, *args, **kwargs):
#         if not settings.DEBUG or not (
#                 request.user.is_active and request.user.is_staff
#         ):
#             raise PermissionDenied
#
#         return super().dispatch(request, *args, **kwargs)
#
#     def get(self, request, doctor_id):
#         self.resolve_doctor(request, doctor_id=doctor_id)
#         return super().get(request)
#
#     def resolve_doctor(self, request, *, doctor_id):
#         return get_object_or_404(DoctorProfile, pk=doctor_id)
#

@login_required
def reserve_slot(request, reservation_id):
    if request.method == 'POST':
        try:
            patient_profile = request.user.patient_profile
        except PatientProfile.DoesNotExist:
            messages.error(request, 'your not a patient.....')

            return redirect('core:home')
        reservation = get_object_or_404(Reservation, id=reservation_id)

        if reservation.status != Reservation.Status.FREE or reservation.patient is not None:
            messages.error(request, 'this time is already reserved!!')
            return redirect('doctors:doctor-detail', pk=reservation.doctor.id)

        if reservation.date_time <= timezone.now():
            messages.error(request, 'time of reservation is past')
            return redirect('doctors:doctor-detail', pk=reservation.doctor.id)

        reservation.patient = patient_profile
        reservation.status = Reservation.Status.PENDING
        reservation.save()

        messages.success(request, 'reservation request sent, wait till doctor accept or reject.....')

        # return redirect('my_reservations')

    return redirect('core:home')


@login_required
def test_reserve_page(request):
    """صفحه تستی برای نمایش وقت‌های آزاد"""
    free_reservations = Reservation.objects.filter(
        status=Reservation.Status.FREE,
        patient__isnull=True,
        date_time__gt=timezone.now()
    ).order_by('date_time')

    return render(request, 'reservations/test_reserve.html', {
        'reservations': free_reservations
    })


def get_patient(request):
    p_user = request.user

    if not p_user.is_authenticated:
        return None

    if not p_user.is_active or p_user.role != CustomUser.Role.PATIENT:
        return None

    return PatientProfile.objects.filter(user=p_user).first()


@login_required
def public_reserve_request(request):
    template = 'reservations/publicreserve.html'

    patient = get_patient(request)
    if patient is None:
        messages.error(request, 'your not a patient!!!')
        return redirect('core:home')

    if request.method == 'POST':
        form = PublicReserveRequestForm(request.POST)

        if form.is_valid():
            specialty = form.cleaned_data['specialty']
            date_time = form.cleaned_data['date_time']

            if date_time <= timezone.now():
                form.add_error(
                    'date_time',
                    'date and time must be in future'
                )
            else:

                try:

                    Reservation.objects.create(

                        doctor=None,
                        patient=patient,
                        date_time=date_time,
                        status=Reservation.Status.PENDING,
                        specialty=specialty

                    )
                    messages.success(request, 'public  reservation request sent.')
                    # return  redirect('my_reservations')
                except IntegrityError:
                    form.add_error('date_time', 'Could not create reservation.')


    else:
        form = PublicReserveRequestForm()

    return render(request, template, {'form': form})


def patient_reservations(request, patient_id):
    pass
