from django.db import models
from django.contrib.auth.models import User


class Reservation(models.Model):

    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='reservations'
    )

    name = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=20)
    date = models.DateField()
    guest = models.IntegerField()
    special = models.TextField(blank=True, default="")

    def __str__(self):
        return self.name