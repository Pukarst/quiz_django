from django.contrib import messages
from django.shortcuts import redirect, render

from .forms import QuestionForm
from .models import Question


def question_list(request):
    questions = Question.objects.select_related(
        "quiz",
        "quiz__subject",
    )

    return render(
        request,
        "questions/question_list.html",
        {
            "questions": questions,
        },
    )


def question_create(request):
    if request.method == "POST":
        form = QuestionForm(request.POST)

        if form.is_valid():
            form.save()

            messages.success(
                request,
                "Question created successfully.",
            )

            return redirect("questions:list")

    else:
        form = QuestionForm()

    return render(
        request,
        "questions/question_form.html",
        {
            "form": form,
            "title": "Add Question",
        },
    )