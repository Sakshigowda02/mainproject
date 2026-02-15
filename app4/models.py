from django.db import models

class User(models.Model):
    name = models.CharField(max_length=100)
    age = models.IntegerField()
    email = models.EmailField()
    phone = models.CharField(max_length=15)
    dob = models.DateField()
    bio = models.TextField()
    active = models.BooleanField(default=True)
    joined = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name


class Item(models.Model):
    title = models.CharField(max_length=100)
    code = models.CharField(max_length=30)
    price = models.DecimalField(max_digits=8, decimal_places=2)
    qty = models.PositiveIntegerField()
    weight = models.FloatField()
    added = models.DateField()
    updated = models.DateTimeField(auto_now=True)
    available = models.BooleanField(default=True)

    def __str__(self):
        return self.title


class Order(models.Model):
    order_no = models.CharField(max_length=50)
    total = models.DecimalField(max_digits=10, decimal_places=2)
    placed = models.DateTimeField()
    ship_date = models.DateField()
    address = models.TextField()
    mode = models.CharField(max_length=30)
    delivered = models.BooleanField(default=False)
    items = models.IntegerField()

    def __str__(self):
        return self.order_no




class Pay(models.Model):
    ref_no = models.CharField(max_length=50)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    method = models.CharField(max_length=30)
    paid_on = models.DateTimeField()
    status = models.CharField(max_length=20)
    tax = models.FloatField()
    fee = models.FloatField()
    success = models.BooleanField(default=True)

    def __str__(self):
        return self.ref_no



class Log(models.Model):
    action = models.CharField(max_length=100)
    level = models.CharField(max_length=20)
    message = models.TextField()
    ip = models.GenericIPAddressField()
    created = models.DateTimeField(auto_now_add=True)
    duration = models.FloatField()
    status = models.IntegerField()
    resolved = models.BooleanField(default=False)

    def __str__(self):
        return self.action


# Create your models here.
