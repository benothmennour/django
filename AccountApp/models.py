from django.db import models
from django.contrib.auth.models import AbstractUser
# Create your models here.
from django.core.validators import MinLengthValidator,MaxLengthValidator,RegexValidator
from django.utils import timezone
from django.core.exceptions import ValidationError


class User(AbstractUser):
    user_id =models.CharField(primary_key=True)

    pass

class Doctor(User ):
    license_number =models.CharField(max_length=6,unique=True,validators=[MinLengthValidator(6),MaxLengthValidator(6)])
    phone =models.CharField(max_length=8)
    created_at=models.DateTimeField(auto_now_ad=True)
    updated_at=models.DateTimeField(auto_now_ad=True)

    specialities=models.ManyToManyField(Specialty,related_name="doctors")

number_validator=RegexValidator(regx=r'^\d{8}$', message='thisnumber must contrain 8 digits')

def validate_birth_date(v):
    if v>timezone.localdate():
        raise ValidationError("birth date cannot be valide")




class Patient(Usser ):
    national_id =models.CharField(max_length=8,unique=True,validators=[number_validator])
    phone=models.CharField(max_length=8,validators=[number_validator])    
    birth_date=models.DateField(validators=[validate_birth_date])
    created_at=models.DateTimeField(auto_now_ad=True)
    updated_at=models.DateTimeField(auto_now_ad=True)

class Specialty(models.Model):
    name=models.CharField(max_length=255)
    created_at=models.DateTimeField(auto_now_ad=True)
    updated_at=models.DateTimeField(auto_now_ad=True)

