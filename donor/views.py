from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .forms import DonationForm, RequestForm
from .models import Donation, Request
from django.contrib.auth import authenticate, login, logout

def home(request):
    donations = Donation.objects.all().order_by('-created_at')
    requests = Request.objects.all().order_by('-created_at')
    return render(request, 'home.html', {'donations': donations, 'requests': requests})

@login_required
def donate_blood(request):
    if request.method == 'POST':
        form = DonationForm(request.POST)
        if form.is_valid():
            donation = form.save(commit=False)
            donation.donor = request.user
            donation.save()
            messages.success(request, "Donation submitted successfully.")
            return redirect('home')
    else:
        form = DonationForm()
    return render(request, 'donate_blood.html', {'form': form})

@login_required
def request_blood(request):
    if request.method == 'POST':
        form = RequestForm(request.POST)
        if form.is_valid():
            req = form.save(commit=False)
            req.requester = request.user
            req.save()
            messages.success(request, "Request submitted successfully.")
            return redirect('home')
    else:
        form = RequestForm()
    return render(request, 'request_blood.html', {'form': form})

@login_required
def update_status(request, model_name, obj_id):
    model = Donation if model_name == "donation" else Request
    obj = get_object_or_404(model, id=obj_id)

    if request.user.is_staff:  # only admin can update
        if request.method == 'POST':
            status = request.POST.get('status')
            obj.status = status
            obj.save()
            messages.success(request, "Status updated successfully.")
            return redirect('home')

    return render(request, 'update_status.html', {'obj': obj, 'model_name': model_name})

def login_view(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        user = authenticate(request, username=username, password=password)
        if user:
            login(request, user)
            return redirect('home')
        else:
            messages.error(request, 'Invalid username or password')
    return render(request, 'login.html')