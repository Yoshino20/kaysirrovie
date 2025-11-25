from django.urls import path
from . import views


urlpatterns = [
    path('', views.account_view, name="account_name"),
    path('family_background/', views.FamilyBackground_view, name="family_background"),
    path('educational_background/', views.EducationalBackground_view, name="educational_background"),
    path('subjects/', views.Subjects_view, name="subjects"),
    path('address/', views.Address_view, name="address"),
]