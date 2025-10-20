from django.db import models
class Area(models.Model):
    name = models.CharField(max_length=120)
    region = models.CharField(max_length=120, blank=True)
    def __str__(self): return self.name

class Reseller(models.Model):
    name = models.CharField(max_length=120)
    phone = models.CharField(max_length=30, blank=True)
    area = models.ForeignKey(Area, on_delete=models.SET_NULL, null=True)
    def __str__(self): return self.name
