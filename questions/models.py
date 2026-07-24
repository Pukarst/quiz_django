from django.db import models

from quizzes.models import Quiz


class Question(models.Model):
    """
    Question model for quizzes.
    """

    class QuestionType(models.TextChoices):
        MCQ = "MCQ", "Multiple Choice"
        TRUE_FALSE = "TF", "True / False"

    quiz = models.ForeignKey(
        Quiz,
        on_delete=models.CASCADE,
        related_name="questions"
    )

    question_text = models.TextField()

    question_type = models.CharField(
        max_length=10,
        choices=QuestionType.choices,
        default=QuestionType.MCQ
    )

    marks = models.PositiveIntegerField(
        default=1
    )

    order = models.PositiveIntegerField(
        default=1,
        help_text="Question order in the quiz"
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    class Meta:
        ordering = ["order"]

    def __str__(self):
        return self.question_text[:50]


class Choice(models.Model):
    """
    Choices for each question.
    """

    question = models.ForeignKey(
        Question,
        on_delete=models.CASCADE,
        related_name="choices"
    )

    choice_text = models.CharField(
        max_length=255
    )

    is_correct = models.BooleanField(
        default=False
    )

    def __str__(self):
        return self.choice_text