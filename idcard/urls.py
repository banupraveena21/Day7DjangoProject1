from django.urls import path
from .views import student_create_view, student_list_view

urlpatterns = [
    path('', student_list_view, name='student_list'),
    path('add/', student_create_view, name='student_add'),
]