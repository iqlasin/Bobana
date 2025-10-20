from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from django.contrib.auth.models import User, Group
from django.contrib.auth.decorators import login_required

def ensure_groups():
    for g in ['Admin', 'User']:
        Group.objects.get_or_create(name=g)

def login_view(request):
    ensure_groups()
    if request.method == 'POST':
        u = request.POST.get('username')
        p = request.POST.get('password')
        user = authenticate(request, username=u, password=p)
        if user:
            login(request, user)
            return redirect('reports:dashboard')  # RUTE UTAMA UNTUK CEK ROLE
        messages.error(request, 'ID/Password salah')
    return render(request, 'accounts/login.html')

def logout_view(request):
    logout(request)
    return redirect('accounts:login')

def register_view(request):
    ensure_groups()
    if request.method == 'POST':
        u = request.POST['username']
        p = request.POST['password']

        if User.objects.filter(username=u).exists():
            messages.error(request, 'Username sudah ada')
        else:
            # ✅ Buat USER biasa
            user = User.objects.create_user(username=u, password=p)
            group = Group.objects.get(name='User')  # Fix role user otomatis
            user.groups.add(group)

            # ✅ Masukkan ke model Customer otomatis
            from customers.models import Customer
            Customer.objects.create(user=user, name=u, ctype='new')

            messages.success(request, 'Berhasil daftar. Silakan login.')
            return redirect('accounts:login')

    return render(request, 'accounts/register.html')
