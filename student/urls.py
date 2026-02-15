from django.urls import path

from .views import delete_student, index, register, update_student, view_students,delete_student

urlpatterns = [
path('', index, name='index'),
path('register/', register, name='register'),
path('view_students/', view_students, name='view_students'),
path('update_student/<int:student_id>/', update_student, name='update_student'),
path('delete_student/<int:student_id>/', delete_student, name='delete_student'),
]