from django.contrib.auth.decorators import login_required
from django.db.models import Avg, Max, Min
from django.shortcuts import get_object_or_404, render

from attempts.models import Attempt
from quizzes.models import Quiz


@login_required
def quiz_report(request, quiz_id):
    quiz = get_object_or_404(Quiz, pk=quiz_id)

    attempts = (
        Attempt.objects
        .filter(quiz=quiz, status=Attempt.Status.SUBMITTED)
        .select_related("student")
        .order_by("-percentage")
    )

    total_attempts = attempts.count()

    average_score = attempts.aggregate(Avg("score"))["score__avg"] or 0
    highest_score = attempts.aggregate(Max("score"))["score__max"] or 0
    lowest_score = attempts.aggregate(Min("score"))["score__min"] or 0

    pass_count = attempts.filter(score__gte=quiz.passing_marks).count()
    fail_count = total_attempts - pass_count

    context = {
        "quiz": quiz,
        "attempts": attempts,
        "total_attempts": total_attempts,
        "average_score": round(average_score, 2),
        "highest_score": highest_score,
        "lowest_score": lowest_score,
        "pass_count": pass_count,
        "fail_count": fail_count,
    }

    return render(request, "reports/quiz_report.html", context)