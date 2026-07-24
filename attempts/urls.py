from django.urls import path

from . import views

app_name = "attempts"

urlpatterns = [
    path(
        "",
        views.quiz_list,
        name="quiz_list",
    ),
]