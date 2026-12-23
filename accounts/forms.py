from django import forms
from django.contrib.auth import authenticate, get_user_model
from django.core.exceptions import ValidationError
from phonenumber_field.formfields import PhoneNumberField as PhoneFormField

from doctors.models import MedicalSpecialties, DoctorProfile


class LoginForm(forms.Form):
    phone_or_email = forms.CharField(
        label="Phone or Email",
        widget=forms.TextInput(
            attrs={
                "class": "form-control",
                "placeholder": "e.g. 09121234567 or test@example.com",
            }
        ),
        error_messages={
            "required": "Phone or email is required.",
        },
    )

    password = forms.CharField(
        label="Password",
        widget=forms.PasswordInput(
            attrs={
                "class": "form-control",
                "placeholder": "Password",
            }
        ),
        error_messages={
            "required": "Password is required.",
        },
    )

    def clean_phone_or_email(self):
        value = self.cleaned_data.get("phone_or_email", "").strip()
        if not value:
            raise ValidationError("Phone or email cannot be blank.")

        if "@" in value:
            User = get_user_model()
            if not User.objects.filter(email__iexact=value).exists():
                raise ValidationError("No user found with this email.")
        else:
            digits = value.replace("+", "").replace(" ", "")
            if not digits.isdigit() or len(digits) < 10:
                raise ValidationError("Invalid phone number.")

        return value

    def clean_password(self):
        value = self.cleaned_data.get("password", "")
        if len(value) < 6:
            raise ValidationError("Password must be at least 6 characters.")
        return value

    def clean(self):
        cleaned_data = super().clean()
        phone_or_email = cleaned_data.get("phone_or_email")
        password = cleaned_data.get("password")

        if phone_or_email and password:
            User = get_user_model()

            if "@" in phone_or_email:
                user_obj = User.objects.filter(email__iexact=phone_or_email).first()
                if not user_obj:
                    raise ValidationError("No user found with this email.")
                login_username = str(user_obj.phone)
            else:
                login_username = phone_or_email

            user = authenticate(
                request=self.request,
                username=login_username,
                password=password,
            )

            if user is None:
                raise ValidationError("Invalid phone/email or password.")

            if not user.is_active:
                raise ValidationError(
                    "Your account is not active yet. Please wait for admin approval."
                )

            self.user = user

        return cleaned_data

    def __init__(self, *args, **kwargs):
        self.request = kwargs.pop("request", None)
        super().__init__(*args, **kwargs)

    def get_user(self):
        return getattr(self, "user", None)


class PatientSignupForm(forms.Form):
    phone = PhoneFormField(
        label="Phone Number",
        widget=forms.TextInput(
            attrs={
                "class": "form-control",
                "placeholder": "e.g. 09121234567",
            }
        ),
        error_messages={"required": "Phone number is required."},
    )
    email = forms.EmailField(
        label="Email",
        widget=forms.EmailInput(
            attrs={
                "class": "form-control",
                "placeholder": "you@example.com",
            }
        ),
        error_messages={"required": "Email is required."},
    )
    first_name = forms.CharField(
        label="First Name",
        max_length=150,
        widget=forms.TextInput(attrs={"class": "form-control"}),
        error_messages={"required": "First name is required."},
    )
    last_name = forms.CharField(
        label="Last Name",
        max_length=150,
        widget=forms.TextInput(attrs={"class": "form-control"}),
        error_messages={"required": "Last name is required."},
    )
    gender = forms.ChoiceField(
        label="Gender",
        choices=[("", "Select"), ("M", "Male"), ("F", "Female")],
        required=False,
        widget=forms.Select(attrs={"class": "form-select"}),
    )
    birth = forms.DateField(
        label="Birth Date",
        required=False,
        widget=forms.DateInput(attrs={"class": "form-control", "type": "date"}),
    )
    address = forms.CharField(
        label="Address",
        required=False,
        widget=forms.Textarea(attrs={"class": "form-control", "rows": 2}),
    )
    password1 = forms.CharField(
        label="Password",
        widget=forms.PasswordInput(attrs={"class": "form-control"}),
        error_messages={"required": "Password is required."},
    )
    password2 = forms.CharField(
        label="Confirm Password",
        widget=forms.PasswordInput(attrs={"class": "form-control"}),
        error_messages={"required": "Password confirmation is required."},
    )

    def clean_phone(self):
        phone = self.cleaned_data.get("phone")
        User = get_user_model()
        if User.objects.filter(phone=phone).exists():
            raise ValidationError("This phone number is already registered.")
        return phone

    def clean_email(self):
        email = self.cleaned_data.get("email")
        User = get_user_model()
        if User.objects.filter(email__iexact=email).exists():
            raise ValidationError("This email is already registered.")
        return email

    def clean(self):
        cleaned_data = super().clean()
        p1 = cleaned_data.get("password1")
        p2 = cleaned_data.get("password2")
        if p1 and p2 and p1 != p2:
            raise ValidationError("Passwords do not match.")
        if p1 and len(p1) < 6:
            raise ValidationError("Password must be at least 6 characters.")
        return cleaned_data


class DoctorSignupForm(PatientSignupForm):
    specialities = forms.ModelChoiceField(
        queryset=MedicalSpecialties.objects.all(),
        label="Specialty",
        empty_label="Select",
        widget=forms.Select(attrs={"class": "form-select"}),
        error_messages={"required": "Specialty is required."},
    )
    university = forms.CharField(
        label="University",
        max_length=150,
        widget=forms.TextInput(attrs={"class": "form-control"}),
        error_messages={"required": "University is required."},
    )
    medical_number = forms.CharField(
        label="Medical Number",
        max_length=50,
        widget=forms.TextInput(attrs={"class": "form-control"}),
        error_messages={"required": "Medical number is required."},
    )
    reserve_number_limit = forms.IntegerField(
        label="Monthly Reservation Limit",
        min_value=1,
        widget=forms.NumberInput(attrs={"class": "form-control"}),
        error_messages={"required": "Monthly reservation limit is required."},
    )

    def clean_medical_number(self):
        code = self.cleaned_data.get("medical_number")
        if DoctorProfile.objects.filter(medical_number=code).exists():
            raise ValidationError("This medical number is already registered.")
        return code


class PasswordResetForm(forms.Form):
    identifier = forms.CharField(
        label="Phone or Email",
        widget=forms.TextInput(attrs={"class": "form-control"}),
        error_messages={"required": "Phone or email is required."},
    )
    new_password = forms.CharField(
        label="New Password",
        widget=forms.PasswordInput(attrs={"class": "form-control"}),
        error_messages={"required": "New password is required."},
    )

    def clean_identifier(self):
        value = self.cleaned_data.get("identifier")
        User = get_user_model()
        if (
            not User.objects.filter(phone=value).exists()
            and not User.objects.filter(email__iexact=value).exists()
        ):
            raise ValidationError("No user found with this phone or email.")
        return value
