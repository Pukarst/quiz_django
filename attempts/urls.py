from django.urls import path

from . import views

app_name = "attempts"

urlpatterns = [

    path(
        "",
        views.quiz_list,
        name="quiz_list",
    ),

    path(
        "start/<int:quiz_id>/",
        views.start_quiz,
        name="start_quiz",
    ),

    path(
        "take/<int:attempt_id>/",
        views.take_quiz,
        name="take_quiz",
    ),

    path(
        "result/<int:attempt_id>/",
        views.quiz_result,
        name="result",
    ),

]