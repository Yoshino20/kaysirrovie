from django.db import models



class Student(models.Model):
    student_id = models.CharField(max_length=100)
    full_name = models.CharField(max_length=100)
    contact_number = models.CharField(max_length=11)
    email = models.EmailField()
    address = models.TextField(null=True)
    enroll_date = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"{self.full_name}"

class Courses(models.Model):
    course_id = models.IntegerField()
    course_name = models.TextField()
    description = models.TextField()
    units = models.IntegerField()
    department = models.TextField()

class Enrollment(models.Model):
    enrollment_id = models.IntegerField()
    student_id = models.IntegerField()
    course_id = models.IntegerField()
    enrollment_date = models.DateTimeField(auto_now_add=True)
    status = models.TextField()

class Professor(models.Model):
    prof_id = models.IntegerField()
    prof_name = models.CharField(max_length=100)
    email = models.EmailField()
    department = models.TextField()
    contact_number = models.CharField(max_length=11)

class Payment(models.Model):
    payment_id = models.IntegerField()
    student_id = models.IntegerField()
    amount = models.IntegerField()
    date = models.DateTimeField(auto_now_add=True)
    status = models.TextField() 