# Doccure Healthcare & Appointment Booking (Django)

A full-stack Django healthcare, clinic, and doctor appointment booking platform modeled after Doccure.

## Features
- **Homepage**: Integrated search bar (city, specialty, keyword), Clinic & Specialities grid, Featured Doctors, Clinic Features, Testimonials, Blogs, and FAQ.
- **Doctors Directory & Profile**: Multi-criteria filtering, sorting, verified doctor profiles, patient reviews, and quick slot selection.
- **Appointment Booking & Live Queue**: Sequential serial number assignment per doctor and date, Clinic Visit & Video Consultation modes.
- **Role-Based Dashboards**:
  - **Doctor Portal**: Live `Now Serving` queue tracker, appointment status management, doctor notes, and clinic settings.
  - **Patient Portal**: Live serial tracking, appointment history, cancellation, and profile settings.
- **Pharmacy, Blog & Inner Pages**: Session-backed pharmacy cart, health articles, About, Services, FAQ, and Contact form.

## Local Setup
```bash
pip install -r requirements.txt
python manage.py migrate
python manage.py seed_doccure
python manage.py runserver
```

Demo Credentials:
- Doctor: `doctordemo` / `123456`
- Patient: `patientdemo` / `123456`
