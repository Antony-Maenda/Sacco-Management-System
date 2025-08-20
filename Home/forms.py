from django import forms
from Home.models import Saving, Loan, Share, Dividend, Contact

# Simple form for saving money
class SavingForm(forms.ModelForm):
    class Meta:
        model = Saving
        fields = ['amount']
        widgets = {
            'amount': forms.NumberInput(attrs={'class': 'form-control'})
        }


# Simple form for loan request
class LoanForm(forms.ModelForm):
    class Meta:
        model = Loan
        fields = ['amount', 'purpose']
        widgets = {
            'amount': forms.NumberInput(attrs={'class': 'form-control'}),
            'purpose': forms.TextInput(attrs={'class': 'form-control'}),
        }

class ContactForm(forms.ModelForm):
    class Meta:
        model = Contact
        fields = ['name', 'title', 'email', 'message']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control'}),
            'title': forms.TextInput(attrs={'class': 'form-control'}),
            'email': forms.EmailInput(attrs={'class': 'form-control'}),
            'message': forms.Textarea(attrs={'class': 'form-control', 'rows': 4}),
        }