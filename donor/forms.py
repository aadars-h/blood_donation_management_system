from django import forms
from .models import Donation, Request

class DonationForm(forms.ModelForm):
    class Meta:
        model = Donation
        fields = ['blood_group', 'quantity', 'location']

class RequestForm(forms.ModelForm):
    class Meta:
        model = Request
        fields = ['blood_group', 'quantity', 'location']
