from django import forms 
from .models import Task 

class TodoForm(forms.ModelForm):
    class Meta:
        model = Task
        fields = ['title', 'description', 'priority', 'due_date', 'task_type']
        widgets = {
            'due_date': forms.DateInput(attrs={'type': 'date'}),
            'description': forms.Textarea(attrs={'rows': 3}),
            'task_type': forms.Select(choices=Task.TASK_TYPE_CHOICES),
        }