from django.db import models

# Create your models here.
class StudentPersonal(models.Model):
    full_name = models.CharField(max_length=100)
    roll_number = models.IntegerField(unique=True)
    gender = models.CharField(max_length=10)
    date_of_birth = models.DateField()
    blood_group = models.CharField(max_length=5)
    phone = models.CharField(max_length=15)
    email = models.EmailField()
    address = models.TextField()

    def __str__(self):
        return self.full_name


class StudentAcademic(models.Model):
    roll_number = models.IntegerField()
    course = models.CharField(max_length=100)
    branch = models.CharField(max_length=100)
    semester = models.PositiveIntegerField()
    cgpa = models.FloatField()
    admission_year = models.PositiveIntegerField()
    university = models.CharField(max_length=150)
    is_passed = models.BooleanField(default=False)

    def __str__(self):
        return str(self.roll_number)

    
    

class StudentAttendance(models.Model):
    roll_number = models.IntegerField()
    subject = models.CharField(max_length=100)
    total_classes = models.PositiveIntegerField()
    attended_classes = models.PositiveIntegerField()
    attendance_percentage = models.FloatField()
    month = models.CharField(max_length=20)
    semester = models.PositiveIntegerField()
    is_eligible = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.roll_number} - {self.subject}"


class StudentFee(models.Model):
    roll_number = models.IntegerField()
    total_fee = models.DecimalField(max_digits=10, decimal_places=2)
    paid_amount = models.DecimalField(max_digits=10, decimal_places=2)
    due_amount = models.DecimalField(max_digits=10, decimal_places=2)
    payment_date = models.DateField()
    payment_mode = models.CharField(max_length=50)
    receipt_number = models.CharField(max_length=50)
    is_paid = models.BooleanField(default=False)

    def __str__(self):
        return str(self.roll_number)


class StudentPlacement(models.Model):
    roll_number = models.IntegerField()
    company_name = models.CharField(max_length=100)
    job_role = models.CharField(max_length=100)
    package_lpa = models.FloatField()
    placement_date = models.DateField()
    location = models.CharField(max_length=100)
    offer_type = models.CharField(max_length=50)
    is_placed = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.roll_number} - {self.company_name}"
