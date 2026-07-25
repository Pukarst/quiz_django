from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path(
        "admin/",
        admin.site.urls,
    ),

    path(
        "dashboard/",
        include("dashboard.urls"),
    ),

    path(
        "accounts/",
        include("accounts.urls"),
    ),

    path(
        "academics/",
        include("academics.urls"),
    ),

    path(
        "quizzes/",
        include("quizzes.urls"),
    ),

    path(
        "questions/",
        include("questions.urls"),
    ),

    path(
        "attempts/",
        include("attempts.urls"),
    ),
]