from django.contrib import messages
from django.contrib.auth import authenticate, login, logout, get_user_model
from django.http import HttpResponse
from django.shortcuts import redirect, render

from .forms import LoginForm, PatientSignupForm, DoctorSignupForm, PasswordResetForm
from core.models import Config
from patients.models import PatientProfile
from doctors.models import DoctorProfile



def login_view(request):

    if request.user.is_authenticated:
        return redirect("/")

    if request.method == "POST":
        form = LoginForm(request.POST, request=request)
        if form.is_valid():
            user = form.get_user()
            login(request, user)

            if user.role == "ADMIN":
                return redirect("/admin/")
            else:

                return redirect('core:home')

    else:
        form = LoginForm(request=request)

    return render(request, "accounts/login.html", {"form": form})


def logout_view(request):
    logout(request)
    return redirect("accounts:login")


def patient_signup(request):

    config = Config.load() if hasattr(Config, "load") else Config.objects.first()
    if config and not config.allow_patient_signup:
        messages.error(request, "Patient registration is closed.")
        return redirect("accounts:login")

    if request.method == "POST":
        form = PatientSignupForm(request.POST)
        if form.is_valid():
            User = get_user_model()
            user = User(
                phone=form.cleaned_data["phone"],
                email=form.cleaned_data["email"],
                first_name=form.cleaned_data["first_name"],
                last_name=form.cleaned_data["last_name"],
                gender=form.cleaned_data.get("gender") or "",
                birth=form.cleaned_data.get("birth"),
                address=form.cleaned_data.get("address") or "",
                role="PATIENT",
                is_active=True,
            )
            user.set_password(form.cleaned_data["password1"])
            user.save()

            PatientProfile.objects.create(user=user)

            messages.success(
                request, "Your registration was successful. Please log in."
            )
            return redirect("accounts:login")

    else:
        form = PatientSignupForm()

    return render(
        request,
        "accounts/signup.html",
        {"form": form, "signup_type": "patient"},
    )


def doctor_signup(request):

    config = Config.load() if hasattr(Config, "load") else Config.objects.first()
    if config and not config.allow_doctor_signup:
        messages.error(request, "Doctor registration is closed.")
        return redirect("accounts:login")

    if request.method == "POST":
        form = DoctorSignupForm(request.POST)
        if form.is_valid():
            User = get_user_model()
            user = User(
                phone=form.cleaned_data["phone"],
                email=form.cleaned_data["email"],
                first_name=form.cleaned_data["first_name"],
                last_name=form.cleaned_data["last_name"],
                gender=form.cleaned_data.get("gender") or "",
                birth=form.cleaned_data.get("birth"),
                address=form.cleaned_data.get("address") or "",
                role="DOCTOR",
                is_active=False,
            )
            user.set_password(form.cleaned_data["password1"])
            user.save()

            DoctorProfile.objects.create(
                user=user,
                specialities=form.cleaned_data["specialities"],
                university=form.cleaned_data["university"],
                medical_number=form.cleaned_data["medical_number"],
                reserve_number_limit=form.cleaned_data["reserve_number_limit"],
            )

            messages.success(
                request,
                "Your registration was successful. Please wait for admin approval.",
            )
            return redirect("accounts:login")
    else:
        form = DoctorSignupForm()

    return render(
        request,
        "accounts/signup.html",
        {"form": form, "signup_type": "doctor"},
    )


def password_reset(request):
    if request.method == "POST":
        form = PasswordResetForm(request.POST)
        if form.is_valid():
            identifier = form.cleaned_data["identifier"]
            new_password = form.cleaned_data["new_password"]
            User = get_user_model()

            user = (
                User.objects.filter(phone=identifier).first()
                or User.objects.filter(email__iexact=identifier).first()
            )
            if user:
                user.set_password(new_password)
                user.save()
                messages.success(request, "Password has been changed successfully.")
                return redirect("accounts:login")
    else:
        form = PasswordResetForm()

    return render(request, "accounts/password_reset.html", {"form": form})
