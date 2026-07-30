from django.contrib.auth.decorators import login_required
from django.shortcuts import render

from attempts.models import Attempt


@login_required
def leaderboard(request):
    """
    Overall leaderboard based on percentage.
    """

    leaderboard_data = (
        Attempt.objects
        .select_related("student", "quiz")
        .filter(status=Attempt.Status.SUBMITTED)
        .order_by("-percentage", "-score", "start_time")
    )

    return render(
        request,
        "reports/leaderboard.html",
        {
            "leaderboard_data": leaderboard_data,
        },
    )