from django.db import models
class EmployeePersonal(models.Model):
    full_name = models.CharField(max_length=100)
    employee_id = models.CharField(max_length=20, unique=True)
    gender = models.CharField(max_length=10)
    date_of_birth = models.DateField()
    phone = models.CharField(max_length=15)
    email = models.EmailField()
    address = models.TextField()
    marital_status = models.CharField(max_length=20)

    def __str__(self):
        return self.full_name


class EmployeeJob(models.Model):
    employee_id = models.CharField(max_length=20)
    department = models.CharField(max_length=100)
    designation = models.CharField(max_length=100)
    joining_date = models.DateField()
    employment_type = models.CharField(max_length=50)
    experience_years = models.PositiveIntegerField()
    work_location = models.CharField(max_length=100)
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.employee_id




class EmployeeSalary(models.Model):
    employee_id = models.CharField(max_length=20)
    basic_salary = models.DecimalField(max_digits=10, decimal_places=2)
    hra = models.DecimalField(max_digits=8, decimal_places=2)
    allowance = models.DecimalField(max_digits=8, decimal_places=2)
    deduction = models.DecimalField(max_digits=8, decimal_places=2)
    net_salary = models.DecimalField(max_digits=10, decimal_places=2)
    salary_month = models.CharField(max_length=20)
    payment_date = models.DateField()

    def __str__(self):
        return self.employee_id



class EmployeeAttendance(models.Model):
    employee_id = models.CharField(max_length=20)
    date = models.DateField()
    check_in = models.TimeField()
    check_out = models.TimeField()
    working_hours = models.FloatField()
    attendance_status = models.CharField(max_length=20)
    overtime_hours = models.FloatField()
    marked_by = models.CharField(max_length=100)

    def __str__(self):
        return f"{self.employee_id} - {self.date}"



class EmployeeLeave(models.Model):
    employee_id = models.CharField(max_length=20)
    leave_type = models.CharField(max_length=50)
    start_date = models.DateField()
    end_date = models.DateField()
    total_days = models.PositiveIntegerField()
    reason = models.TextField()
    applied_on = models.DateField()
    leave_status = models.CharField(max_length=30)

    def __str__(self):
        return self.employee_id

