from django.db import models
from django.contrib.auth.models import User

class Customer(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, null=True, blank=True)
    TYPES = [('new','Baru'),('repeat','Tetap')]
    name = models.CharField(max_length=120)
    phone = models.CharField(max_length=30, blank=True)
    ctype = models.CharField(max_length=10, choices=TYPES, default='new')
    def __str__(self): return self.name

class Feedback(models.Model):
    customer = models.ForeignKey(Customer, on_delete=models.SET_NULL, null=True, blank=True)
    date = models.DateField(auto_now_add=True)
    rating = models.PositiveSmallIntegerField(default=5)
    complaint = models.TextField(blank=True)
    suggestion = models.TextField(blank=True)
    def __str__(self):
        return f"Feedback {self.customer} - {self.rating}"