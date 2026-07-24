from django.conf import settings
from django.db import models

from quizzes.models import Quiz
from questions.models import Question, Choice


class Attempt(models.Model):
    """
    Stores a student's attempt for a quiz.
    """

    class Status(models.TextChoices):
        IN_PROGRESS = "IN_PROGRESS", "In Progress"
        SUBMITTED = "SUBMITTED", "Submitted"

    student = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="attempts",
    )

    quiz = models.ForeignKey(
        Quiz,
        on_delete=models.CASCADE,
        related_name="attempts",
    )

    start_time = models.DateTimeField(
        auto_now_add=True,
    )

    end_time = models.DateTimeField(
        blank=True,
        null=True,
    )

    score = models.PositiveIntegerField(
        default=0,
    )

    percentage = models.FloatField(
        default=0,
    )

    status = models.CharField(
        max_length=20,
        choices=Status.choices,
        default=Status.IN_PROGRESS,
    )

    class Meta:
        ordering = ["-start_time"]

    def __str__(self):
        return f"{self.student.username} - {self.quiz.title}"


class StudentAnswer(models.Model):
    """
    Stores a student's answer for a question.
    """

    attempt = models.ForeignKey(
        Attempt,
        on_delete=models.CASCADE,
        related_name="answers",
    )

    question = models.ForeignKey(
        Question,
        on_delete=models.CASCADE,
    )

    selected_choice = models.ForeignKey(
    Choice,
    on_delete=models.SET_NULL,
    null=True,
    blank=True,
    related_name="student_answers",
)

    is_correct = models.BooleanField(
        default=False,
    )

    marks_obtained = models.PositiveIntegerField(
        default=0,
    )

    def __str__(self):
        return f"{self.attempt.student.username} - {self.question.question_text}"