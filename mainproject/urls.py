"""
URL configuration for mainproject project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path,include

from .views import home
from .views import about
from .views import contact
from .views import services
from .views import faq
from .views import terms
from .views import privacy
from .views import blog
from .views import careers
from .views import support

urlpatterns = [
    path('admin/', admin.site.urls),
    path('home/', home, name='home'),
    path('about/', about, name='about'),
    path('contact/', contact, name='contact'),
    path('services/', services, name='services'),
    path('faq/', faq, name='faq'),
    path('terms/', terms, name='terms'),
    path('privacy/', privacy, name='privacy'),
    path('blog/', blog, name='blog'),
    path('careers/', careers, name='careers'),
    path('support/', support, name='support'),
    path('karthik/', include('app1.urls')),
    path('karthik/', include('app2.urls')),
    path('karthik/', include('app3.urls')),
    path('karthik/', include('app4.urls')),
     path('karthik/', include('app5.urls')),
    path('karthik/', include('app6.urls')),
     path('karthik/', include('app7.urls')),
    path('karthik/', include('app8.urls')),
    path('', include('student.urls')),
    path('', include('college.urls')),
]
