from django.db import models

# Create your models here.
class Appointment(models.Model):
    reason =models.TextField()
    prescription = models.FileField(blank=True,upload_to='prescriptions/')

    class Status(models.TextChoices):
        PENDING="PENDING","En attente"
        CONFIRMED="CONFIRMED","Confirmé"
        CANCELED="CANCELED","Annulé"
    status =models.CharField(max_length=10,choices=Status.choices,default=Status.PENDING)
