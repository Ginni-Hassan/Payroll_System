from django import forms
from django.core.exceptions import ValidationError
from decimal import Decimal
import re
from .models import Payroll, Contact


class PayrollForm(forms.ModelForm):
    class Meta:
        model = Payroll
        fields = ['payroll_name', 'dep_name', 'phone', 'salary']
        widgets = {
            'payroll_name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Payroll Name'}),
            'dep_name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Dep name'}),
            'phone': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Phone'}),
            'salary': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'Salary', 'step': '0.01'}),
        }

    def clean_payroll_name(self):
        return self.cleaned_data['payroll_name'].strip()

    def clean_dep_name(self):
        return self.cleaned_data['dep_name'].strip()

    def clean_phone(self):
        phone = self.cleaned_data['phone'].strip()
        if not re.fullmatch(r'[0-9+\-() ]{7,20}', phone):
            raise ValidationError('Enter a valid phone number.')
        return phone

    def clean_salary(self):
        salary = self.cleaned_data['salary']
        if salary < Decimal('0'):
            raise ValidationError('Salary cannot be negative.')
        return salary


class ContactForm(forms.ModelForm):
    class Meta:
        model = Contact
        fields = ['first_name', 'last_name', 'contact_number', 'email']
        widgets = {
            'first_name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'FNAME'}),
            'last_name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'LNAME'}),
            'contact_number': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Contact number'}),
            'email': forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'Email'}),
        }

    def clean_first_name(self):
        return self.cleaned_data['first_name'].strip()

    def clean_last_name(self):
        return self.cleaned_data['last_name'].strip()

    def clean_contact_number(self):
        contact_number = self.cleaned_data['contact_number'].strip()
        if not re.fullmatch(r'[0-9+\-() ]{7,20}', contact_number):
            raise ValidationError('Enter a valid contact number.')
        return contact_number
