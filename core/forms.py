from datetime import date
from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User

from .models import (
    Appointment,
    ContactMessage,
    DoctorProfile,
    DoctorReview,
    PatientProfile,
    Specialty,
)


TIME_SLOTS = [
    ("09:00 AM", "09:00 AM"),
    ("09:30 AM", "09:30 AM"),
    ("10:00 AM", "10:00 AM"),
    ("10:30 AM", "10:30 AM"),
    ("11:00 AM", "11:00 AM"),
    ("11:30 AM", "11:30 AM"),
    ("02:00 PM", "02:00 PM"),
    ("02:30 PM", "02:30 PM"),
    ("04:00 PM", "04:00 PM"),
    ("04:30 PM", "04:30 PM"),
    ("05:00 PM", "05:00 PM"),
]


class SignUpForm(UserCreationForm):
    ROLE_CHOICES = [
        ("patient", "Patient (Book Appointments)"),
        ("doctor", "Doctor (Manage Clinic & Queue)"),
    ]

    first_name = forms.CharField(max_length=80, required=True)
    last_name = forms.CharField(max_length=80, required=True)
    email = forms.EmailField(required=True)
    role = forms.ChoiceField(choices=ROLE_CHOICES, initial="patient", widget=forms.RadioSelect)
    specialty = forms.ModelChoiceField(queryset=Specialty.objects.all(), required=False)
    city = forms.CharField(max_length=120, required=False, initial="New York")
    phone = forms.CharField(max_length=30, required=False)

    class Meta:
        model = User
        fields = ("username", "first_name", "last_name", "email", "password1", "password2")

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for name, field in self.fields.items():
            if name != "role":
                field.widget.attrs["class"] = "form-control"
        self.fields["specialty"].widget.attrs["class"] = "form-select"


class AppointmentBookingForm(forms.ModelForm):
    time_slot = forms.ChoiceField(choices=TIME_SLOTS, initial="10:00 AM")

    class Meta:
        model = Appointment
        fields = ("appointment_date", "time_slot", "visit_type", "reason")
        widgets = {
            "appointment_date": forms.DateInput(attrs={"type": "date", "class": "form-control"}),
            "visit_type": forms.Select(attrs={"class": "form-select"}),
            "reason": forms.Textarea(
                attrs={
                    "class": "form-control",
                    "rows": 3,
                    "placeholder": "Describe your symptoms or reason for consultation...",
                }
            ),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["appointment_date"].widget.attrs["min"] = date.today().isoformat()
        self.fields["time_slot"].widget.attrs["class"] = "form-select"

    def clean_appointment_date(self):
        chosen = self.cleaned_data["appointment_date"]
        if chosen < date.today():
            raise forms.ValidationError("Please choose today or a future date.")
        return chosen


class DoctorReviewForm(forms.ModelForm):
    class Meta:
        model = DoctorReview
        fields = ("rating", "title", "comment")
        widgets = {
            "rating": forms.Select(
                choices=[(5, "5 Stars - Excellent"), (4, "4 Stars - Very Good"), (3, "3 Stars - Good"), (2, "2 Stars - Fair"), (1, "1 Star - Poor")],
                attrs={"class": "form-select"},
            ),
            "title": forms.TextInput(attrs={"class": "form-control", "placeholder": "Summary of your visit"}),
            "comment": forms.Textarea(attrs={"class": "form-control", "rows": 3, "placeholder": "Share your experience with the doctor..."}),
        }


class PatientProfileForm(forms.ModelForm):
    class Meta:
        model = PatientProfile
        fields = ("phone", "blood_group", "age", "city", "address")
        widgets = {
            "phone": forms.TextInput(attrs={"class": "form-control"}),
            "blood_group": forms.Select(attrs={"class": "form-select"}),
            "age": forms.NumberInput(attrs={"class": "form-control", "min": 1, "max": 120}),
            "city": forms.TextInput(attrs={"class": "form-control"}),
            "address": forms.TextInput(attrs={"class": "form-control"}),
        }


class DoctorProfileForm(forms.ModelForm):
    class Meta:
        model = DoctorProfile
        fields = (
            "qualification",
            "clinic_name",
            "clinic_address",
            "city",
            "consultation_fee",
            "available_days",
            "available_hours",
            "is_available",
            "services",
            "bio",
        )
        widgets = {
            "qualification": forms.TextInput(attrs={"class": "form-control"}),
            "clinic_name": forms.TextInput(attrs={"class": "form-control"}),
            "clinic_address": forms.TextInput(attrs={"class": "form-control"}),
            "city": forms.TextInput(attrs={"class": "form-control"}),
            "consultation_fee": forms.NumberInput(attrs={"class": "form-control", "step": "1.00"}),
            "available_days": forms.TextInput(attrs={"class": "form-control"}),
            "available_hours": forms.TextInput(attrs={"class": "form-control"}),
            "is_available": forms.CheckboxInput(attrs={"class": "form-check-input"}),
            "services": forms.TextInput(attrs={"class": "form-control"}),
            "bio": forms.Textarea(attrs={"class": "form-control", "rows": 3}),
        }


class ContactForm(forms.ModelForm):
    class Meta:
        model = ContactMessage
        fields = ("name", "email", "phone", "subject", "message")
        widgets = {
            "name": forms.TextInput(attrs={"class": "form-control", "placeholder": "Your Full Name"}),
            "email": forms.EmailInput(attrs={"class": "form-control", "placeholder": "you@example.com"}),
            "phone": forms.TextInput(attrs={"class": "form-control", "placeholder": "+1 315 369 5943"}),
            "subject": forms.TextInput(attrs={"class": "form-control", "placeholder": "How can we help?"}),
            "message": forms.Textarea(attrs={"class": "form-control", "rows": 4, "placeholder": "Write your message..."}),
        }
