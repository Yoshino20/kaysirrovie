from django.urls import path
from . import views

urlpatterns = [
    path('student_john/', views.student_john, name='JOHN'),
    path('student_doe/', views.student_doe, name='DOE'),
    path('student_loren/', views.student_loren, name='LOREN')
]