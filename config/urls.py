from django.contrib import admin
from django.urls import include, path

urlpatterns = [

    # Admin
    path("admin/", admin.site.urls),

    # Home / Dashboard
    path("", include("dashboard.urls")),

    # Authentication
    path("accounts/", include("accounts.urls")),

    # Academic management
    path("subjects/", include("academics.urls")),

    # Quiz management
    path("quizzes/", include("quizzes.urls")),

    # Question management
    path("questions/", include("questions.urls")),

    # Quiz attempts
    path("attempts/", include("attempts.urls")),

    # Reports and analytics
    path("reports/", include("reports.urls")),
]