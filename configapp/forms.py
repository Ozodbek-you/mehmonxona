from django import forms
from .models import Users, Employee, Rooms, Deal
from django.core.exceptions import ValidationError
import re

class UsersForm(forms.ModelForm):
    class Meta:
        model = Users
        fields = '__all__'
        widgets = {
            'name': forms.TextInput(attrs={"class": "form-control"}),
            'surname': forms.TextInput(attrs={"class": "form-control"}),
            'phone': forms.TextInput(attrs={"class": "form-control"}),
            'is_activ': forms.CheckboxInput(attrs={"class": "form-check-input"}),
            'seria_id': forms.TextInput(attrs={"class": "form-control"})
        }

    def clean_phone(self):
        phone = self.cleaned_data['phone']
        pattern = re.compile(r'^\+?\d{9,15}$')
        if not pattern.match(str(phone)):
            raise ValidationError("Telefon raqami noto'g'ri formatda.")
        return phone

class EmployeeForm(forms.ModelForm):
    class Meta:
        model = Employee
        fields = '__all__'
        widgets = {
            'name': forms.TextInput(attrs={"class": "form-control"}),
            'surname': forms.TextInput(attrs={"class": "form-control"}),
            'address': forms.TextInput(attrs={"class": "form-control"}),
            'email': forms.EmailInput(attrs={"class": "form-control"}),
            'phone': forms.TextInput(attrs={"class": "form-control"}),
            'seria_id': forms.TextInput(attrs={"class": "form-control"})
        }

    def clean_phone(self):
        phone = self.cleaned_data['phone']
        pattern = re.compile(r'^\+?\d{9,15}$')
        if not pattern.match(str(phone)):
            raise ValidationError("Telefon raqami noto'g'ri formatda.")
        return phone

    def clean_email(self):
        email = self.cleaned_data['email']
        if not re.match(r'^[^@\s]+@[^@\s]+\.[^@\s]+$', email):
            raise ValidationError("Email noto'g'ri formatda.")
        return email

class RoomsForm(forms.ModelForm):
    class Meta:
        model = Rooms
        fields = '__all__'
        widgets = {
            'title': forms.TextInput(attrs={"class": "form-control"}),
            'id_room_size': forms.Select(attrs={"class": "form-control"}),
            'price': forms.NumberInput(attrs={"class": "form-control"}),
            'id_room_type': forms.Select(attrs={"class": "form-control"}),
            'id_employee': forms.Select(attrs={"class": "form-control"}),
            'is_active': forms.CheckboxInput(attrs={"class": "form-check-input"}),
        }

class DealForm(forms.ModelForm):
    class Meta:
        model = Deal
        fields = '__all__'
        widgets = {
            'id_user': forms.Select(attrs={"class": "form-control"}),
            'id_room': forms.Select(attrs={"class": "form-control"}),
            'start_time': forms.DateTimeInput(attrs={"class": "form-control", "type": "datetime-local"}),
            'end_time': forms.DateTimeInput(attrs={"class": "form-control", "type": "datetime-local"}),
        }