from django.urls import path
from .views import college_index, register_college, view_colleges, update_college, delete_college

urlpatterns = [
    path('college/', college_index, name='college_index'),
    path('college/register/', register_college, name='register_college'),
    path('college/view/', view_colleges, name='view_colleges'),
    path('college/update/<int:college_id>/', update_college, name='update_college'),
    path('college/delete/<int:college_id>/', delete_college, name='delete_college'),
]