from django import forms
from .models import FichaBotox

class FichaBotoxForm(forms.ModelForm):
    class Meta:
        model = FichaBotox
        fields = '__all__'
        widgets = {
            'data_nascimento': forms.DateInput(attrs={'type': 'date'}),
        }