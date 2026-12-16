
from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages

from .models import Reservation


# HOME PAGE
def home(request):
    return render(request, 'index.html')


# LOGIN PAGE
def login_view(request):

    if request.method == 'POST':

        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:
            login(request, user)
            return redirect('home')

        else:
            messages.error(request, 'Invalid username or password.')

    return render(request, 'login.html')


# REGISTER PAGE
def register(request):

    if request.method == 'POST':

        first_name = request.POST.get('first_name')
        last_name = request.POST.get('last_name')
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')
        confirm_password = request.POST.get('confirm_password')

        if password != confirm_password:
            messages.error(request, 'Passwords do not match.')
            return redirect('register')

        if User.objects.filter(username=username).exists():
            messages.error(request, 'Username already exists.')
            return redirect('register')

        if User.objects.filter(email=email).exists():
            messages.error(request, 'Email already exists.')
            return redirect('register')

        User.objects.create_user(
            first_name=first_name,
            last_name=last_name,
            username=username,
            email=email,
            password=password
        )

        messages.success(request, 'Account created successfully! Please login.')

        return redirect('login')

    return render(request, 'register.html')


# LOGOUT
def logout_view(request):

    logout(request)

    return redirect('home')


# RESERVATION PAGE
def reservation(request):

    if request.method == 'POST':

        name = request.POST.get('name')
        email = request.POST.get('email')
        phone = request.POST.get('phone')
        date = request.POST.get('date')
        guest = request.POST.get('guest')
        special = request.POST.get('special', '')

        res = Reservation(
            name=name,
            email=email,
            phone=phone,
            date=date,
            guest=guest,
            special=special
        )

        res.save()

        return redirect('home')

    return render(request, 'index.html')

from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect
from django.contrib import messages
from .models import Reservation


@login_required(login_url='login')
def reservation(request):

    if request.method == 'POST':

        name = request.POST.get('name')
        email = request.POST.get('email')
        phone = request.POST.get('phone')
        date = request.POST.get('date')
        guest = request.POST.get('guest')
        special = request.POST.get('special', '')

        res = Reservation(
            user=request.user,
            name=name,
            email=email,
            phone=phone,
            date=date,
            guest=guest,
            special=special
        )

        res.save()

        messages.success(request, 'Your reservation has been submitted successfully!')

        return redirect('home')

    return render(request, 'reservation.html')