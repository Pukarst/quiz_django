from django.contrib import messages
from django.contrib.auth import login, logout
from django.shortcuts import redirect, render

from .forms import UserLoginForm, UserRegistrationForm


def register_view(request):
    """
    Register a new user.
    """

    if request.user.is_authenticated:
        return redirect("dashboard:home")

    if request.method == "POST":
        form = UserRegistrationForm(request.POST)

        if form.is_valid():
            user = form.save()

            login(request, user)

            messages.success(
                request,
                "Account created successfully!"
            )

            return redirect("dashboard:home")

    else:
        form = UserRegistrationForm()

    return render(
        request,
        "accounts/register.html",
        {
            "form": form
        }
    )


def login_view(request):
    """
    Login existing user.
    """

    if request.user.is_authenticated:
        return redirect("dashboard:home")

    form = UserLoginForm(request, data=request.POST or None)

    if request.method == "POST":

        if form.is_valid():
            login(request, form.get_user())

            messages.success(
                request,
                "Welcome back!"
            )

            return redirect("dashboard:home")

    return render(
        request,
        "accounts/login.html",
        {
            "form": form
        }
    )


def logout_view(request):
    """
    Logout user.
    """

    logout(request)

    messages.success(
        request,
        "Logged out successfully."
    )

    return redirect("dashboard:home")