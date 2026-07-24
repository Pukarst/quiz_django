from django.contrib.auth.decorators import login_required
from django.shortcuts import render

from quizzes.models import Quiz


@login_required
def quiz_list(request):
    """
    Display all published quizzes.
    """

    quizzes = (
        Quiz.objects
        .filter(is_published=True)
        .select_related("subject")
    )

    return render(
        request,
        "attempts/quiz_list.html",
        {
            "quizzes": quizzes,
        },
    )