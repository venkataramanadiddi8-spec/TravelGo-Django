from django.db import models

class Booking(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=15)
    destination = models.CharField(max_length=50)
    travel_date = models.DateField()
    travellers = models.PositiveIntegerField()
    message = models.TextField(blank=True)
    def __str__(self):
        return f"{self.name} - {self.destination}"
# Create your models here.
