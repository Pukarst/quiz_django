from django.urls import path

from . import views

app_name = "questions"

urlpatterns = [

    # ---------------------------
    # Question URLs
    # ---------------------------

    path(
        "",
        views.question_list,
        name="list",
    ),

    path(
        "create/",
        views.question_create,
        name="create",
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


    # ---------------------------
    # Choice URLs
    # ---------------------------

    path(
        "<int:question_id>/choices/",
        views.choice_list,
        name="choice_list",
    ),

    path(
        "<int:question_id>/choices/add/",
        views.choice_create,
        name="choice_add",
    ),

    path(
        "choices/<int:pk>/edit/",
        views.choice_update,
        name="choice_edit",
    ),

    path(
        "choices/<int:pk>/delete/",
        views.choice_delete,
        name="choice_delete",
    ),
]