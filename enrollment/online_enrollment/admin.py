from django.contrib import admin
from .models import TestingDatabase, Account, FamilyBackground, Address, EducationalBackground, Subjects

admin.site.register(TestingDatabase)
admin.site.register(Account)
admin.site.register(FamilyBackground)
admin.site.register(EducationalBackground)
admin.site.register(Address)
admin.site.register(Subjects)