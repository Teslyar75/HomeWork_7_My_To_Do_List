from django import forms
from .models import Task


class TaskForm(forms.ModelForm):
    """
    Форма для створення та редагування завдань.
    """
    class Meta:
        model = Task
        fields = ['title', 'time', 'completed', 'category']
        widgets = {
            'title': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Назва завдання'
            }),
            'time': forms.TimeInput(attrs={
                'class': 'form-control',
                'type': 'time'
            }),
            'completed': forms.CheckboxInput(attrs={
                'class': 'form-check-input'
            }),
            'category': forms.Select(attrs={
                'class': 'form-control'
            })
        }
