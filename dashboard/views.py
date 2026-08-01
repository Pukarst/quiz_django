from django.contrib.auth.decorators import login_required
from django.shortcuts import render

from accounts.decorators import teacher_required, student_required
from django.db.models import Avg

from academics.models import Subject
from attempts.models import Attempt
from questions.models import Question
from quizzes.models import Quiz
from accounts.models import User


# ========================================
# Home / Landing Page
# ========================================

def home(request):
    """
    Public landing page
    """

    return render(request, "dashboard/home.html")


# ========================================
# Teacher Dashboard
# ========================================

@login_required
@teacher_required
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


# ========================================
# Student Dashboard
# ========================================

@login_required
@student_required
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

    passed_count = sum(
        1
        for attempt in attempts
        if attempt.score >= attempt.quiz.passing_marks
    )

    failed_count = total_attempts - passed_count

    average_score = (
        attempts.aggregate(Avg("score"))["score__avg"]
        or 0
    )

    recent_attempts = attempts[:5]

    context = {
        "total_attempts": total_attempts,
        "passed_count": passed_count,
        "failed_count": failed_count,
        "average_score": round(average_score, 2),
        "recent_attempts": recent_attempts,
    }

    return render(
        request,
        "dashboard/student_dashboard.html",
        context,
    )