from django import forms
from .models import *
class OTMForm(forms.ModelForm):
    class Meta:
        model=OTM
        fields="__all__"
        widgets={
            'title': forms.TextInput(attrs={'class': 'form-control'}),
            'email': forms.EmailInput(attrs={'class': 'form-control'}),
            'phone': forms.TextInput(attrs={'class': 'form-control'}),
            'address': forms.TextInput(attrs={'class': 'form-control'}),
        }
class GuruhForm(forms.ModelForm):
    class Meta:
        model=Guruh
        fields="__all__"
        widgets={
            'name': forms.TextInput(attrs={'class': 'form-control'}),
            'specific': forms.TextInput(attrs={'class': 'form-control'}),
            'otm': forms.Select(attrs={'class': 'form-select'}),
        }
class StudentForm(forms.ModelForm):
    class Meta:
        model=Student
        fields="__all__"
        widgets={
            'name': forms.TextInput(attrs={'class': 'form-control'}),
            'surname': forms.TextInput(attrs={'class': 'form-control'}),
            'email': forms.EmailInput(attrs={'class': 'form-control'}),
            'phone': forms.TextInput(attrs={'class': 'form-control'}),
            'age': forms.NumberInput(attrs={'class': 'form-control'}),
            'guruh': forms.Select(attrs={'class': 'form-select'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': 4}),
        }
