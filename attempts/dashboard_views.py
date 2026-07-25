from django.contrib.auth.decorators import login_required
from django.db.models import Avg
from django.shortcuts import render

from .models import Attempt


@login_required
def student_dashboard(request):
    """
    Student Dashboard
    """

    attempts = (
        Attempt.objects
        .filter(student=request.user)
        .select_related("quiz")
        .order_by("-start_time")
    )

    total_attempts = attempts.count()

    average_percentage = (
        attempts.aggregate(
            Avg("percentage")
        )["percentage__avg"] or 0
    )

    passed_count = sum(
        1
        for attempt in attempts
        if attempt.score >= attempt.quiz.passing_marks
    )

    failed_count = total_attempts - passed_count

    recent_attempts = attempts[:5]

    context = {
        "total_attempts": total_attempts,
        "average_percentage": round(
            average_percentage,
            2,
        ),
        "passed_count": passed_count,
        "failed_count": failed_count,
        "recent_attempts": recent_attempts,
    }

    return render(
        request,
        "attempts/student_dashboard.html",
        context,
    )