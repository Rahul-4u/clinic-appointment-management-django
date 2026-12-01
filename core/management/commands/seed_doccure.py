from datetime import date, timedelta
from decimal import Decimal

from django.contrib.auth.models import User
from django.core.management.base import BaseCommand
from django.utils.text import slugify

from core.models import (
    Appointment,
    BlogPost,
    DoctorProfile,
    DoctorReview,
    PatientProfile,
    PharmacyProduct,
    Specialty,
)


class Command(BaseCommand):
    help = "Seeds realistic Doccure demo data (specialties, doctors, patients, appointments, blogs, pharmacy)."

    def handle(self, *args, **options):
        specialties_data = [
            ("Cardiology", "bi bi-heart-pulse-fill", "Heart, blood pressure, and cardiovascular specialists."),
            ("Neurology", "bi bi-activity", "Brain, spine, and nervous system care."),
            ("Orthopedic", "bi bi-bandaid-fill", "Joint, bone, sports injury, and spine treatment."),
            ("Dentist", "bi bi-emoji-smile-fill", "Dental implants, orthodontics, and oral surgery."),
            ("Urology", "bi bi-droplet-fill", "Kidney, bladder, and urological health specialists."),
            ("Pediatrics", "bi bi-balloon-heart-fill", "Compassionate care for infants, children, and teens."),
            ("Ophthalmology", "bi bi-eye-fill", "Vision checkups, LASIK, and retinal care."),
            ("Dermatology", "bi bi-stars", "Skin, hair, and aesthetic dermatology treatments."),
        ]

        spec_map = {}
        for name, icon_class, desc in specialties_data:
            spec, _ = Specialty.objects.get_or_create(
                name=name,
                defaults={
                    "slug": slugify(name),
                    "icon_class": icon_class,
                    "description": desc,
                },
            )
            spec_map[name] = spec

        doctors_data = [
            {
                "username": "doctordemo",
                "first_name": "Ruby",
                "last_name": "Perrin",
                "email": "ruby.perrin@doccure.example.com",
                "specialty": "Dentist",
                "qualification": "MDS - Periodontology & Oral Implantology, BDS",
                "clinic_name": "Vitalplus Dental Clinic",
                "clinic_address": "2286 Sundown Lane, Suite 400",
                "city": "New York",
                "gender": "Female",
                "experience_years": 12,
                "consultation_fee": Decimal("120.00"),
                "services": "Dental Fillings, Root Canal, Tooth Extraction, Implants",
                "avatar_static": "images/doctor-1.svg",
            },
            {
                "username": "dr_darren_elder",
                "first_name": "Darren",
                "last_name": "Elder",
                "email": "darren.elder@doccure.example.com",
                "specialty": "Cardiology",
                "qualification": "MBBS, MD - Cardiology, FACC",
                "clinic_name": "NovaCare Heart Institute",
                "clinic_address": "410 Park Avenue",
                "city": "New York",
                "gender": "Male",
                "experience_years": 15,
                "consultation_fee": Decimal("180.00"),
                "services": "ECG Evaluation, Echocardiogram, Hypertension Care, Heart Screening",
                "avatar_static": "images/doctor-2.svg",
            },
            {
                "username": "dr_sofia_brient",
                "first_name": "Sofia",
                "last_name": "Brient",
                "email": "sofia.brient@doccure.example.com",
                "specialty": "Neurology",
                "qualification": "MBBS, DM - Neurology",
                "clinic_name": "Sunshine Neuro Clinic",
                "clinic_address": "890 West End Ave",
                "city": "Austin",
                "gender": "Female",
                "experience_years": 10,
                "consultation_fee": Decimal("160.00"),
                "services": "Migraine Therapy, Stroke Prevention, EEG Diagnostics, Nerve Care",
                "avatar_static": "images/doctor-3.svg",
            },
            {
                "username": "dr_marvin_campbell",
                "first_name": "Marvin",
                "last_name": "Campbell",
                "email": "marvin.campbell@doccure.example.com",
                "specialty": "Orthopedic",
                "qualification": "MBBS, MS - Orthopedics",
                "clinic_name": "Summit Spine & Joint Center",
                "clinic_address": "1200 Michigan Ave",
                "city": "Chicago",
                "gender": "Male",
                "experience_years": 14,
                "consultation_fee": Decimal("150.00"),
                "services": "Joint Replacement, Sports Injury, Fracture Care, Physiotherapy",
                "avatar_static": "images/doctor-4.svg",
            },
            {
                "username": "dr_deborah_angel",
                "first_name": "Deborah",
                "last_name": "Angel",
                "email": "deborah.angel@doccure.example.com",
                "specialty": "Pediatrics",
                "qualification": "MBBS, MD - Pediatrics",
                "clinic_name": "BrightFuture Children's Clinic",
                "clinic_address": "540 Market Street",
                "city": "San Francisco",
                "gender": "Female",
                "experience_years": 9,
                "consultation_fee": Decimal("110.00"),
                "services": "Child Vaccination, Growth Monitoring, Pediatric Telehealth, Newborn Care",
                "avatar_static": "images/doctor-5.svg",
            },
            {
                "username": "dr_john_gibbs",
                "first_name": "John",
                "last_name": "Gibbs",
                "email": "john.gibbs@doccure.example.com",
                "specialty": "Urology",
                "qualification": "MBBS, MCh - Urology",
                "clinic_name": "Metro Urology Care",
                "clinic_address": "742 Evergreen Terrace",
                "city": "Boston",
                "gender": "Male",
                "experience_years": 11,
                "consultation_fee": Decimal("140.00"),
                "services": "Kidney Stone Treatment, Men's Health, Laparoscopic Urology",
                "avatar_static": "images/doctor-6.svg",
            },
            {
                "username": "dr_olga_bernadette",
                "first_name": "Olga",
                "last_name": "Bernadette",
                "email": "olga.b@doccure.example.com",
                "specialty": "Ophthalmology",
                "qualification": "MBBS, MS - Ophthalmology",
                "clinic_name": "ClearSight Vision Center",
                "clinic_address": "302 Madison Blvd",
                "city": "Austin",
                "gender": "Female",
                "experience_years": 8,
                "consultation_fee": Decimal("130.00"),
                "services": "Cataract Screening, LASIK Consultation, Pediatric Eye Exam",
                "avatar_static": "images/doctor-1.svg",
            },
            {
                "username": "dr_paul_richard",
                "first_name": "Paul",
                "last_name": "Richard",
                "email": "paul.richard@doccure.example.com",
                "specialty": "Dermatology",
                "qualification": "MBBS, MD - Dermatology",
                "clinic_name": "Radiance Skin & Laser Clinic",
                "clinic_address": "980 Sunset Blvd",
                "city": "Los Angeles",
                "gender": "Male",
                "experience_years": 13,
                "consultation_fee": Decimal("145.00"),
                "services": "Acne Treatment, Allergy Patch Testing, Cosmetic Dermatology",
                "avatar_static": "images/doctor-2.svg",
            },
        ]

        created_doctors = []
        for item in doctors_data:
            user, created = User.objects.get_or_create(
                username=item["username"],
                defaults={
                    "first_name": item["first_name"],
                    "last_name": item["last_name"],
                    "email": item["email"],
                },
            )
            if created:
                user.set_password("123456")
                user.save()

            doc, _ = DoctorProfile.objects.get_or_create(
                user=user,
                defaults={
                    "specialty": spec_map[item["specialty"]],
                    "qualification": item["qualification"],
                    "clinic_name": item["clinic_name"],
                    "clinic_address": item["clinic_address"],
                    "city": item["city"],
                    "gender": item["gender"],
                    "experience_years": item["experience_years"],
                    "consultation_fee": item["consultation_fee"],
                    "services": item["services"],
                    "avatar_static": item["avatar_static"],
                    "is_available": True,
                    "is_featured": True,
                    "bio": f"Dr. {item['first_name']} {item['last_name']} is a board-certified {item['specialty']} specialist with {item['experience_years']} years of clinical experience at {item['clinic_name']}.",
                },
            )
            created_doctors.append(doc)

        patient_user, p_created = User.objects.get_or_create(
            username="patientdemo",
            defaults={
                "first_name": "Richard",
                "last_name": "Wilson",
                "email": "patient@doccure.example.com",
            },
        )
        if p_created:
            patient_user.set_password("123456")
            patient_user.save()

        PatientProfile.objects.get_or_create(
            user=patient_user,
            defaults={
                "phone": "+1 315 369 5943",
                "blood_group": "O+",
                "age": 31,
                "city": "New York",
                "address": "114 Lexington Avenue, NY",
            },
        )

        if not Appointment.objects.exists() and created_doctors:
            today = date.today()
            Appointment.objects.create(
                serial_number=1,
                doctor=created_doctors[0],
                patient=patient_user,
                appointment_date=today,
                time_slot="10:00 AM",
                visit_type="Clinic Visit",
                status="Confirmed",
                reason="Routine dental checkup and cleaning.",
                fee_amount=created_doctors[0].consultation_fee,
            )
            Appointment.objects.create(
                serial_number=1,
                doctor=created_doctors[1],
                patient=patient_user,
                appointment_date=today + timedelta(days=1),
                time_slot="02:30 PM",
                visit_type="Video Consultation",
                status="Pending",
                reason="Follow-up blood pressure and ECG review.",
                fee_amount=created_doctors[1].consultation_fee,
            )

        if not DoctorReview.objects.exists() and created_doctors:
            DoctorReview.objects.create(
                doctor=created_doctors[0],
                patient=patient_user,
                rating=5,
                title="Thorough and gentle care",
                comment="Dr. Ruby Perrin explained every step of my procedure clearly and made the clinic visit completely stress-free.",
            )
            DoctorReview.objects.create(
                doctor=created_doctors[1],
                patient=patient_user,
                rating=5,
                title="Clear cardiology guidance",
                comment="Very attentive specialist. The serial tracking kept wait time down to just a few minutes.",
            )

        blogs_data = [
            {
                "title": "Doccure – Making Your Clinic Visit Effortless and Painless",
                "slug": "making-clinic-visit-effortless",
                "category": "Clinic Care",
                "author_name": "Dr. Ruby Perrin",
                "excerpt": "How digital serial queues and pre-visit symptom notes dramatically cut clinic waiting times.",
                "content": "Visiting a clinic should focus on healing rather than sitting in crowded waiting rooms. With live serial numbers, transparent consultation fees, and verified doctor profiles, patients can plan arrival times accurately and spend more meaningful time with their specialist.\n\nTips before your visit:\n1. Bring recent lab reports or medication lists.\n2. Use the reason-for-visit field during booking so your doctor can review symptoms early.\n3. Check the live 'Now Serving' indicator on your dashboard before leaving home.",
                "image_static": "images/blog-1.svg",
                "published_at": date.today() - timedelta(days=5),
                "read_minutes": 4,
            },
            {
                "title": "What Are the Benefits of Online Video Doctor Consultations?",
                "slug": "benefits-of-online-doctor-consultation",
                "category": "Telehealth",
                "author_name": "Dr. Darren Elder",
                "excerpt": "Explore when a telehealth video visit is ideal for follow-ups, prescriptions, and specialist triage.",
                "content": "Telehealth has transformed preventive care and chronic condition management. Whether you need a prescription renewal, lab report interpretation, or pediatric advice late at night, video consultations connect you with certified doctors in minutes.\n\nWhen booking on Doccure, simply select 'Video Consultation' as your visit type and track your queue serial right from your patient portal.",
                "image_static": "images/blog-2.svg",
                "published_at": date.today() - timedelta(days=12),
                "read_minutes": 5,
            },
            {
                "title": "5 Everyday Habits for Long-Term Heart & Metabolic Health",
                "slug": "everyday-habits-heart-health",
                "category": "Cardiology",
                "author_name": "Dr. Sofia Brient",
                "excerpt": "Simple, evidence-backed daily adjustments in sleep, movement, and nutrition recommended by specialists.",
                "content": "Preventive cardiology starts with consistent daily choices. Aim for 30 minutes of brisk walking, prioritize 7-8 hours of restorative sleep, stay hydrated, and schedule annual blood pressure and lipid screenings with your primary specialist.",
                "image_static": "images/blog-3.svg",
                "published_at": date.today() - timedelta(days=20),
                "read_minutes": 3,
            },
        ]
        for b in blogs_data:
            BlogPost.objects.get_or_create(slug=b["slug"], defaults=b)

        pharmacy_data = [
            {
                "name": "Doccure Omega-3 Heart Support",
                "category": "Supplements",
                "price": Decimal("24.00"),
                "original_price": Decimal("32.00"),
                "unit_label": "60 Softgels / Bottle",
                "description": "Triple-strength EPA & DHA purified fish oil for cardiovascular wellness.",
                "badge": "Best Seller",
                "image_static": "images/pharmacy-1.svg",
            },
            {
                "name": "Digital Infrared Forehead Thermometer",
                "category": "Devices",
                "price": Decimal("35.00"),
                "original_price": Decimal("45.00"),
                "unit_label": "1 Unit + Battery",
                "description": "Fast 1-second non-contact fever reading with memory recall.",
                "badge": "20% Off",
                "image_static": "images/pharmacy-2.svg",
            },
            {
                "name": "Vitamin D3 + K2 Daily Immunity",
                "category": "Vitamins",
                "price": Decimal("18.50"),
                "original_price": None,
                "unit_label": "90 Capsules",
                "description": "Supports bone density, immune response, and muscle recovery.",
                "badge": "New",
                "image_static": "images/pharmacy-3.svg",
            },
            {
                "name": "Complete Home Blood Pressure Monitor",
                "category": "Devices",
                "price": Decimal("58.00"),
                "original_price": Decimal("72.00"),
                "unit_label": "Automatic Upper Arm Cuff",
                "description": "Clinically validated digital BP monitor with irregular heartbeat detection.",
                "badge": "Top Rated",
                "image_static": "images/pharmacy-4.svg",
            },
        ]
        for p in pharmacy_data:
            PharmacyProduct.objects.get_or_create(name=p["name"], defaults=p)

        self.stdout.write(self.style.SUCCESS("Doccure demo data seeded successfully."))
