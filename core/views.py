from datetime import date
from decimal import Decimal

from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.models import User
from django.db.models import Count, Max, Q
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST

from .forms import (
    TIME_SLOTS,
    AppointmentBookingForm,
    ContactForm,
    DoctorProfileForm,
    DoctorReviewForm,
    PatientProfileForm,
    SignUpForm,
)
from .models import (
    Appointment,
    BlogPost,
    DoctorProfile,
    DoctorReview,
    PatientProfile,
    PharmacyProduct,
    Specialty,
)


CLINIC_FEATURES = [
    {"title": "Operation Theater", "icon": "bi-hospital", "desc": "Modern sterile surgical suites equipped with real-time monitoring.", "image": "images/feature-ot.svg"},
    {"title": "ICU & Emergency", "icon": "bi-heart-pulse", "desc": "24/7 intensive care units staffed by critical care specialists.", "image": "images/feature-icu.svg"},
    {"title": "Diagnostic Laboratory", "icon": "bi-droplet-half", "desc": "Rapid blood panels, imaging, and digital lab reports in hours.", "image": "images/feature-lab.svg"},
    {"title": "In-House Pharmacy", "icon": "bi-capsule", "desc": "Verified medicines and prescription refills ready at checkout.", "image": "images/feature-pharmacy.svg"},
    {"title": "Telehealth Video", "icon": "bi-camera-video", "desc": "HD encrypted video consultations from the comfort of home.", "image": "images/feature-video.svg"},
    {"title": "Private Medical Ward", "icon": "bi-building-check", "desc": "Comfortable recovery rooms with dedicated nursing support.", "image": "images/feature-ward.svg"},
]

FAQ_ITEMS = [
    {
        "q": "How do I book an appointment with a doctor on Doccure?",
        "a": "Search by specialty, city, or doctor name on the homepage or Doctors page, open the doctor profile, click Book Appointment, choose your date and time slot, and receive an instant queue serial number.",
    },
    {
        "q": "Can I attend a consultation online via video call?",
        "a": "Yes. During booking you can choose either an in-person Clinic Visit or a Video Consultation with any available specialist.",
    },
    {
        "q": "How does the live serial queue work?",
        "a": "Each appointment for a given doctor and date receives a sequential serial number. Both patients and doctors can monitor the active serial being served directly from their dashboards.",
    },
    {
        "q": "Are doctors and clinics verified on the platform?",
        "a": "Yes. Every listed physician includes verified medical qualifications, clinic affiliation, patient reviews, and transparent consultation fees.",
    },
    {
        "q": "Can I cancel or reschedule my appointment?",
        "a": "You can cancel any pending or confirmed upcoming appointment directly from your Patient Dashboard with one click.",
    },
]

TESTIMONIALS = [
    {
        "name": "Sarah Jenkins",
        "city": "New York, NY",
        "treatment": "Cardiology Consultation",
        "quote": "Booking my cardiology checkup took less than two minutes. Seeing my live serial number in the dashboard saved me an hour of waiting at the clinic.",
        "rating": 5,
    },
    {
        "name": "Michael Carter",
        "city": "Austin, TX",
        "treatment": "Orthopedic Care",
        "quote": "The doctor profiles show exact fees, qualifications, and real patient feedback upfront. Dr. Elder explained my recovery plan clearly.",
        "rating": 5,
    },
    {
        "name": "Nadia Rahman",
        "city": "Chicago, IL",
        "treatment": "Pediatric Telehealth",
        "quote": "We used the video consultation feature late in the evening and had our digital prescription in the dashboard right after the call.",
        "rating": 5,
    },
]


def home(request):
    specialties = Specialty.objects.annotate(doctor_count=Count("doctors")).order_by("id")[:8]
    featured_doctors = (
        DoctorProfile.objects.select_related("user", "specialty")
        .filter(is_featured=True)
        .order_by("id")[:8]
    )
    if not featured_doctors:
        featured_doctors = DoctorProfile.objects.select_related("user", "specialty").all()[:8]

    cities = (
        DoctorProfile.objects.values_list("city", flat=True)
        .distinct()
        .order_by("city")
    )
    blogs = BlogPost.objects.all()[:3]
    products = PharmacyProduct.objects.filter(in_stock=True)[:4]

    context = {
        "specialties": specialties,
        "featured_doctors": featured_doctors,
        "cities": cities,
        "blogs": blogs,
        "products": products,
        "clinic_features": CLINIC_FEATURES,
        "faqs": FAQ_ITEMS,
        "testimonials": TESTIMONIALS,
        "stats": {
            "doctors": DoctorProfile.objects.count() or 120,
            "specialties": Specialty.objects.count() or 18,
            "patients": PatientProfile.objects.count() + 1480,
        },
    }
    return render(request, "home.html", context)


def doctors_list(request):
    doctors = DoctorProfile.objects.select_related("user", "specialty").all()

    query = request.GET.get("q", "").strip()
    specialty_param = request.GET.get("specialty", "").strip()
    city = request.GET.get("city", "").strip()
    gender = request.GET.get("gender", "").strip()
    available_only = request.GET.get("available", "").strip()
    sort = request.GET.get("sort", "featured").strip()

    if query:
        doctors = doctors.filter(
            Q(user__first_name__icontains=query)
            | Q(user__last_name__icontains=query)
            | Q(user__username__icontains=query)
            | Q(specialty__name__icontains=query)
            | Q(clinic_name__icontains=query)
            | Q(services__icontains=query)
            | Q(city__icontains=query)
        )

    if specialty_param:
        if specialty_param.isdigit():
            doctors = doctors.filter(specialty_id=int(specialty_param))
        else:
            doctors = doctors.filter(
                Q(specialty__slug__iexact=specialty_param) | Q(specialty__name__iexact=specialty_param)
            )

    if city:
        doctors = doctors.filter(city__iexact=city)

    if gender in ("Male", "Female"):
        doctors = doctors.filter(gender=gender)

    if available_only == "1":
        doctors = doctors.filter(is_available=True)

    if sort == "fee_asc":
        doctors = doctors.order_by("consultation_fee", "id")
    elif sort == "fee_desc":
        doctors = doctors.order_by("-consultation_fee", "id")
    elif sort == "exp_desc":
        doctors = doctors.order_by("-experience_years", "id")
    else:
        doctors = doctors.order_by("-is_featured", "id")

    specialties = Specialty.objects.annotate(doctor_count=Count("doctors")).order_by("name")
    cities = DoctorProfile.objects.values_list("city", flat=True).distinct().order_by("city")

    context = {
        "doctors": doctors,
        "specialties": specialties,
        "cities": cities,
        "filters": {
            "q": query,
            "specialty": specialty_param,
            "city": city,
            "gender": gender,
            "available": available_only,
            "sort": sort,
        },
    }
    return render(request, "doctors/list.html", context)


def doctor_detail(request, pk):
    doctor = get_object_or_404(DoctorProfile.objects.select_related("user", "specialty"), pk=pk)
    reviews = doctor.reviews.select_related("patient").all()

    if request.method == "POST":
        if not request.user.is_authenticated:
            messages.info(request, "Please login to submit a review.")
            return redirect("login")
        review_form = DoctorReviewForm(request.POST)
        if review_form.is_valid():
            review = review_form.save(commit=False)
            review.doctor = doctor
            review.patient = request.user
            review.save()
            messages.success(request, "Thank you! Your review has been published.")
            return redirect("doctor_detail", pk=doctor.pk)
    else:
        review_form = DoctorReviewForm()

    related_doctors = (
        DoctorProfile.objects.select_related("user", "specialty")
        .filter(specialty=doctor.specialty)
        .exclude(pk=doctor.pk)[:3]
    )

    context = {
        "doctor": doctor,
        "reviews": reviews,
        "review_form": review_form,
        "time_slots": [slot[0] for slot in TIME_SLOTS[:8]],
        "related_doctors": related_doctors,
        "today_iso": date.today().isoformat(),
    }
    return render(request, "doctors/detail.html", context)


@login_required
def book_appointment(request, doctor_id):
    doctor = get_object_or_404(DoctorProfile.objects.select_related("user", "specialty"), pk=doctor_id)

    initial_data = {
        "appointment_date": request.GET.get("date") or date.today().isoformat(),
        "time_slot": request.GET.get("slot") or "10:00 AM",
    }

    if request.method == "POST":
        form = AppointmentBookingForm(request.POST)
        if form.is_valid():
            appointment = form.save(commit=False)
            appointment.doctor = doctor
            appointment.patient = request.user
            appointment.fee_amount = doctor.consultation_fee
            max_serial = (
                Appointment.objects.filter(
                    doctor=doctor,
                    appointment_date=appointment.appointment_date,
                ).aggregate(m=Max("serial_number"))["m"]
                or 0
            )
            appointment.serial_number = max_serial + 1
            appointment.status = "Confirmed" if doctor.is_available else "Pending"
            appointment.save()
            messages.success(
                request,
                f"Appointment confirmed! Your serial number is #{appointment.serial_number}.",
            )
            return redirect("booking_success", appointment_id=appointment.pk)
    else:
        form = AppointmentBookingForm(initial=initial_data)

    context = {
        "doctor": doctor,
        "form": form,
        "time_slots": [slot[0] for slot in TIME_SLOTS],
        "platform_fee": Decimal("10.00"),
        "total_fee": doctor.consultation_fee + Decimal("10.00"),
    }
    return render(request, "appointments/book.html", context)


@login_required
def booking_success(request, appointment_id):
    appointment = get_object_or_404(
        Appointment.objects.select_related("doctor__user", "doctor__specialty", "patient"),
        pk=appointment_id,
    )
    if appointment.patient != request.user and (
        not hasattr(request.user, "doctor_profile") or request.user.doctor_profile != appointment.doctor
    ):
        messages.error(request, "You do not have access to view that booking.")
        return redirect("dashboard")

    return render(request, "appointments/success.html", {"appointment": appointment})


@login_required
def dashboard(request):
    if hasattr(request.user, "doctor_profile"):
        return _doctor_dashboard(request, request.user.doctor_profile)
    patient_profile, _ = PatientProfile.objects.get_or_create(user=request.user)
    return _patient_dashboard(request, patient_profile)


def _doctor_dashboard(request, doctor_profile):
    if request.method == "POST":
        action = request.POST.get("action")
        if action == "update_status":
            appt_id = request.POST.get("appointment_id")
            new_status = request.POST.get("status")
            notes = request.POST.get("doctor_notes", "").strip()
            appt = get_object_or_404(Appointment, pk=appt_id, doctor=doctor_profile)
            if new_status in dict(Appointment.STATUS_CHOICES):
                appt.status = new_status
            if notes:
                appt.doctor_notes = notes
            appt.save()
            messages.success(request, f"Appointment #{appt.serial_number} updated to {appt.status}.")
            return redirect("dashboard")

        if action == "update_profile":
            profile_form = DoctorProfileForm(request.POST, instance=doctor_profile)
            if profile_form.is_valid():
                profile_form.save()
                messages.success(request, "Doctor profile settings saved.")
                return redirect("dashboard")
        else:
            profile_form = DoctorProfileForm(instance=doctor_profile)
    else:
        profile_form = DoctorProfileForm(instance=doctor_profile)

    today = date.today()
    appointments = (
        Appointment.objects.select_related("patient", "patient__patient_profile")
        .filter(doctor=doctor_profile)
        .order_by("-appointment_date", "serial_number")
    )
    todays_appointments = appointments.filter(appointment_date=today).order_by("serial_number")
    now_serving = (
        todays_appointments.filter(status__in=["Confirmed", "Pending"])
        .order_by("serial_number")
        .first()
    )

    stats = {
        "total": appointments.count(),
        "today": todays_appointments.count(),
        "pending": appointments.filter(status__in=["Pending", "Confirmed"]).count(),
        "completed": appointments.filter(status="Completed").count(),
    }

    context = {
        "doctor_profile": doctor_profile,
        "appointments": appointments,
        "todays_appointments": todays_appointments,
        "now_serving": now_serving,
        "stats": stats,
        "profile_form": profile_form,
        "today": today,
    }
    return render(request, "dashboard/doctor.html", context)


def _patient_dashboard(request, patient_profile):
    if request.method == "POST":
        action = request.POST.get("action")
        if action == "cancel_appointment":
            appt_id = request.POST.get("appointment_id")
            appt = get_object_or_404(Appointment, pk=appt_id, patient=request.user)
            if appt.status in ("Pending", "Confirmed"):
                appt.status = "Cancelled"
                appt.save()
                messages.info(request, f"Appointment #{appt.serial_number} was cancelled.")
            return redirect("dashboard")

        if action == "update_profile":
            profile_form = PatientProfileForm(request.POST, instance=patient_profile)
            if profile_form.is_valid():
                profile_form.save()
                messages.success(request, "Your profile has been updated.")
                return redirect("dashboard")
        else:
            profile_form = PatientProfileForm(instance=patient_profile)
    else:
        profile_form = PatientProfileForm(instance=patient_profile)

    appointments = (
        Appointment.objects.select_related("doctor__user", "doctor__specialty")
        .filter(patient=request.user)
        .order_by("-appointment_date", "serial_number")
    )

    enriched_appointments = []
    for appt in appointments:
        current_serving = (
            Appointment.objects.filter(
                doctor=appt.doctor,
                appointment_date=appt.appointment_date,
                status__in=["Confirmed", "Pending"],
            )
            .order_by("serial_number")
            .first()
        )
        enriched_appointments.append(
            {
                "obj": appt,
                "now_serving_serial": current_serving.serial_number if current_serving else None,
            }
        )

    stats = {
        "total": appointments.count(),
        "upcoming": appointments.filter(status__in=["Pending", "Confirmed"]).count(),
        "completed": appointments.filter(status="Completed").count(),
    }

    context = {
        "patient_profile": patient_profile,
        "appointments": enriched_appointments,
        "stats": stats,
        "profile_form": profile_form,
    }
    return render(request, "dashboard/patient.html", context)


def login_view(request):
    if request.user.is_authenticated:
        return redirect("dashboard")

    if request.method == "POST":
        form = AuthenticationForm(request, data=request.POST)
        for field in form.fields.values():
            field.widget.attrs["class"] = "form-control"
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            messages.success(request, f"Welcome back, {user.get_full_name() or user.username}!")
            next_url = request.GET.get("next")
            return redirect(next_url or "dashboard")
    else:
        form = AuthenticationForm(request)
        for field in form.fields.values():
            field.widget.attrs["class"] = "form-control"

    return render(request, "auth/login.html", {"form": form})


@require_POST
def demo_login_view(request):
    role = request.POST.get("role", "patient")
    username = "doctordemo" if role == "doctor" else "patientdemo"
    user = authenticate(request, username=username, password="123456")
    if user is None:
        user = User.objects.filter(username=username).first()
    if user is not None:
        login(request, user)
        messages.success(request, f"Signed in with demo account ({username}).")
        return redirect("dashboard")
    messages.error(request, "Demo account not found.")
    return redirect("login")


def signup_view(request):
    if request.user.is_authenticated:
        return redirect("dashboard")

    if request.method == "POST":
        form = SignUpForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.first_name = form.cleaned_data["first_name"]
            user.last_name = form.cleaned_data["last_name"]
            user.email = form.cleaned_data["email"]
            user.save()

            role = form.cleaned_data["role"]
            city = form.cleaned_data.get("city") or "New York"
            if role == "doctor":
                specialty = form.cleaned_data.get("specialty") or Specialty.objects.first()
                DoctorProfile.objects.create(
                    user=user,
                    specialty=specialty,
                    city=city,
                    bio=f"Dedicated {specialty.name if specialty else 'Medical'} specialist providing patient-centered care.",
                )
            else:
                PatientProfile.objects.create(
                    user=user,
                    city=city,
                    phone=form.cleaned_data.get("phone") or "",
                )

            login(request, user)
            messages.success(request, "Account created successfully! Welcome to Doccure.")
            return redirect("dashboard")
    else:
        form = SignUpForm()

    return render(request, "auth/signup.html", {"form": form})


@require_POST
def logout_view(request):
    logout(request)
    messages.info(request, "You have been logged out.")
    return redirect("home")


def pharmacy_view(request):
    cart = request.session.get("pharmacy_cart", {})

    if request.method == "POST":
        action = request.POST.get("action")
        product_id = str(request.POST.get("product_id", ""))
        if action == "add" and product_id.isdigit():
            cart[product_id] = cart.get(product_id, 0) + 1
            request.session["pharmacy_cart"] = cart
            messages.success(request, "Added item to your Doccure Pharmacy cart.")
        elif action == "remove" and product_id in cart:
            del cart[product_id]
            request.session["pharmacy_cart"] = cart
        elif action == "checkout":
            request.session["pharmacy_cart"] = {}
            messages.success(request, "Order placed! Our pharmacy team is preparing your delivery.")
        return redirect("pharmacy")

    category = request.GET.get("category", "").strip()
    products = PharmacyProduct.objects.all()
    if category:
        products = products.filter(category__iexact=category)

    categories = PharmacyProduct.objects.values_list("category", flat=True).distinct()

    cart_items = []
    cart_total = Decimal("0.00")
    for pid, qty in cart.items():
        product = PharmacyProduct.objects.filter(pk=int(pid)).first()
        if product:
            subtotal = product.price * qty
            cart_total += subtotal
            cart_items.append({"product": product, "qty": qty, "subtotal": subtotal})

    return render(
        request,
        "pharmacy/index.html",
        {
            "products": products,
            "categories": categories,
            "active_category": category,
            "cart_items": cart_items,
            "cart_total": cart_total,
        },
    )


def blog_list(request):
    category = request.GET.get("category", "").strip()
    posts = BlogPost.objects.all()
    if category:
        posts = posts.filter(category__iexact=category)
    categories = BlogPost.objects.values_list("category", flat=True).distinct()
    return render(
        request,
        "blog/list.html",
        {"posts": posts, "categories": categories, "active_category": category},
    )


def blog_detail(request, slug):
    post = get_object_or_404(BlogPost, slug=slug)
    recent_posts = BlogPost.objects.exclude(pk=post.pk)[:3]
    return render(request, "blog/detail.html", {"post": post, "recent_posts": recent_posts})


def about_view(request):
    doctors_count = DoctorProfile.objects.count()
    specialties_count = Specialty.objects.count()
    return render(
        request,
        "pages/about.html",
        {
            "doctors_count": doctors_count,
            "specialties_count": specialties_count,
            "testimonials": TESTIMONIALS,
        },
    )


def services_view(request):
    specialties = Specialty.objects.annotate(doctor_count=Count("doctors")).order_by("name")
    return render(
        request,
        "pages/services.html",
        {"specialties": specialties, "clinic_features": CLINIC_FEATURES},
    )


def faq_view(request):
    return render(request, "pages/faq.html", {"faqs": FAQ_ITEMS})


def contact_view(request):
    if request.method == "POST":
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Thank you for contacting Doccure. Our support team will respond shortly.")
            return redirect("contact")
    else:
        form = ContactForm()
    return render(request, "pages/contact.html", {"form": form})
