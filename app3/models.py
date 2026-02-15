from django.db import models

# Create your models here.
class Product(models.Model):
    name = models.CharField(max_length=100)
    code = models.CharField(max_length=30)
    category = models.CharField(max_length=50)
    brand = models.CharField(max_length=50)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    stock = models.PositiveIntegerField()
    available = models.BooleanField(default=True)
    added = models.DateField()

    def __str__(self):
        return self.name

class Stock(models.Model):
    code = models.CharField(max_length=30)
    location = models.CharField(max_length=100)
    total = models.PositiveIntegerField()
    reserved = models.PositiveIntegerField()
    reorder = models.PositiveIntegerField()
    supplier = models.CharField(max_length=100)
    updated = models.DateTimeField(auto_now=True)
    status = models.BooleanField(default=True)

    def __str__(self):
        return self.code


class Price(models.Model):
    code = models.CharField(max_length=30)
    base = models.DecimalField(max_digits=10, decimal_places=2)
    discount = models.FloatField()
    tax = models.FloatField()
    final = models.DecimalField(max_digits=10, decimal_places=2)
    currency = models.CharField(max_length=10)
    from_date = models.DateField()
    to_date = models.DateField()

    def __str__(self):
        return self.code



class Review(models.Model):
    code = models.CharField(max_length=30)
    user = models.CharField(max_length=100)
    rating = models.PositiveIntegerField()
    comment = models.TextField()
    date = models.DateField()
    verified = models.BooleanField(default=False)
    votes = models.PositiveIntegerField()
    approved = models.BooleanField(default=True)

    def __str__(self):
        return self.user



class Ship(models.Model):
    code = models.CharField(max_length=30)
    ship_id = models.CharField(max_length=50)
    qty = models.PositiveIntegerField()
    ship_date = models.DateField()
    delivery = models.DateField()
    partner = models.CharField(max_length=100)
    track_no = models.CharField(max_length=100)
    status = models.CharField(max_length=30)

    def __str__(self):
        return self.ship_id
