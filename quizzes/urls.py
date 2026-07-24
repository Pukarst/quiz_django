from django.urls import path

from . import views

app_name = "quizzes"

urlpatterns = [
    path(
        "",
        views.quiz_list,
        name="list",
    ),

    path(
        "add/",
        views.quiz_create,
        name="add",
    ),
]