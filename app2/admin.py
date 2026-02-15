from django.contrib import admin
from .models import  EmployeeAttendance, EmployeeJob, EmployeeLeave, EmployeePersonal, EmployeeSalary

# Register your models here.
admin.site.register(EmployeePersonal)
admin.site.register(EmployeeJob)
admin.site.register(EmployeeSalary)
admin.site.register(EmployeeAttendance)
admin.site.register(EmployeeLeave)