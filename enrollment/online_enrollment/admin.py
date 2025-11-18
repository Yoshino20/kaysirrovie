from django.contrib import admin
from .models import Student, Courses, Enrollment, Professor, Payment

admin.site.register(Student)
admin.site.register(Courses)
admin.site.register(Enrollment)
admin.site.register(Professor)
admin.site.register(Payment)
# Register your models here.
