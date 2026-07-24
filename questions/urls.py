from django.urls import path

from . import views

app_name = "questions"

urlpatterns = [
    path("", views.question_list, name="list"),

    path(
        "add/",
        views.question_create,
        name="add",
    ),

    path(
        "<int:pk>/edit/",
        views.question_update,
        name="edit",
    ),

    path(
        "<int:pk>/delete/",
        views.question_delete,
        name="delete",
    ),
]