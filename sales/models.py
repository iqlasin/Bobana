from django.db import models
from catalog.models import Product
from distribution.models import Area, Reseller
from promotion.models import Promotion

class Sale(models.Model):
    date = models.DateField()
    product = models.ForeignKey(Product, on_delete=models.PROTECT)
    qty = models.PositiveIntegerField()
    unit_price = models.DecimalField(max_digits=12, decimal_places=2)
    area = models.ForeignKey(Area, on_delete=models.SET_NULL, null=True, blank=True)
    reseller = models.ForeignKey(Reseller, on_delete=models.SET_NULL, null=True, blank=True)
    promotion = models.ForeignKey(Promotion, on_delete=models.SET_NULL, null=True, blank=True)
    note = models.CharField(max_length=200, blank=True)
    @property
    def total(self): return self.qty * self.unit_price
