from django.db import models
class Promotion(models.Model):
    CHANNELS = [('IG','Instagram'),('TIKTOK','TikTok'),('BUNDLE','Bundling'),('PRICE','Diskon Harga'),('FLYER','Flyer')]
    name = models.CharField(max_length=120)
    channel = models.CharField(max_length=20, choices=CHANNELS)
    budget = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    start_date = models.DateField(); end_date = models.DateField()
    description = models.TextField(blank=True)
    active = models.BooleanField(default=True)
    def __str__(self): return f"{self.name} ({self.channel})"

class PromoEvent(models.Model):
    promotion = models.ForeignKey(Promotion, on_delete=models.CASCADE)
    date = models.DateField()
    impressions = models.PositiveIntegerField(default=0)
    clicks = models.PositiveIntegerField(default=0)
    leads = models.PositiveIntegerField(default=0)
    note = models.TextField(blank=True)
