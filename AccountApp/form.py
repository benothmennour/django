from django.contrib.auth.forms import UserCreationForm
from django import forms
from .models import Patient

class InscriptionPatientForm(UserCreationForm):
    class Meta:
        model=Patient
        fields=['username','email','national_id','first_name','last_name','birth_date','phone_number']
        labels={
            'national_id':'Identifiant National',
        }
        widgets={
            'birth_date':forms.DateInput(attrs={'type':'date'}),
        }
