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
    help = "Seeds realistic Doccure demo data with real portrait photos and natural clinical copy."

    def handle(self, *args, **options):
        specialties_data = [
            ("Cardiology", "bi bi-heart-pulse", "Heart rhythm, blood pressure, and preventive cardiac care."),
            ("Neurology", "bi bi-activity", "Headache, nerve, sleep, and stroke prevention clinics."),
            ("Orthopedic", "bi bi-bandaid", "Joint pain, sports injuries, fractures, and mobility care."),
            ("Dentist", "bi bi-emoji-smile", "Routine cleanings, root canals, crowns, and dental implants."),
            ("Urology", "bi bi-droplet", "Kidney stone management and urological consultations."),
            ("Pediatrics", "bi bi-heart", "Well-child visits, immunizations, and pediatric acute care."),
            ("Ophthalmology", "bi bi-eye", "Comprehensive eye exams, cataract checks, and vision care."),
            ("Dermatology", "bi bi-brightness-high", "Skin checks, eczema, acne treatment, and allergy testing."),
        ]

        spec_map = {}
        for name, icon_class, desc in specialties_data:
            spec, _ = Specialty.objects.update_or_create(
                name=name,
                defaults={
                    "slug": slugify(name),
                    "icon_class": icon_class,
                    "description": desc,
                },
            )
            spec_map[name] = spec

        # Remove old synthetic doctor usernames if replacing with matching portrait names
        User.objects.filter(username__in=["dr_darren_elder", "dr_sofia_brient", "dr_marvin_campbell"]).delete()

        doctors_data = [
            {
                "username": "doctordemo",
                "first_name": "Ruby",
                "last_name": "Perrin",
                "email": "ruby.perrin@doccureclinic.com",
                "specialty": "Dentist",
                "qualification": "DDS, MDS - Oral Implantology",
                "clinic_name": "Midtown Dental Associates",
                "clinic_address": "228 East 45th St, Suite 400",
                "city": "New York",
                "gender": "Female",
                "experience_years": 12,
                "consultation_fee": Decimal("120.00"),
                "services": "Dental Checkups, Root Canal Therapy, Crowns, Implants",
                "avatar_static": "images/doctor-1.jpg",
                "bio": "Dr. Ruby Perrin has practiced restorative and preventive dentistry in Midtown Manhattan for over 12 years, focusing on comfortable, conservative care.",
            },
            {
                "username": "dr_david_miller",
                "first_name": "David",
                "last_name": "Miller",
                "email": "david.miller@doccureclinic.com",
                "specialty": "Cardiology",
                "qualification": "MD, FACC - Clinical Cardiology",
                "clinic_name": "Parkview Heart Clinic",
                "clinic_address": "410 Park Avenue, Floor 6",
                "city": "New York",
                "gender": "Male",
                "experience_years": 16,
                "consultation_fee": Decimal("180.00"),
                "services": "ECG Interpretation, Echocardiography, Blood Pressure Management, Cholesterol Care",
                "avatar_static": "images/doctor-2.jpg",
                "bio": "Dr. David Miller is a board-certified cardiologist specializing in hypertension management, echocardiography, and preventive heart screenings.",
            },
            {
                "username": "dr_priya_sharma",
                "first_name": "Priya",
                "last_name": "Sharma",
                "email": "priya.sharma@doccureclinic.com",
                "specialty": "Neurology",
                "qualification": "MD, DM - Neurology",
                "clinic_name": "Austin Neuro & Headache Center",
                "clinic_address": "890 West 6th St, Suite 210",
                "city": "Austin",
                "gender": "Female",
                "experience_years": 10,
                "consultation_fee": Decimal("160.00"),
                "services": "Migraine Management, Nerve Conduction Studies, EEG Review, Sleep Neurology",
                "avatar_static": "images/doctor-3.jpg",
                "bio": "Dr. Priya Sharma treats chronic migraine, peripheral neuropathy, and seizure disorders with both in-clinic evaluations and video follow-ups.",
            },
            {
                "username": "dr_helen_foster",
                "first_name": "Helen",
                "last_name": "Foster",
                "email": "helen.foster@doccureclinic.com",
                "specialty": "Orthopedic",
                "qualification": "MD - Orthopedic & Sports Medicine",
                "clinic_name": "Lakeshore Joint & Spine",
                "clinic_address": "1200 N Michigan Ave, Suite 510",
                "city": "Chicago",
                "gender": "Female",
                "experience_years": 18,
                "consultation_fee": Decimal("150.00"),
                "services": "Knee & Shoulder Pain, Sports Injury Rehab, Fracture Care, Physical Therapy Planning",
                "avatar_static": "images/doctor-4.jpg",
                "bio": "Dr. Helen Foster has 18 years of experience helping patients recover from joint injuries, tendinitis, and osteoarthritis without unnecessary surgery.",
            },
            {
                "username": "dr_john_gibbs",
                "first_name": "John",
                "last_name": "Gibbs",
                "email": "john.gibbs@doccureclinic.com",
                "specialty": "Urology",
                "qualification": "MD, FACS - Urology",
                "clinic_name": "Beacon Hill Urology",
                "clinic_address": "742 Boylston St, Suite 305",
                "city": "Boston",
                "gender": "Male",
                "experience_years": 11,
                "consultation_fee": Decimal("145.00"),
                "services": "Kidney Stone Care, Bladder Health, Mens Wellness, Outpatient Consults",
                "avatar_static": "images/doctor-6.jpg",
                "bio": "Dr. John Gibbs provides minimally invasive kidney stone treatment and outpatient urological care in downtown Boston.",
            },
            {
                "username": "dr_deborah_angel",
                "first_name": "Deborah",
                "last_name": "Angel",
                "email": "deborah.angel@doccureclinic.com",
                "specialty": "Pediatrics",
                "qualification": "MD, FAAP - Pediatrics",
                "clinic_name": "Bayview Pediatrics",
                "clinic_address": "540 Market St, Suite 220",
                "city": "San Francisco",
                "gender": "Female",
                "experience_years": 9,
                "consultation_fee": Decimal("110.00"),
                "services": "Well-Child Visits, Childhood Vaccines, School Physicals, Acute Sick Visits",
                "avatar_static": "images/doctor-1.jpg",
                "bio": "Dr. Deborah Angel cares for infants, school-age children, and teens, offering calm, thorough visits and same-day sick appointments.",
            },
            {
                "username": "dr_olga_bernadette",
                "first_name": "Olga",
                "last_name": "Bernadette",
                "email": "olga.b@doccureclinic.com",
                "specialty": "Ophthalmology",
                "qualification": "MD - Comprehensive Ophthalmology",
                "clinic_name": "ClearSight Eye Partners",
                "clinic_address": "302 Congress Ave",
                "city": "Austin",
                "gender": "Female",
                "experience_years": 13,
                "consultation_fee": Decimal("135.00"),
                "services": "Comprehensive Eye Exams, Cataract Evaluation, Glaucoma Screening, Dry Eye Care",
                "avatar_static": "images/doctor-4.jpg",
                "bio": "Dr. Olga Bernadette focuses on medical retina screening, glaucoma monitoring, and cataract consultations.",
            },
            {
                "username": "dr_paul_richard",
                "first_name": "Paul",
                "last_name": "Richard",
                "email": "paul.richard@doccureclinic.com",
                "specialty": "Dermatology",
                "qualification": "MD, FAAD - Dermatology",
                "clinic_name": "Pacific Skin Clinic",
                "clinic_address": "980 Wilshire Blvd, Suite 140",
                "city": "Los Angeles",
                "gender": "Male",
                "experience_years": 14,
                "consultation_fee": Decimal("145.00"),
                "services": "Annual Skin Checks, Acne & Rosacea, Eczema Care, Mole Mapping",
                "avatar_static": "images/doctor-6.jpg",
                "bio": "Dr. Paul Richard treats medical and inflammatory skin conditions and performs full-body preventive skin screenings.",
            },
        ]

        created_doctors = []
        for item in doctors_data:
            user, created = User.objects.update_or_create(
                username=item["username"],
                defaults={
                    "first_name": item["first_name"],
                    "last_name": item["last_name"],
                    "email": item["email"],
                },
            )
            if created or not user.password:
                user.set_password("123456")
                user.save()

            doc, _ = DoctorProfile.objects.update_or_create(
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
                    "bio": item["bio"],
                },
            )
            created_doctors.append(doc)

        patient_user, p_created = User.objects.get_or_create(
            username="patientdemo",
            defaults={
                "first_name": "Richard",
                "last_name": "Wilson",
                "email": "patient@doccureclinic.com",
            },
        )
        if p_created:
            patient_user.set_password("123456")
            patient_user.save()

        PatientProfile.objects.get_or_create(
            user=patient_user,
            defaults={
                "phone": "+1 (315) 369-5943",
                "blood_group": "O+",
                "age": 34,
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
                reason="Annual dental exam and cleaning.",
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
                reason="Follow-up blood pressure log review.",
                fee_amount=created_doctors[1].consultation_fee,
            )

        if not DoctorReview.objects.exists() and created_doctors:
            DoctorReview.objects.create(
                doctor=created_doctors[0],
                patient=patient_user,
                rating=5,
                title="Calm, unhurried dental checkup",
                comment="Dr. Perrin took time to explain my X-rays and answered all of my questions without rushing.",
            )
            DoctorReview.objects.create(
                doctor=created_doctors[1],
                patient=patient_user,
                rating=5,
                title="Clear blood pressure plan",
                comment="Dr. Miller reviewed my home readings and gave practical targets I can actually stick to.",
            )

        BlogPost.objects.all().delete()
        blogs_data = [
            {
                "title": "How to Prepare for Your Annual Blood Pressure Checkup",
                "slug": "prepare-for-blood-pressure-checkup",
                "category": "Cardiology",
                "author_name": "Dr. David Miller",
                "excerpt": "Simple habits in the 30 minutes before your clinic visit can keep your blood pressure reading accurate.",
                "content": "A single high reading at a clinic does not always mean chronic hypertension. Caffeine, rushing up the stairs, or sitting with crossed legs can temporarily push numbers higher.\n\nBefore your appointment:\n- Avoid coffee or energy drinks for at least 30 minutes beforehand.\n- Arrive five minutes early so you can sit quietly with both feet flat on the floor.\n- Bring a 7-day log of morning and evening home readings if you track them.",
                "image_static": "images/blog-1.jpg",
                "published_at": date.today() - timedelta(days=6),
                "read_minutes": 4,
            },
            {
                "title": "When a Video Visit Works Just as Well as an Office Visit",
                "slug": "when-to-choose-video-visit",
                "category": "Telehealth",
                "author_name": "Dr. Priya Sharma",
                "excerpt": "Follow-ups, medication adjustments, and lab reviews are often ideal over video—saving you a commute.",
                "content": "Not every medical question requires sitting in traffic or taking half a day off work. Video visits work especially well for migraine follow-ups, lab result reviews, dermatology rashes, and prescription renewals.\n\nFor sudden chest pain, high fever, or physical injuries needing imaging, an in-person clinic evaluation is still essential.",
                "image_static": "images/blog-2.jpg",
                "published_at": date.today() - timedelta(days=14),
                "read_minutes": 3,
            },
            {
                "title": "Recovering Safely From Knee & Joint Strain Without Rushing",
                "slug": "recovering-from-joint-strain",
                "category": "Orthopedics",
                "author_name": "Dr. Helen Foster",
                "excerpt": "Why gradual loading and targeted mobility beat complete bed rest for most mild joint flare-ups.",
                "content": "When a knee or shoulder aches after exercise, total rest for weeks often leaves surrounding muscles weaker. Once acute swelling settles, gentle range-of-motion work and physical therapy help joints stabilize safely.\n\nIf pain wakes you at night or a joint locks or feels unstable, schedule an orthopedic exam promptly.",
                "image_static": "images/doctor-4.jpg",
                "published_at": date.today() - timedelta(days=21),
                "read_minutes": 4,
            },
        ]
        for b in blogs_data:
            BlogPost.objects.create(**b)

        pharmacy_data = [
            {
                "name": "Omega-3 EPA/DHA Softgels",
                "category": "Supplements",
                "price": Decimal("24.00"),
                "original_price": Decimal("30.00"),
                "unit_label": "60 Softgels / Bottle",
                "description": "Purified fish oil formula supporting healthy triglyceride and heart function.",
                "badge": "Popular",
                "image_static": "images/blog-1.jpg",
            },
            {
                "name": "Non-Contact Infrared Thermometer",
                "category": "Devices",
                "price": Decimal("34.00"),
                "original_price": Decimal("42.00"),
                "unit_label": "1 Unit + AAA Batteries",
                "description": "Fast 1-second forehead temperature reading with quiet night mode.",
                "badge": "Save 20%",
                "image_static": "images/blog-1.jpg",
            },
            {
                "name": "Vitamin D3 2000 IU + K2",
                "category": "Vitamins",
                "price": Decimal("18.50"),
                "original_price": None,
                "unit_label": "90 Vegetarian Capsules",
                "description": "Daily bone and immune support formulated for optimal absorption.",
                "badge": "",
                "image_static": "images/blog-1.jpg",
            },
            {
                "name": "Automatic Upper-Arm BP Monitor",
                "category": "Devices",
                "price": Decimal("56.00"),
                "original_price": Decimal("68.00"),
                "unit_label": "Wide-Range Cuff (9-17 in)",
                "description": "Clinically validated home blood pressure cuff with 60-reading memory.",
                "badge": "Clinic Pick",
                "image_static": "images/blog-1.jpg",
            },
        ]
        PharmacyProduct.objects.all().delete()
        for p in pharmacy_data:
            PharmacyProduct.objects.create(**p)

        self.stdout.write(self.style.SUCCESS("Updated Doccure demo data with real photos and natural copy."))
