from django import forms
from .models import Task


class TaskForm(forms.ModelForm):
    class Meta:
        model = Task
        fields = ['title', 'description']

        widgets = {
            'title': forms.TextInput(attrs={
                'placeholder': 'Введите название задачи'
            }),
            'description': forms.Textarea(attrs={
                'placeholder': 'Введите описание задачи',
                'rows': 5
            }),
        }
