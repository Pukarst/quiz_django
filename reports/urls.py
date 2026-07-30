from django.urls import path

from . import views
from .leaderboard_views import leaderboard
from .quiz_report_views import quiz_report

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
]