from django.shortcuts import render

# Create your views here.
from .models import Pelanggan, Produk, Pembelian


def home(request):
    return render(request, 'ujian/index.html')


def pelanggan_list(request):
    pelanggan = Pelanggan.objects.all()
    return render(request, 'ujian/pelanggan.html', {'pelanggan': pelanggan})
    