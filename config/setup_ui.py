from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

files = {
    "templates/partials/navbar.html": """<nav class="navbar navbar-expand-lg bg-white border-bottom sticky-top py-3">
  <div class="container">
    <a class="navbar-brand fw-bold text-primary fs-4" href="{% url 'home' %}">
      <i class="bi bi-heart-pulse-fill me-1"></i> DocCure
    </a>
    <button class="navbar-toggler" type="button" data-bs-toggle="collapse" data-bs-target="#docNavbar">
      <span class="navbar-toggler-icon"></span>
    </button>

    <div class="collapse navbar-collapse" id="docNavbar">
      <ul class="navbar-nav mx-auto gap-lg-3 fw-medium">
        <li class="nav-item"><a class="nav-link" href="{% url 'home' %}">Home</a></li>
        <li class="nav-item"><a class="nav-link" href="{% url 'doctors_list' %}">Doctors</a></li>
        {% if user.is_authenticated %}
          <li class="nav-item"><a class="nav-link" href="{% url 'dashboard' %}">Dashboard</a></li>
        {% endif %}
      </ul>

      <div class="d-flex gap-2">
        {% if user.is_authenticated %}
          <form method="post" action="{% url 'logout' %}" class="d-inline">
            {% csrf_token %}
            <button type="submit" class="btn btn-outline-dark btn-sm px-3">Logout</button>
          </form>
        {% else %}
          <a href="{% url 'login' %}" class="btn btn-outline-primary btn-sm px-3">Login</a>
          <a href="{% url 'signup' %}" class="btn btn-primary btn-sm px-3">Sign Up</a>
        {% endif %}
      </div>
    </div>
  </div>
</nav>
""",
    "templates/partials/footer.html": """<footer class="bg-dark text-light py-4 mt-5">
  <div class="container d-flex flex-column flex-md-row justify-content-between align-items-center gap-2">
    <div class="fw-semibold">
      <i class="bi bi-heart-pulse-fill text-primary me-1"></i> DocCure
    </div>
    <div class="small text-secondary">
      Multi-page Django Healthcare & Appointment System
    </div>
  </div>
</footer>
""",
    "templates/base.html": """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>{% block title %}DocCure{% endblock %}</title>
  <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/css/bootstrap.min.css" rel="stylesheet" />
  <link href="https://cdn.jsdelivr.net/npm/bootstrap-icons@1.11.3/font/bootstrap-icons.min.css" rel="stylesheet" />
  {% block extra_css %}{% endblock %}
</head>
<body class="bg-light d-flex flex-column min-vh-100">
  {% include "partials/navbar.html" %}

  <main class="flex-grow-1">
    {% if messages %}
      <div class="container mt-3">
        {% for message in messages %}
          <div class="alert alert-success alert-dismissible fade show" role="alert">
            {{ message }}
            <button type="button" class="btn-close" data-bs-dismiss="alert"></button>
          </div>
        {% endfor %}
      </div>
    {% endif %}

    {% block content %}{% endblock %}
  </main>

  {% include "partials/footer.html" %}
  <script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/js/bootstrap.bundle.min.js"></script>
  {% block extra_js %}{% endblock %}
</body>
</html>
""",
    "templates/home.html": """{% extends "base.html" %}
{% block title %}DocCure - Home{% endblock %}

{% block content %}
<section class="py-5 bg-white border-bottom">
  <div class="container py-3">
    <div class="row align-items-center g-4">
      <div class="col-lg-7">
        <span class="badge bg-primary-subtle text-primary px-3 py-2 rounded-pill mb-3">
          Healthcare & Queue Management
        </span>
        <h1 class="display-5 fw-bold mb-3">Find Trusted Doctors & Book Your Serial</h1>
        <p class="lead text-muted mb-4">
          Browse specialists across departments, book appointments on a dedicated page, and track live queue serials from your dashboard.
        </p>
        <div class="d-flex flex-wrap gap-2">
          <a href="{% url 'doctors_list' %}" class="btn btn-primary btn-lg px-4">Browse Doctors</a>
          {% if not user.is_authenticated %}
            <a href="{% url 'signup' %}" class="btn btn-outline-primary btn-lg px-4">Create Account</a>
          {% else %}
            <a href="{% url 'dashboard' %}" class="btn btn-outline-primary btn-lg px-4">Go to Dashboard</a>
          {% endif %}
        </div>
      </div>
      <div class="col-lg-5">
        <div class="p-4 rounded-4 bg-light border text-center">
          <i class="bi bi-hospital text-primary" style="font-size: 4rem;"></i>
          <h5 class="fw-bold mt-3">Multi-Page Workflow</h5>
          <p class="small text-muted mb-0">
            Home &rarr; Doctors Directory &rarr; Appointment Booking &rarr; Role Dashboard
          </p>
        </div>
      </div>
    </div>
  </div>
</section>
{% endblock %}
""",
}

for relative_path, content in files.items():
    target = BASE_DIR / relative_path
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(content, encoding="utf-8")
    print(f"Created/Updated: {relative_path}")