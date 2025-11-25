from django import forms 
from .models import Account, FamilyBackground,EducationalBackground, Subjects, Address

class AccountForm(forms.ModelForm):
    class Meta:
        model = Account
        fields = ['name', 'email', 'password', 'id_no', 'sex']

class FamilyBackgroundForm(forms.ModelForm):
    class Meta:
        model = FamilyBackground
        fields = ['mname' , 'moccupation', 'fname', 'foccupation', 'status', 'cpno']

class EducationalBackgroundForm(forms.ModelForm):
    class Meta:
        model = EducationalBackground
        fields = ['elementary', 'highschool', 'seniorhigh', 'tertiary', 'college']

class SubjectsForm(forms.ModelForm):
    class Meta:
        model = Subjects
        fields = ['professor' , 'time', 'day', 'unit', 'subjcode']

class AddressForm(forms.ModelForm):
    class Meta:
        model = Address
        fields = ['municipality' , 'postalcode', 'baranggay', 'street', 'province']