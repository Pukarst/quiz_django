from django.urls import path

from . import views
from .leaderboard_views import leaderboard
from .quiz_report_views import quiz_report
from .pdf_views import export_quiz_report_pdf

app_name = "reports"

urlpatterns = [

    path(
        "",
        views.report_dashboard,
        name="dashboard",
    ),

    path(
        "leaderboard/",
        leaderboard,
        name="leaderboard",
    ),

    path(
    "quiz/<int:quiz_id>/",
    quiz_report,
    name="quiz_report",
    ),

    path(
    "quiz/<int:quiz_id>/pdf/",
    export_quiz_report_pdf,
    name="quiz_report_pdf",
    ),
]