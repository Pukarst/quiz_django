from functools import wraps

from django.contrib import messages
from django.shortcuts import redirect


def teacher_required(view_func):
    """
    Allow only teachers and admins.
    """

    @wraps(view_func)
    def wrapper(request, *args, **kwargs):

        if (
            request.user.is_authenticated
            and request.user.role in ["TEACHER", "ADMIN"]
        ):
            return view_func(request, *args, **kwargs)

        messages.error(
            request,
            "You are not authorized to access this page."
        )

        return redirect("dashboard:home")

    return wrapper


def student_required(view_func):
    """
    Allow only students.
    """

    @wraps(view_func)
    def wrapper(request, *args, **kwargs):

        if (
            request.user.is_authenticated
            and request.user.role == "STUDENT"
        ):
            return view_func(request, *args, **kwargs)

        messages.error(
            request,
            "You are not authorized to access this page."
        )

        return redirect("dashboard:home")

    return wrapper