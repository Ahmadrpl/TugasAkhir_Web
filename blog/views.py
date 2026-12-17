from .models import Contact
from django.contrib import messages
from django.shortcuts import render, redirect
from django.shortcuts import render
from .models import Post
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from django.shortcuts import render, redirect


def home(request):
    artikel = Post.objects.all().order_by('-created_at')[:3]

    return render(request, 'blog/home.html', {
        'artikel': artikel
    })


def about(request):
    return render(request, 'blog/about.html')


def daftar_artikel(request):
    artikel = Post.objects.all().order_by('-created_at')

    return render(request, 'blog/artikel.html', {
        'artikel': artikel
    })


def galeri(request):
    from .models import Gallery

    gambar = Gallery.objects.all().order_by('-id')

    return render(request, 'blog/galeri.html', {
        'gambar': gambar
    })


def kontak(request):
    if request.method == 'POST':
        Contact.objects.create(
            name=request.POST.get('name'),
            email=request.POST.get('email'),
            message=request.POST.get('message')
        )

        messages.success(request, 'Pesan berhasil dikirim!')
        return redirect('kontak')

    return render(request, 'blog/kontak.html')


from django.contrib.auth import authenticate, login
from django.contrib import messages
from django.shortcuts import redirect

def login_user(request):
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
            messages.success(request, 'Berhasil login!')
            return redirect('home')
        else:
            messages.error(request, 'Username atau password salah.')

    return render(request, 'blog/login.html')

from django.shortcuts import get_object_or_404

def detail_artikel(request, slug):
    artikel = get_object_or_404(Post, slug=slug)
    return render(request, 'blog/detail_artikel.html', {
        'artikel': artikel
    })

def register_user(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)

        if form.is_valid():
            user = form.save()
            messages.success(request, 'Pendaftaran berhasil! Silakan login.')
            return redirect('login')
    else:
        form = UserCreationForm()

    return render(request, 'blog/register.html', {'form': form})


def logout_user(request):
    logout(request)
    messages.success(request, 'Kamu berhasil logout.')
    return redirect('login')