from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("doctors/", views.doctors_list, name="doctors_list"),
    path("doctors/<int:pk>/", views.doctor_detail, name="doctor_detail"),
    path("book/<int:doctor_id>/", views.book_appointment, name="book_appointment"),
    path("booking-success/<int:appointment_id>/", views.booking_success, name="booking_success"),
    path("dashboard/", views.dashboard, name="dashboard"),
    path("pharmacy/", views.pharmacy_view, name="pharmacy"),
    path("blog/", views.blog_list, name="blog_list"),
    path("blog/<slug:slug>/", views.blog_detail, name="blog_detail"),
    path("about/", views.about_view, name="about"),
    path("services/", views.services_view, name="services"),
    path("faq/", views.faq_view, name="faq"),
    path("contact/", views.contact_view, name="contact"),
    path("login/", views.login_view, name="login"),
    path("demo-login/", views.demo_login_view, name="demo_login"),
    path("signup/", views.signup_view, name="signup"),
    path("logout/", views.logout_view, name="logout"),
]
