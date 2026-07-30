from django import forms

from .models import Question, Choice


class QuestionForm(forms.ModelForm):
    """
    Form for creating and updating questions.
    """

    class Meta:
        model = Question

        fields = [
            "quiz",
            "question_text",
            "question_type",
            "marks",
            "order",
        ]

        widgets = {
            "question_text": forms.Textarea(
                attrs={
                    "class": "form-control",
                    "rows": 3,
                    "placeholder": "Enter question",
                }
            ),
            "quiz": forms.Select(
                attrs={
                    "class": "form-select"
                }
            ),
            "question_type": forms.Select(
                attrs={
                    "class": "form-select"
                }
            ),
            "marks": forms.NumberInput(
                attrs={
                    "class": "form-control"
                }
            ),
            "order": forms.NumberInput(
                attrs={
                    "class": "form-control"
                }
            ),
        }


class ChoiceForm(forms.ModelForm):
    """
    Form for creating and updating choices.
    """

    class Meta:
        model = Choice

        fields = [
            "choice_text",
            "is_correct",
        ]

        widgets = {
            "choice_text": forms.TextInput(
                attrs={
                    "class": "form-control",
                    "placeholder": "Enter option text",
                }
            ),
            "is_correct": forms.CheckboxInput(
                attrs={
                    "class": "form-check-input"
                }
            ),
        }