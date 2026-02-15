
from django.shortcuts import render,redirect
from django.http import HttpResponse
from .models import Student

def index(request):
    return render(request,'index2.html')
def register(request):
    if request.method=='POST':
     name=request.POST.get('name')
     usn=request.POST.get('usn')
     email=request.POST.get('email')
     phone=request.POST.get('phone')
     college=request.POST.get('college')
     degree=request.POST.get('degree')
     branch=request.POST.get('branch')
     semester=request.POST.get('semester')

     stu_obj=Student() 
     stu_obj.name=name
     stu_obj.usn=usn
     stu_obj.email=email
     stu_obj.phone=phone
     stu_obj.college=college
     stu_obj.degree=degree
     stu_obj.branch=branch
     stu_obj.semester=semester
     stu_obj.save()
    return redirect('view_students')
    return render(request,'register.html')

def view_students(request):
    stu_obj=Student.objects.all()
    return render(request,'view_students.html',{'students':stu_obj})

def update_student(request,student_id):
    stu_obj=Student.objects.get(id=student_id)
    if request.method=='POST':
        stu_obj.name=request.POST.get('name')
        stu_obj.usn=request.POST.get('usn')
        stu_obj.email=request.POST.get('email')
        stu_obj.phone=request.POST.get('phone')
        stu_obj.college=request.POST.get('college')
        stu_obj.degree=request.POST.get('degree')
        stu_obj.branch=request.POST.get('branch')
        stu_obj.semester=request.POST.get('semester')
        stu_obj.save()
        return redirect('view_students')
    return render(request,'update_student.html',{'student':stu_obj})

def delete_student(request,student_id):
    stu_obj=Student.objects.get(id=student_id)
    stu_obj.delete()
    return redirect('view_students')