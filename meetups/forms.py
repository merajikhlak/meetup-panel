from django import forms
from .models import participant
from django import forms


class RegistrationForm(forms.ModelForm):
    class  Meta:
      model = participant
      fields = ['email']