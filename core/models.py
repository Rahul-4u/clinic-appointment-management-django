from django.contrib.auth.models import User
from django.core.validators import MaxValueValidator, MinValueValidator
from django.db import models
from django.db.models import Avg


class Specialty(models.Model):
    name = models.CharField(max_length=120, unique=True)
    slug = models.SlugField(max_length=140, unique=True, blank=True)
    icon_class = models.CharField(max_length=80, default="bi bi-heart-pulse")
    description = models.TextField(blank=True)

    class Meta:
        verbose_name_plural = "Specialties"
        ordering = ["name"]

    def __str__(self):
        return self.name


class DoctorProfile(models.Model):
    GENDER_CHOICES = [
        ("Male", "Male"),
        ("Female", "Female"),
    ]

    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name="doctor_profile")
    specialty = models.ForeignKey(Specialty, on_delete=models.SET_NULL, null=True, related_name="doctors")
    qualification = models.CharField(max_length=200, default="MBBS, MD")
    clinic_name = models.CharField(max_length=200, default="Doccure Medical Center")
    clinic_address = models.CharField(max_length=255, default="2286 Sundown Lane, Austin, TX")
    city = models.CharField(max_length=120, default="New York")
    gender = models.CharField(max_length=10, choices=GENDER_CHOICES, default="Male")
    experience_years = models.PositiveIntegerField(default=8)
    consultation_fee = models.DecimalField(max_digits=8, decimal_places=2, default=150.00)
    is_available = models.BooleanField(default=True)
    is_featured = models.BooleanField(default=True)
    bio = models.TextField(blank=True)
    services = models.CharField(
        max_length=350,
        default="General Consultation, Health Checkup, Follow-up Care, Telemedicine",
        help_text="Comma-separated list of services",
    )
    available_days = models.CharField(max_length=150, default="Mon - Sat")
    available_hours = models.CharField(max_length=120, default="09:00 AM - 05:00 PM")
    avatar_static = models.CharField(max_length=120, default="images/doctor-1.svg")

    class Meta:
        ordering = ["-is_featured", "-experience_years", "id"]

    def __str__(self):
        full_name = self.user.get_full_name() or self.user.username
        return f"Dr. {full_name}"

    @property
    def full_name(self):
        name = self.user.get_full_name() or self.user.username
        return name if name.startswith("Dr.") else f"Dr. {name}"

    @property
    def services_list(self):
        return [s.strip() for s in self.services.split(",") if s.strip()]

    @property
    def average_rating(self):
        avg = self.reviews.aggregate(avg=Avg("rating"))["avg"]
        return round(avg, 1) if avg else 4.8

    @property
    def review_count(self):
        count = self.reviews.count()
        return count if count > 0 else 18


class PatientProfile(models.Model):
    BLOOD_GROUPS = [
        ("A+", "A+"),
        ("A-", "A-"),
        ("B+", "B+"),
        ("B-", "B-"),
        ("AB+", "AB+"),
        ("AB-", "AB-"),
        ("O+", "O+"),
        ("O-", "O-"),
    ]

    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name="patient_profile")
    phone = models.CharField(max_length=30, blank=True)
    blood_group = models.CharField(max_length=5, choices=BLOOD_GROUPS, default="O+")
    age = models.PositiveIntegerField(null=True, blank=True)
    city = models.CharField(max_length=120, default="New York")
    address = models.CharField(max_length=255, blank=True)

    def __str__(self):
        return self.user.get_full_name() or self.user.username


class Appointment(models.Model):
    STATUS_CHOICES = [
        ("Pending", "Pending"),
        ("Confirmed", "Confirmed"),
        ("Completed", "Completed"),
        ("Cancelled", "Cancelled"),
    ]
    VISIT_TYPE_CHOICES = [
        ("Clinic Visit", "Clinic Visit"),
        ("Video Consultation", "Video Consultation"),
    ]

    serial_number = models.PositiveIntegerField(default=1)
    doctor = models.ForeignKey(DoctorProfile, on_delete=models.CASCADE, related_name="appointments")
    patient = models.ForeignKey(User, on_delete=models.CASCADE, related_name="appointments")
    appointment_date = models.DateField()
    time_slot = models.CharField(max_length=40, default="10:00 AM")
    visit_type = models.CharField(max_length=30, choices=VISIT_TYPE_CHOICES, default="Clinic Visit")
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="Pending")
    reason = models.TextField(blank=True)
    doctor_notes = models.TextField(blank=True)
    fee_amount = models.DecimalField(max_digits=8, decimal_places=2, default=150.00)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-appointment_date", "serial_number", "-created_at"]

    def __str__(self):
        return f"#{self.serial_number} - {self.patient.username} with {self.doctor}"


class DoctorReview(models.Model):
    doctor = models.ForeignKey(DoctorProfile, on_delete=models.CASCADE, related_name="reviews")
    patient = models.ForeignKey(User, on_delete=models.CASCADE, related_name="doctor_reviews")
    rating = models.PositiveSmallIntegerField(validators=[MinValueValidator(1), MaxValueValidator(5)], default=5)
    title = models.CharField(max_length=150, default="Great Experience")
    comment = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.rating}★ by {self.patient.username} for {self.doctor}"


class BlogPost(models.Model):
    title = models.CharField(max_length=220)
    slug = models.SlugField(max_length=240, unique=True)
    category = models.CharField(max_length=80, default="Health Tips")
    author_name = models.CharField(max_length=120, default="Dr. Ruby Perrin")
    excerpt = models.TextField()
    content = models.TextField()
    image_static = models.CharField(max_length=120, default="images/blog-1.svg")
    published_at = models.DateField()
    read_minutes = models.PositiveSmallIntegerField(default=4)

    class Meta:
        ordering = ["-published_at"]

    def __str__(self):
        return self.title


class PharmacyProduct(models.Model):
    name = models.CharField(max_length=160)
    category = models.CharField(max_length=80, default="Medicines")
    price = models.DecimalField(max_digits=8, decimal_places=2)
    original_price = models.DecimalField(max_digits=8, decimal_places=2, null=True, blank=True)
    unit_label = models.CharField(max_length=60, default="10 Tablets / Pack")
    description = models.TextField(blank=True)
    in_stock = models.BooleanField(default=True)
    badge = models.CharField(max_length=40, blank=True)
    image_static = models.CharField(max_length=120, default="images/pharmacy-1.svg")

    class Meta:
        ordering = ["id"]

    def __str__(self):
        return self.name


class ContactMessage(models.Model):
    name = models.CharField(max_length=120)
    email = models.EmailField()
    phone = models.CharField(max_length=30, blank=True)
    subject = models.CharField(max_length=160)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.subject} - {self.name}"
