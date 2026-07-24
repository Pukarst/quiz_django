from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render

from .forms import SubjectForm
from .models import Subject


@login_required
def subject_list(request):
    """
    Display all subjects.
    """

    subjects = Subject.objects.all()

    return render(
        request,
        "academics/subject_list.html",
        {
            "subjects": subjects,
        },
    )


@login_required
def subject_create(request):
    """
    Create a new subject.
    """

    if request.method == "POST":
        form = SubjectForm(request.POST)

        if form.is_valid():
            form.save()

            messages.success(
                request,
                "Subject created successfully.",
            )

            return redirect("academics:subject_list")

    else:
        form = SubjectForm()

    return render(
        request,
        "academics/subject_form.html",
        {
            "form": form,
            "title": "Add Subject",
        },
    )


@login_required
def subject_update(request, pk):
    """
    Update an existing subject.
    """

    subject = get_object_or_404(Subject, pk=pk)

    if request.method == "POST":
        form = SubjectForm(
            request.POST,
            instance=subject,
        )

        if form.is_valid():
            form.save()

            messages.success(
                request,
                "Subject updated successfully.",
            )

            return redirect("academics:subject_list")

    else:
        form = SubjectForm(instance=subject)

    return render(
        request,
        "academics/subject_form.html",
        {
            "form": form,
            "title": "Edit Subject",
        },
    )


@login_required
def subject_delete(request, pk):
    """
    Delete a subject.
    """

    subject = get_object_or_404(
        Subject,
        pk=pk,
    )

    if request.method == "POST":
        subject.delete()

        messages.success(
            request,
            "Subject deleted successfully.",
        )

        return redirect("academics:subject_list")

    return render(
        request,
        "academics/subject_confirm_delete.html",
        {
            "subject": subject,
        },
    )