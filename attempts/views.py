## `attempts/views.py`
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone

from accounts.decorators import student_required
from quizzes.models import Quiz
from questions.models import Choice
from .models import Attempt, StudentAnswer


# ========================================
# Quiz List
# ========================================

@login_required
@student_required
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


# ========================================
# Start Quiz
# ========================================

@login_required
@student_required
def start_quiz(request, quiz_id):
    """
    Start a quiz for the logged-in student.

    - Prevent multiple submitted attempts.
    - Continue unfinished attempt if it exists.
    """

    quiz = get_object_or_404(
        Quiz,
        pk=quiz_id,
        is_published=True,
    )

    # Check if already submitted
    submitted_attempt = Attempt.objects.filter(
        student=request.user,
        quiz=quiz,
        status=Attempt.Status.SUBMITTED,
    ).first()

    if submitted_attempt:

        messages.warning(
            request,
            "You have already completed this quiz."
        )

        return redirect(
            "attempts:result",
            attempt_id=submitted_attempt.id,
        )

    # Continue unfinished attempt if it exists
    attempt = Attempt.objects.filter(
        student=request.user,
        quiz=quiz,
        status=Attempt.Status.IN_PROGRESS,
    ).first()

    # Create a new attempt if none exists
    if not attempt:

        attempt = Attempt.objects.create(
            student=request.user,
            quiz=quiz,
        )

    return redirect(
        "attempts:take_quiz",
        attempt_id=attempt.id,
    )


# ========================================
# Take Quiz
# ========================================

@login_required
@student_required
def take_quiz(request, attempt_id):
    """
    Display quiz questions and process submission.
    Includes server-side timer protection.
    """

    attempt = get_object_or_404(
        Attempt,
        pk=attempt_id,
        student=request.user,
    )

    # Prevent reopening a submitted quiz
    if attempt.status == Attempt.Status.SUBMITTED:

        messages.info(
            request,
            "This quiz has already been submitted."
        )

        return redirect(
            "attempts:result",
            attempt_id=attempt.id,
        )

    questions = (
        attempt.quiz.questions
        .prefetch_related("choices")
        .order_by("order")
    )

    # ========================================
    # Server-side Timer
    # ========================================

    duration_seconds = attempt.quiz.duration * 60

    elapsed_seconds = int(
        (
            timezone.now() -
            attempt.start_time
        ).total_seconds()
    )

    remaining_seconds = max(
        0,
        duration_seconds - elapsed_seconds,
    )

    # Auto-submit if time expired
    if remaining_seconds == 0:

        attempt.status = Attempt.Status.SUBMITTED
        attempt.end_time = timezone.now()
        attempt.score = 0
        attempt.percentage = 0

        attempt.save()

        messages.error(
            request,
            "Time is up. Your quiz has been submitted automatically."
        )

        return redirect(
            "attempts:result",
            attempt_id=attempt.id,
        )

    # ========================================
    # Submit Quiz
    # ========================================

    if request.method == "POST":

        score = 0

        # Remove any previous answers
        StudentAnswer.objects.filter(
            attempt=attempt
        ).delete()

        for question in questions:

            choice_id = request.POST.get(
                f"question_{question.id}"
            )

            if not choice_id:
                continue

            selected_choice = get_object_or_404(
                Choice,
                id=choice_id,
                question=question,
            )

            is_correct = selected_choice.is_correct

            marks = (
                question.marks
                if is_correct
                else 0
            )

            StudentAnswer.objects.create(
                attempt=attempt,
                question=question,
                selected_choice=selected_choice,
                is_correct=is_correct,
                marks_obtained=marks,
            )

            score += marks

        total_marks = sum(
            question.marks
            for question in questions
        )

        percentage = (
            round(
                (score / total_marks) * 100,
                2,
            )
            if total_marks > 0
            else 0
        )

        attempt.score = score
        attempt.percentage = percentage
        attempt.status = Attempt.Status.SUBMITTED
        attempt.end_time = timezone.now()

        attempt.save()

        messages.success(
            request,
            "Quiz submitted successfully."
        )

        return redirect(
            "attempts:result",
            attempt_id=attempt.id,
        )

    return render(
        request,
        "attempts/take_quiz.html",
        {
            "attempt": attempt,
            "questions": questions,
            "remaining_seconds": remaining_seconds,
        },
    )


# ========================================
# Quiz Result
# ========================================

@login_required
@student_required
def quiz_result(request, attempt_id):
    """
    Display the result of a quiz attempt.
    """

    attempt = get_object_or_404(
        Attempt,
        pk=attempt_id,
        student=request.user,
    )

    answers = (
        attempt.answers
        .select_related(
            "question",
            "selected_choice",
        )
    )

    passed = (
        attempt.score >=
        attempt.quiz.passing_marks
    )

    total_questions = (
        attempt.quiz.questions.count()
    )

    correct_answers = (
        answers.filter(
            is_correct=True
        ).count()
    )

    wrong_answers = (
        total_questions -
        correct_answers
    )

    return render(
        request,
        "attempts/result.html",
        {
            "attempt": attempt,
            "answers": answers,
            "passed": passed,
            "correct_answers": correct_answers,
            "wrong_answers": wrong_answers,
            "total_questions": total_questions,
        },
    )

