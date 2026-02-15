from django.db import models

class Pat(models.Model):
    name = models.CharField(max_length=100)
    pid = models.IntegerField()
    age = models.IntegerField()
    gender = models.CharField(max_length=10)
    phone = models.CharField(max_length=15)
    admit_date = models.DateField()
    disease = models.CharField(max_length=100)
    active = models.BooleanField(default=True)

    def __str__(self):
        return self.name


class Doc(models.Model):
    name = models.CharField(max_length=100)
    did = models.IntegerField()
    spec = models.CharField(max_length=100)
    exp = models.IntegerField()
    phone = models.CharField(max_length=15)
    email = models.EmailField()
    join_date = models.DateField()
    active = models.BooleanField(default=True)

    def __str__(self):
        return self.name



class App(models.Model):
    pid = models.IntegerField()
    did = models.IntegerField()
    app_date = models.DateField()
    app_time = models.TimeField()
    reason = models.TextField()
    fee = models.DecimalField(max_digits=8, decimal_places=2)
    status = models.CharField(max_length=20)
    created = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"App-{self.pid}"


class Bill(models.Model):
    bill_no = models.CharField(max_length=50)
    pid = models.IntegerField()
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    tax = models.FloatField()
    discount = models.FloatField()
    pay_mode = models.CharField(max_length=30)
    bill_date = models.DateField()
    paid = models.BooleanField(default=False)

    def __str__(self):
        return self.bill_no


class Ward(models.Model):
    ward_no = models.IntegerField()
    type = models.CharField(max_length=50)
    total_beds = models.PositiveIntegerField()
    avail_beds = models.PositiveIntegerField()
    floor = models.IntegerField()
    charge = models.DecimalField(max_digits=8, decimal_places=2)
    incharge = models.CharField(max_length=100)
    active = models.BooleanField(default=True)

    def __str__(self):
        return str(self.ward_no)


# Create your models here.
