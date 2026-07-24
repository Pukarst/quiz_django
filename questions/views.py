from django.contrib import messages
from django.shortcuts import get_object_or_404, redirect, render

from .forms import ChoiceFormSet, QuestionForm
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
        formset = ChoiceFormSet(request.POST)

        if form.is_valid() and formset.is_valid():
            question = form.save()

            choices = formset.save(commit=False)

            for choice in choices:
                choice.question = question
                choice.save()

            messages.success(
                request,
                "Question created successfully.",
            )

            return redirect("questions:list")

    else:
        form = QuestionForm()
        formset = ChoiceFormSet()

    return render(
        request,
        "questions/question_form.html",
        {
            "form": form,
            "formset": formset,
            "title": "Add Question",
        },
    )


def question_update(request, pk):
    question = get_object_or_404(Question, pk=pk)

    if request.method == "POST":
        form = QuestionForm(request.POST, instance=question)
        formset = ChoiceFormSet(
            request.POST,
            instance=question,
        )

        if form.is_valid() and formset.is_valid():
            form.save()
            formset.save()

            messages.success(
                request,
                "Question updated successfully.",
            )

            return redirect("questions:list")

    else:
        form = QuestionForm(instance=question)
        formset = ChoiceFormSet(instance=question)

    return render(
        request,
        "questions/question_form.html",
        {
            "form": form,
            "formset": formset,
            "title": "Edit Question",
        },
    )


def question_delete(request, pk):
    question = get_object_or_404(
        Question,
        pk=pk,
    )

    if request.method == "POST":
        question.delete()

        messages.success(
            request,
            "Question deleted successfully.",
        )

        return redirect("questions:list")

    return render(
        request,
        "questions/question_confirm_delete.html",
        {
            "question": question,
        },
    )