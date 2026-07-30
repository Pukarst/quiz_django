from django.urls import path

from . import views
from .leaderboard_views import leaderboard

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
]