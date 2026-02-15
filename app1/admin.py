from django.contrib import admin
from .models import  StudentAcademic, StudentFee, StudentPersonal, StudentPlacement, StudentAttendance

admin.site.register(StudentPersonal)
admin.site.register(StudentAcademic)
admin.site.register(StudentFee)
admin.site.register(StudentPlacement)
admin.site.register(StudentAttendance)

