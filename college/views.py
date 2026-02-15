from django.shortcuts import redirect, render
from .models import College
from django.http import HttpResponse



def college_index(request):
    return render(request,'college_index.html')

def register_college(request):
    if request.method=='POST':
        name=request.POST.get('name')
        code=request.POST.get('code')
        city=request.POST.get('city')
        state=request.POST.get('state')
        phone=request.POST.get('phone')
        email=request.POST.get('email')

        col_obj=College()
        col_obj.name=name
        col_obj.code=code
        col_obj.city=city
        col_obj.state=state
        col_obj.phone=phone
        col_obj.email=email
        col_obj.save()
        return redirect('view_colleges')
    return render(request,'register_college.html')

def view_colleges(request):
    col_obj=College.objects.all()
    return render(request,'view_colleges.html',{'colleges':col_obj})

def update_college(request,college_id):
    col_obj=College.objects.get(id=college_id)
    if request.method=='POST':
        col_obj.name=request.POST.get('name')
        col_obj.code=request.POST.get('code')
        col_obj.city=request.POST.get('city')
        col_obj.state=request.POST.get('state')
        col_obj.phone=request.POST.get('phone')
        col_obj.email=request.POST.get('email')
        col_obj.save()
        return redirect('view_colleges')
    return render(request,'update_college.html',{'college':col_obj})

def delete_college(request,college_id):
    col_obj=College.objects.get(id=college_id)
    col_obj.delete()
    return redirect('view_colleges')


# Create your views here.
