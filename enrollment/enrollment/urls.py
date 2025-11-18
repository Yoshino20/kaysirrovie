from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('online_enrollment/', include('online_enrollment.urls')),
    path('login/', include('online_enrollment.urls')),
]