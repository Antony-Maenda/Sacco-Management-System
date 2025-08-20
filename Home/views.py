from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect
from .models import Saving, Loan, Share, Dividend
from django.contrib import messages
from .forms import SavingForm, LoanForm, ContactForm

# home
@login_required
def home_view(request):
    return render(request, 'Home/home.html')

# about
@login_required
def about_view(request):
    return render(request, 'Home/about.html')

# services
@login_required
def services_view(request):
    return render(request, 'Home/services.html')

# contact
@login_required
def contact_view(request):
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('home')  # Redirect after successful submission
    else:
        form = ContactForm()
    return render(request, 'Home/contact.html', {'form': form})

# Dashboard view
@login_required
def dashboard_view(request):
    profile = request.user.profile
    if not profile.profile_complete:
        return redirect('update_profile')

    savings = Saving.objects.filter(member=profile)
    loans = Loan.objects.filter(member=profile)
    shares = Share.objects.filter(member=profile)
    dividends = Dividend.objects.filter(member=profile)

    context = {
        'savings': savings,
        'loans': loans,
        'shares': shares,
        'dividends': dividends
    }
    return render(request, 'Home/dashboard.html', context)


# Saving money
@login_required
def save_money_view(request):
    profile = request.user.profile
    if request.method == 'POST':
        form = SavingForm(request.POST)
        if form.is_valid():
            saving = form.save(commit=False)
            saving.member = profile
            saving.save()
            messages.success(request, 'Amount saved successfully!')
            return redirect('dashboard')
    else:
        form = SavingForm()
    return render(request, 'Home/save_money.html', {'form': form})


# Request a loan
@login_required
def request_loan_view(request):
    profile = request.user.profile
    if request.method == 'POST':
        form = LoanForm(request.POST)
        if form.is_valid():
            loan = form.save(commit=False)
            loan.member = profile
            loan.save()
            messages.success(request, 'Loan request submitted!')
            return redirect('dashboard')
    else:
        form = LoanForm()
    return render(request, 'Home/request_loan.html', {'form': form})