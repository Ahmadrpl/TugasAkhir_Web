
from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('artikel/', views.daftar_artikel, name='artikel'),
    path('galeri/', views.galeri, name='galeri'),
    path('kontak/', views.kontak, name='kontak'),
    path('login/', views.login_user, name='login'),
    path('artikel/<slug:slug>/', views.detail_artikel, name='detail_artikel'),
    path('register/', views.register_user, name='register'),
    path('logout/', views.logout_user, name='logout'),
]
