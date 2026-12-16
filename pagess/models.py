from django.db import models

class Hero(models.Model):
    image=models.ImageField()

class Menu(models.Model):
    name=models.CharField(max_length=100)
    price=models.IntegerField()
    ingredients=models.CharField(max_length=100)

    def __str__(self):
        return self.name

class Main_course(models.Model):
    name=models.CharField(max_length=100)
    price=models.IntegerField()
    ingredients=models.CharField(max_length=100)

    def __str__(self):
        return self.name

class Chef_special(models.Model):
    name=models.CharField(max_length=100)
    price=models.IntegerField()
    ingredients=models.CharField(max_length=100)

    def __str__(self):
        return self.name

class Dessert(models.Model):
    name=models.CharField(max_length=100)
    price=models.IntegerField()
    ingredients=models.CharField(max_length=100)

    def __str__(self):
        return self.name


class Reservation(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.IntegerField()
    date = models.DateField()
    guest = models.IntegerField()
    special = models.TextField(blank=True, default="")

    def __str__(self):
        return self.name