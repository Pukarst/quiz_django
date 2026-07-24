from django import forms
from django.forms import inlineformset_factory

from .models import Choice, Question


class QuestionForm(forms.ModelForm):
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
            "quiz": forms.Select(
                attrs={"class": "form-select"}
            ),
            "question_text": forms.Textarea(
                attrs={
                    "class": "form-control",
                    "rows": 4,
                    "placeholder": "Enter question",
                }
            ),
            "question_type": forms.Select(
                attrs={"class": "form-select"}
            ),
            "marks": forms.NumberInput(
                attrs={
                    "class": "form-control",
                    "min": 1,
                }
            ),
            "order": forms.NumberInput(
                attrs={
                    "class": "form-control",
                    "min": 1,
                }
            ),
        }


class ChoiceForm(forms.ModelForm):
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
                    "placeholder": "Enter choice",
                }
            ),
            "is_correct": forms.CheckboxInput(
                attrs={
                    "class": "form-check-input",
                }
            ),
        }


ChoiceFormSet = inlineformset_factory(
    Question,
    Choice,
    form=ChoiceForm,
    extra=4,
    min_num=4,
    validate_min=True,
    can_delete=False,
)