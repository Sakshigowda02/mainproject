from django.http import HttpResponse

def home(request):
    return HttpResponse("Welcome to the Home Page!")
def about(request):
    return HttpResponse("This is the About Page.")
def contact(request):
    return HttpResponse("This is the Contact Page.")
def services(request):
    return HttpResponse("These are our Services.")
def faq(request):
    return HttpResponse("Frequently Asked Questions.")
def terms(request):
    return HttpResponse("Terms and Conditions.")
def privacy(request):
    return HttpResponse("Privacy Policy.")
def blog(request):
    return HttpResponse("Welcome to our Blog.")
def careers(request):
    return HttpResponse("Join our Careers page.")
def support(request):
    return HttpResponse("Support Page.")