from django.contrib import messages
from django.shortcuts import redirect


def teacher_required(view_func):
    def wrapper(request, *args, **kwargs):

        if request.user.is_authenticated and request.user.role == "TEACHER":
            return view_func(request, *args, **kwargs)

        messages.error(
            request,
            "You do not have permission to access this page."
        )

        return redirect("dashboard:home")

    return wrapper


def student_required(view_func):
    def wrapper(request, *args, **kwargs):

        if request.user.is_authenticated and request.user.role == "STUDENT":
            return view_func(request, *args, **kwargs)

        messages.error(
            request,
            "You do not have permission to access this page."
        )

        return redirect("dashboard:home")

    return wrapper