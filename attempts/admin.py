from django.contrib import admin

from .models import Attempt, StudentAnswer


@admin.register(Attempt)
class AttemptAdmin(admin.ModelAdmin):
    list_display = (
        "student",
        "quiz",
        "score",
        "percentage",
        "status",
        "start_time",
    )

    list_filter = (
        "status",
        "quiz",
    )

    search_fields = (
        "student__username",
        "quiz__title",
    )


@admin.register(StudentAnswer)
class StudentAnswerAdmin(admin.ModelAdmin):
    list_display = (
        "attempt",
        "question",
        "selected_choice",
        "is_correct",
        "marks_obtained",
    )

    list_filter = (
        "is_correct",
    )