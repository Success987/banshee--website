
from .models import Inquiry, Project, Task
from django import forms
from .models import Inquiry,Project


class InquiryForm(forms.ModelForm):
    class Meta:
        model = Inquiry
        fields = ['name', 'email', 'phone', 'service', 'message']


        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter customer name'
            }),

            'email': forms.EmailInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter email address'
            }),

            'phone': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter phone number'
            }),

            'service': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter required service'
            }),

            'message': forms.Textarea(attrs={
                'class': 'form-control',
                'placeholder': 'Enter your message',
                'rows': 4
            }),
        }


class ProjectForm(forms.ModelForm):
    class Meta:
        model = Project
        fields = [
            'project_name',
            'client_name',
            'location',
            'description',
            'budget',
            'start_date',
            'end_date',
            'status',
            'progress',
        ]

        widgets = {
            'start_date': forms.DateInput(attrs={'type': 'date'}),
            'end_date': forms.DateInput(attrs={'type': 'date'}),
            'description': forms.Textarea(attrs={'rows': 4}),
        }



class TaskForm(forms.ModelForm):

    class Meta:
        model = Task
        fields = [
            'project',
            'task_name',
            'description',
            'assigned_to',
            'start_date',
            'due_date',
            'status',
        ]

        widgets = {
            'description': forms.Textarea(attrs={
                'rows': 4,
                'placeholder': 'Enter task description'
            }),

            'start_date': forms.DateInput(attrs={
                'type': 'date'
            }),

            'due_date': forms.DateInput(attrs={
                'type': 'date'
            }),

            'task_name': forms.TextInput(attrs={
                'placeholder': 'Enter task name'
            }),

            'assigned_to': forms.TextInput(attrs={
                'placeholder': 'Enter assigned person name'
            }),
        }
