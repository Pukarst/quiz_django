from django.conf import settings
from django.db import models

from academics.models import Subject


class Quiz(models.Model):
    """
    Quiz Model
    """

    subject = models.ForeignKey(
        Subject,
        on_delete=models.CASCADE,
        related_name="quizzes"
    )

    title = models.CharField(
        max_length=200
    )

    description = models.TextField(
        blank=True
    )

    duration = models.PositiveIntegerField(
        help_text="Duration in minutes"
    )

    total_marks = models.PositiveIntegerField(
        default=0
    )

    passing_marks = models.PositiveIntegerField(
        default=0
    )

    is_published = models.BooleanField(
        default=False
    )

    created_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="created_quizzes"
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    updated_at = models.DateTimeField(
        auto_now=True
    )

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return self.title