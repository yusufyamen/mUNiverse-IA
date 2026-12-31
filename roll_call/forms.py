
from django import forms                
from .models import Conference, Committee, Delegation


class ConferenceForm(forms.ModelForm):
    class Meta:
        model = Conference
        fields = ['name']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-input', 'required': True}),
        }
        labels = {'name': 'Conference Name'}


class CommitteeForm(forms.ModelForm):
    
    class Meta:
        model = Committee
        fields = ['conference', 'name']
        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'form-input',
                'placeholder': 'e.g., JCC, ICJ, UNSC',
                'required': True,
            }),
        }
        labels = {
            'name': 'Committee Name',
        }


class DelegationForm(forms.ModelForm):
    
    class Meta:
        model = Delegation
        fields = ['name', 'committee']
        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'form-input',
                'placeholder': 'e.g., United States, France, Red Cross',
                'required': True,
            }),
            'committee': forms.Select(attrs={
                'class': 'form-input',
                'required': True,
            }),
        }
        labels = {
            'name': 'Delegation Name',
            'committee': 'Committee',
        }
