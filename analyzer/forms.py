
from django import forms
from .models import Appliance
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm


class ApplianceForm(forms.ModelForm):

    class Meta:
        model = Appliance
        fields = [
            'name',
            'power_rating',
            'hours_used_per_day'
        ]


class RegisterForm(UserCreationForm):

    email = forms.EmailField(required=True)

    class Meta:
        model = User

        fields = [
            'username',
            'email',
            'password1',
            'password2'
        ]

    def save(self, commit=True):
        user = super().save(commit=False)
        user.email = self.cleaned_data['email']
        if commit:
            user.save()
        return user


class MonthlyUsageForm(forms.Form):
    year = forms.IntegerField(
        min_value=2020,
        max_value=2100,
        label="Year"
    )

    month = forms.IntegerField(
        min_value=1,
        max_value=12,
        label="Month (1-12)"
    )