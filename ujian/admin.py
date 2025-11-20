from django.contrib import admin

# Register your models here.
from .models import Pelanggan, Produk, Pembelian

admin.site.register(Pelanggan)
admin.site.register(Produk)
admin.site.register(Pembelian)