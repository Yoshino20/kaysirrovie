from django.shortcuts import render,redirect
from .forms import AccountForm,FamilyBackgroundForm, EducationalBackgroundForm ,SubjectsForm, AddressForm

# Create your views here.
def account_view(request):
    if request.method == 'POST':
        form = AccountForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('success')
    else:
        form = AccountForm()

    return render(request, 'account.html', {'form': form})

def FamilyBackground_view(request):
    if request.method == 'POST':
        form = FamilyBackgroundForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('success')
    else:
        form = FamilyBackgroundForm()

    return render(request, 'family_background.html', {'form': form})

def EducationalBackground_view(request):
    if request.method == 'POST':
        form = EducationalBackgroundForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('success')
    else:
        form = EducationalBackgroundForm()

    return render(request, 'educational_background.html', {'form': form})
                
def Subjects_view(request):
    if request.method == 'POST':
        form = SubjectsForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('success')
    else:
        form = EducationalBackgroundForm()

    return render(request, 'educational_background.html', {'form': form})

def Address_view(request):
    if request.method == 'POST':
        form = AddressForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('success')
    else:
        form = AddressForm()

    return render(request, 'address.html', {'form': form})