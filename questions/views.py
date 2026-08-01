from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render
from accounts.decorators import teacher_required


from .forms import QuestionForm, ChoiceForm
from .models import Question, Choice


# --------------------------------------------------
# Question CRUD
# --------------------------------------------------

@login_required
@teacher_required
def question_list(request):
    questions = (
        Question.objects
        .select_related("quiz", "quiz__subject")
        .order_by("quiz", "order")
    )

    return render(
        request,
        "questions/question_list.html",
        {
            "questions": questions,
        },
    )


@login_required
@teacher_required
def question_create(request):
    if request.method == "POST":

        form = QuestionForm(request.POST)

        if form.is_valid():
            question = form.save()

            messages.success(
                request,
                "Question created successfully.",
            )

            return redirect(
                "questions:choice_list",
                question_id=question.id,
            )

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


@login_required
@teacher_required
def question_update(request, pk):
    question = get_object_or_404(Question, pk=pk)

    if request.method == "POST":

        form = QuestionForm(request.POST, instance=question)

        if form.is_valid():
            form.save()

            messages.success(
                request,
                "Question updated successfully.",
            )

            return redirect("questions:list")

    else:
        form = QuestionForm(instance=question)

    return render(
        request,
        "questions/question_form.html",
        {
            "form": form,
            "title": "Edit Question",
        },
    )


@login_required
@teacher_required
def question_delete(request, pk):
    question = get_object_or_404(Question, pk=pk)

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


# --------------------------------------------------
# Choice CRUD
# --------------------------------------------------

@login_required
@teacher_required
def choice_list(request, question_id):
    question = get_object_or_404(Question, pk=question_id)

    choices = question.choices.all()

    return render(
        request,
        "questions/choice_list.html",
        {
            "question": question,
            "choices": choices,
        },
    )


@login_required
@teacher_required
def choice_create(request, question_id):
    question = get_object_or_404(Question, pk=question_id)

    if request.method == "POST":

        form = ChoiceForm(request.POST)

        if form.is_valid():
            choice = form.save(commit=False)

            choice.question = question

            choice.save()

            messages.success(
                request,
                "Choice added successfully.",
            )

            return redirect(
                "questions:choice_list",
                question_id=question.id,
            )

    else:
        form = ChoiceForm()

    return render(
        request,
        "questions/choice_form.html",
        {
            "form": form,
            "question": question,
            "title": "Add Choice",
        },
    )


@login_required
@teacher_required
def choice_update(request, pk):
    choice = get_object_or_404(Choice, pk=pk)

    if request.method == "POST":

        form = ChoiceForm(request.POST, instance=choice)

        if form.is_valid():
            form.save()

            messages.success(
                request,
                "Choice updated successfully.",
            )

            return redirect(
                "questions:choice_list",
                question_id=choice.question.id,
            )

    else:
        form = ChoiceForm(instance=choice)

    return render(
        request,
        "questions/choice_form.html",
        {
            "form": form,
            "question": choice.question,
            "title": "Edit Choice",
        },
    )


@login_required
@teacher_required
def choice_delete(request, pk):
    choice = get_object_or_404(Choice, pk=pk)

    question_id = choice.question.id

    if request.method == "POST":
        choice.delete()

        messages.success(
            request,
            "Choice deleted successfully.",
        )

        return redirect(
            "questions:choice_list",
            question_id=question_id,
        )

    return render(
        request,
        "questions/choice_confirm_delete.html",
        {
            "choice": choice,
        },
    )