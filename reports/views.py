from django.contrib.auth.decorators import login_required
from django.db.models import Avg, Max, Min
from django.shortcuts import render
from accounts.decorators import teacher_required


from attempts.models import Attempt
from quizzes.models import Quiz
from accounts.models import User


@login_required
@teacher_required
def report_dashboard(request):
    """
    Main analytics dashboard for teachers/admins.
    """

    attempts = Attempt.objects.select_related(
        "student",
        "quiz"
    )

    total_attempts = attempts.count()

    total_students = User.objects.filter(
        role="STUDENT"
    ).count()

    total_quizzes = Quiz.objects.count()

    average_score = attempts.aggregate(
        Avg("score")
    )["score__avg"] or 0

    highest_score = attempts.aggregate(
        Max("score")
    )["score__max"] or 0

    lowest_score = attempts.aggregate(
        Min("score")
    )["score__min"] or 0

    pass_count = sum(
        1
        for attempt in attempts
        if attempt.score >= attempt.quiz.passing_marks
    )

    fail_count = total_attempts - pass_count

    recent_attempts = attempts.order_by(
        "-start_time"
    )[:10]

    # ---------------------------
    # Chart data
    # ---------------------------

    chart_labels = []
    chart_scores = []

    for attempt in recent_attempts:
        chart_labels.append(
            attempt.quiz.title
        )
        chart_scores.append(attempt.score)

    context = {
        "total_attempts": total_attempts,
        "total_students": total_students,
        "total_quizzes": total_quizzes,
        "average_score": round(average_score, 2),
        "highest_score": highest_score,
        "lowest_score": lowest_score,
        "pass_count": pass_count,
        "fail_count": fail_count,
        "recent_attempts": recent_attempts,
        "chart_labels": chart_labels,
        "chart_scores": chart_scores,
    }

    return render(
        request,
        "reports/report_dashboard.html",
        context,
    )