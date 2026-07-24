from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone

from quizzes.models import Quiz
from .models import Attempt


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


@login_required
def start_quiz(request, quiz_id):
    """
    Create a new attempt and redirect to the quiz page.
    """

    quiz = get_object_or_404(
        Quiz,
        pk=quiz_id,
        is_published=True,
    )

    attempt = Attempt.objects.create(
        student=request.user,
        quiz=quiz,
        start_time=timezone.now(),
    )

    return redirect(
        "attempts:take_quiz",
        attempt_id=attempt.id,
    )


@login_required
def take_quiz(request, attempt_id):
    """
    Display all questions for a quiz attempt.
    """

    attempt = get_object_or_404(
        Attempt,
        pk=attempt_id,
        student=request.user,
    )

    questions = (
        attempt.quiz.questions
        .prefetch_related("choices")
        .order_by("order")
    )

    return render(
        request,
        "attempts/take_quiz.html",
        {
            "attempt": attempt,
            "questions": questions,
        },
    )