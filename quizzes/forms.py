from django import forms

from .models import Quiz


class QuizForm(forms.ModelForm):
    """
    Form for creating and updating quizzes.
    """

    class Meta:
        model = Quiz

        fields = [
            "subject",
            "title",
            "description",
            "duration",
            "total_marks",
            "passing_marks",
            "is_published",
        ]

        widgets = {
            "subject": forms.Select(
                attrs={
                    "class": "form-select",
                }
            ),

            "title": forms.TextInput(
                attrs={
                    "class": "form-control",
                    "placeholder": "Quiz Title",
                }
            ),

            "description": forms.Textarea(
                attrs={
                    "class": "form-control",
                    "rows": 4,
                    "placeholder": "Description",
                }
            ),

            "duration": forms.NumberInput(
                attrs={
                    "class": "form-control",
                    "placeholder": "Duration in minutes",
                }
            ),

            "total_marks": forms.NumberInput(
                attrs={
                    "class": "form-control",
                    "placeholder": "Total Marks",
                }
            ),

            "passing_marks": forms.NumberInput(
                attrs={
                    "class": "form-control",
                    "placeholder": "Passing Marks",
                }
            ),

            "is_published": forms.CheckboxInput(
                attrs={
                    "class": "form-check-input",
                }
            ),
        }