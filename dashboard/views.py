from django.contrib.auth.decorators import login_required
from django.shortcuts import render

from academics.models import Subject
from attempts.models import Attempt
from questions.models import Question
from quizzes.models import Quiz
from accounts.models import User


@login_required
def teacher_dashboard(request):
    """
    Teacher Dashboard
    """

    total_subjects = Subject.objects.count()

    total_quizzes = Quiz.objects.count()

    total_questions = Question.objects.count()

    total_students = User.objects.filter(
        role="STUDENT"
    ).count()

    total_attempts = Attempt.objects.count()

    published_quizzes = Quiz.objects.filter(
        is_published=True
    ).count()

    unpublished_quizzes = Quiz.objects.filter(
        is_published=False
    ).count()

    recent_quizzes = (
        Quiz.objects
        .select_related("subject")
        .order_by("-created_at")[:5]
    )

    recent_attempts = (
        Attempt.objects
        .select_related(
            "student",
            "quiz",
        )
        .order_by("-start_time")[:5]
    )

    context = {
        "total_subjects": total_subjects,
        "total_quizzes": total_quizzes,
        "total_questions": total_questions,
        "total_students": total_students,
        "total_attempts": total_attempts,
        "published_quizzes": published_quizzes,
        "unpublished_quizzes": unpublished_quizzes,
        "recent_quizzes": recent_quizzes,
        "recent_attempts": recent_attempts,
    }

    return render(
        request,
        "dashboard/teacher_dashboard.html",
        context,
    )