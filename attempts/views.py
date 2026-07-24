from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone

from quizzes.models import Quiz
from questions.models import Choice
from .models import Attempt, StudentAnswer


@login_required
def quiz_list(request):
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

    quiz = get_object_or_404(
        Quiz,
        pk=quiz_id,
        is_published=True,
    )

    attempt = Attempt.objects.create(
        student=request.user,
        quiz=quiz,
    )

    return redirect(
        "attempts:take_quiz",
        attempt_id=attempt.id,
    )


@login_required
def take_quiz(request, attempt_id):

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

    if request.method == "POST":

        score = 0

        StudentAnswer.objects.filter(
            attempt=attempt
        ).delete()

        for question in questions:

            choice_id = request.POST.get(
                f"question_{question.id}"
            )

            if not choice_id:
                continue

            selected_choice = Choice.objects.get(
                id=choice_id
            )

            is_correct = selected_choice.is_correct

            marks = question.marks if is_correct else 0

            StudentAnswer.objects.create(
                attempt=attempt,
                question=question,
                selected_choice=selected_choice,
                is_correct=is_correct,
                marks_obtained=marks,
            )

            score += marks

        total_marks = sum(
            q.marks for q in questions
        )

        percentage = (
            score / total_marks * 100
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
        },
    )


@login_required
def quiz_result(request, attempt_id):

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

    return render(
        request,
        "attempts/result.html",
        {
            "attempt": attempt,
            "answers": answers,
        },
    )