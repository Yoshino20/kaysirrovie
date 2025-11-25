from django.db import models

class TestingDatabase(models.Model):
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    registration_date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'{self.first_name}'

class Account(models.Model):
    name = models.CharField(max_length=100)
    email = models.CharField(max_length=100)
    password = models.CharField(max_length=100)
    id_no = models.CharField(max_length=100)
    sex = models.CharField(max_length=100)
    
    def __str__(self):
        return f'{self.name}'
    
class FamilyBackground(models.Model):
    mname = models.CharField(max_length=100)
    moccupation = models.CharField(max_length=100)
    fname = models.CharField(max_length=100)
    foccupation = models.CharField(max_length=100)
    status = models.CharField(max_length=100)
    cpno = models.IntegerField()
    
    def __str__(self):
        return f'{self.mname} and {self.fname}'
    
class EducationalBackground(models.Model):
    elementary = models.CharField(max_length=100)
    highschool = models.CharField(max_length=100)
    seniorhigh = models.CharField(max_length=100)
    tertiary = models.CharField(max_length=100)
    college = models.CharField(max_length=100)
    
    def __str__(self):
        return f'{self.elementary}'
    
class Subjects(models.Model):
    professor = models.CharField(max_length=100)
    time = models.DateTimeField()
    day = models.CharField(max_length=100)
    unit = models.IntegerField()
    subjcode = models.CharField(max_length=100)
    
    def __str__(self):
        return f'{self.subjcode}'
    
class Address(models.Model):
    municipality = models.CharField(max_length=100)
    postalcode = models.IntegerField()
    baranggay = models.CharField(max_length=100)
    street = models.CharField(max_length=100)
    province = models.CharField(max_length=100)
    
    def __str__(self):
        return f'{self.province}'

