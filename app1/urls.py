from django.urls import path
from . import views
from .views import kkk

urlpatterns = [
    path('',kkk, name='kkk'), 
    path('home', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('mood/', views.mood, name='mood'),
    path('blog/', views.blog, name='blog'),
    path('contact/', views.contact, name='contact'),
]