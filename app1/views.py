from django.shortcuts import render

def kkk(request):
    return render(request,'index1.html')
def home(request):
    return render(request,'home.html')
def blog(request):
    return render(request,'blog.html')
def contact(request):
    return render(request,'contact.html')
def mood(request):
    return render(request,'mood.html')
def about(request):
    return render(request,'about.html')

# Create your views here.