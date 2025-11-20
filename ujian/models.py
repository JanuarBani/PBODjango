from django.db import models

class Pelanggan(models.Model):
    kode = models.AutoField(primary_key=True)
    nama = models.CharField(max_length=100)
    alamat = models.TextField()

    def __str__(self):
        return self.nama
class Produk(models.Model):
    sku = models.CharField(max_length=10,primary_key=True)
    nama = models.CharField(max_length=100)
    harga = models.DecimalField(max_digits=10, decimal_places=2)
    kategori = models.CharField(max_length=50, choices=[
        ('Food', 'Food'),
        ('Non-Food', 'Non-Food'),
    ])
    def __str__(self):
        return self.nama
    
class Pembelian(models.Model):
    id = models.AutoField(primary_key=True)
    pelanggan = models.ForeignKey(Pelanggan, on_delete=models.CASCADE)
    produk = models.ForeignKey(Produk, on_delete=models.CASCADE)
    jumlah = models.PositiveIntegerField()
    tanggal_pembelian = models.DateField(auto_now_add=True)

    def __str__(self):
        return f'Pembelian {self.id} oleh {self.pelanggan.nama}'



