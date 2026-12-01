from datetime import date
from decimal import Decimal

from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse

from core.models import Appointment, BlogPost, DoctorProfile, PatientProfile, PharmacyProduct, Specialty


class DoccureCloneTests(TestCase):
    def setUp(self):
        self.specialty = Specialty.objects.create(name="Cardiology", slug="cardiology")
        self.doc_user = User.objects.create_user(
            username="dr_test",
            password="password123",
            first_name="Darren",
            last_name="Elder",
        )
        self.doctor = DoctorProfile.objects.create(
            user=self.doc_user,
            specialty=self.specialty,
            city="New York",
            consultation_fee=Decimal("150.00"),
            is_available=True,
            is_featured=True,
        )
        self.patient_user = User.objects.create_user(
            username="patient_test",
            password="password123",
            first_name="Alice",
            last_name="Smith",
        )
        PatientProfile.objects.create(user=self.patient_user, city="New York")
        BlogPost.objects.create(
            title="Heart Care Tips",
            slug="heart-care-tips",
            category="Cardiology",
            author_name="Dr. Elder",
            excerpt="Stay active daily.",
            content="Detailed article body.",
            published_at=date.today(),
        )
        self.product = PharmacyProduct.objects.create(
            name="Vitamin C",
            category="Vitamins",
            price=Decimal("15.00"),
        )

    def test_public_pages_render(self):
        for route_name in ["home", "doctors_list", "pharmacy", "blog_list", "about", "services", "faq", "contact", "login", "signup"]:
            resp = self.client.get(reverse(route_name))
            self.assertEqual(resp.status_code, 200, f"{route_name} returned {resp.status_code}")

    def test_doctor_detail_and_filter(self):
        resp = self.client.get(reverse("doctors_list"), {"specialty": self.specialty.id, "city": "New York"})
        self.assertContains(resp, "Dr. Darren Elder")
        detail = self.client.get(reverse("doctor_detail", args=[self.doctor.pk]))
        self.assertEqual(detail.status_code, 200)
        self.assertContains(detail, "Dr. Darren Elder")

    def test_appointment_booking_assigns_sequential_serial(self):
        self.client.login(username="patient_test", password="password123")
        url = reverse("book_appointment", args=[self.doctor.pk])
        resp = self.client.post(
            url,
            {
                "appointment_date": date.today().isoformat(),
                "time_slot": "10:00 AM",
                "visit_type": "Clinic Visit",
                "reason": "Chest checkup",
            },
        )
        self.assertEqual(resp.status_code, 302)
        appt = Appointment.objects.get(patient=self.patient_user, doctor=self.doctor)
        self.assertEqual(appt.serial_number, 1)
        self.assertEqual(appt.status, "Confirmed")

        dash = self.client.get(reverse("dashboard"))
        self.assertEqual(dash.status_code, 200)
        self.assertContains(dash, "Dr. Darren Elder")

    def test_pharmacy_cart_flow(self):
        resp = self.client.post(
            reverse("pharmacy"),
            {"action": "add", "product_id": self.product.pk},
            follow=True,
        )
        self.assertEqual(resp.status_code, 200)
        self.assertContains(resp, "Vitamin C")
