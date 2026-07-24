from django.contrib import admin

from .models import Choice, Question


class ChoiceInline(admin.TabularInline):
    model = Choice
    extra = 4
    min_num = 2


@admin.register(Question)
class QuestionAdmin(admin.ModelAdmin):
    list_display = (
        "question_text",
        "quiz",
        "question_type",
        "marks",
        "order",
    )

    list_filter = (
        "quiz",
        "question_type",
    )

    search_fields = (
        "question_text",
    )

    ordering = (
        "quiz",
        "order",
    )

    inlines = [
        ChoiceInline,
    ]