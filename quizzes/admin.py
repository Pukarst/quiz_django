from django.contrib import admin

from .models import Quiz


@admin.register(Quiz)
class QuizAdmin(admin.ModelAdmin):
    list_display = (
        "title",
        "subject",
        "created_by",
        "duration",
        "total_marks",
        "passing_marks",
        "is_published",
    )

    list_filter = (
        "subject",
        "is_published",
    )

    search_fields = (
        "title",
        "subject__name",
    )

    ordering = (
        "-created_at",
    )