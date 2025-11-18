from django.urls import path
from . import views

urlpatterns = [
    path('register_bsit/', views.register_bsit, name='BSIT REGISTERED'),
    path('register_bse/', views.register_bse, name='BSE REGISTERED'),
    path('register_bsa/', views.register_bsa, name='BSA REGISTERED')
]