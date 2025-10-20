from django.db import models

class Product(models.Model):
    name = models.CharField(max_length=120)
    flavor = models.CharField(max_length=80, blank=True)
    size = models.CharField(max_length=10, choices=[('R','Regular'),('L','Large')])
    sku = models.CharField(max_length=30, unique=True)
    base_price = models.DecimalField(max_digits=12, decimal_places=2)
    stock = models.PositiveIntegerField(default=0)
    image = models.ImageField(upload_to='products/', blank=True, null=True)  # ✅ Tambah ini
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} {self.size}"

class PriceDiscount(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    name = models.CharField(max_length=120)
    percent = models.PositiveIntegerField()
    start_date = models.DateField(); end_date = models.DateField()
    active = models.BooleanField(default=True)
    def __str__(self): return f"{self.name} {self.percent}%"
