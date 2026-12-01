from django.contrib import admin
from .models import (
    Appointment,
    BlogPost,
    ContactMessage,
    DoctorProfile,
    DoctorReview,
    PatientProfile,
    PharmacyProduct,
    Specialty,
)


@admin.register(Specialty)
class SpecialtyAdmin(admin.ModelAdmin):
    list_display = ("id", "name", "slug", "icon_class")
    search_fields = ("name",)
    prepopulated_fields = {"slug": ("name",)}


@admin.register(DoctorProfile)
class DoctorProfileAdmin(admin.ModelAdmin):
    list_display = ("id", "user", "specialty", "city", "consultation_fee", "is_available", "is_featured")
    list_filter = ("specialty", "city", "is_available", "is_featured")
    search_fields = ("user__username", "user__first_name", "user__last_name", "city", "clinic_name")


@admin.register(PatientProfile)
class PatientProfileAdmin(admin.ModelAdmin):
    list_display = ("id", "user", "phone", "blood_group", "age", "city")
    search_fields = ("user__username", "user__first_name", "phone", "city")


@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin):
    list_display = ("id", "serial_number", "doctor", "patient", "appointment_date", "time_slot", "visit_type", "status")
    list_filter = ("status", "visit_type", "appointment_date", "doctor")
    search_fields = ("patient__username", "doctor__user__username", "reason")


@admin.register(DoctorReview)
class DoctorReviewAdmin(admin.ModelAdmin):
    list_display = ("id", "doctor", "patient", "rating", "created_at")
    list_filter = ("rating",)


@admin.register(BlogPost)
class BlogPostAdmin(admin.ModelAdmin):
    list_display = ("id", "title", "category", "author_name", "published_at")
    prepopulated_fields = {"slug": ("title",)}


@admin.register(PharmacyProduct)
class PharmacyProductAdmin(admin.ModelAdmin):
    list_display = ("id", "name", "category", "price", "in_stock")
    list_filter = ("category", "in_stock")


@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ("id", "name", "email", "subject", "created_at")