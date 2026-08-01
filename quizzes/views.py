from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect, render
from accounts.decorators import teacher_required

from .forms import QuizForm
from .models import Quiz


@login_required
@teacher_required
def quiz_list(request):
    """
    Display all quizzes.
    """

    quizzes = Quiz.objects.select_related(
        "subject",
        "created_by"
    )

    return render(
        request,
        "quizzes/quiz_list.html",
        {
            "quizzes": quizzes,
        },
    )


@login_required
@teacher_required
def quiz_create(request):
    """
    Create a new quiz.
    """

    if request.method == "POST":

        form = QuizForm(request.POST)

        if form.is_valid():

            quiz = form.save(commit=False)

            quiz.created_by = request.user

            quiz.save()

            messages.success(
                request,
                "Quiz created successfully."
            )

            return redirect("quizzes:list")

    else:

        form = QuizForm()

    return render(
        request,
        "quizzes/quiz_form.html",
        {
            "form": form,
            "title": "Add Quiz",
        },
    )