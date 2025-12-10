from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone

class Zona(models.Model):
    ZONA_CHOICES = [
        ('A', 'Zona A'),
        ('B', 'Zona B'),
        ('C', 'Zona C'),
        ('D', 'Zona D'),
        ('E', 'Zona E'),
        ('F', 'Zona F'),
    ]
    
    nama = models.CharField(max_length=1, choices=ZONA_CHOICES, unique=True)
    radius = models.CharField(max_length=20, help_text='Contoh: 0-3 km')
    kecepatan_rata = models.IntegerField(help_text='Kecepatan dalam km/jam')
    jumlah_rumah = models.IntegerField(default=0)
    waktu_stop = models.IntegerField(help_text='Waktu stop dalam menit')
    durasi_total = models.FloatField(help_text='Durasi total dalam menit')
    eta = models.CharField(max_length=10, help_text='Estimasi waktu tiba')
    warna_hex = models.CharField(max_length=7, default='#3B82F6')
    deskripsi = models.TextField(blank=True, null=True)
    
    class Meta:
        verbose_name = 'Zona Distribusi'
        verbose_name_plural = 'Zona Distribusi'
        ordering = ['nama']
    
    def __str__(self):
        return f'Zona {self.nama} ({self.radius})'


class Penerima(models.Model):
    nama = models.CharField(max_length=200)
    nik = models.CharField(max_length=16, unique=True)
    alamat = models.TextField()
    zona = models.ForeignKey(Zona, on_delete=models.CASCADE, related_name='penerima')
    no_telepon = models.CharField(max_length=15, blank=True, null=True)
    jumlah_anggota_keluarga = models.IntegerField(default=1)
    latitude = models.DecimalField(max_digits=9, decimal_places=6, blank=True, null=True)
    longitude = models.DecimalField(max_digits=9, decimal_places=6, blank=True, null=True)
    status_aktif = models.BooleanField(default=True)
    tanggal_registrasi = models.DateField(default=timezone.now)
    
    class Meta:
        verbose_name = 'Penerima MBG'
        verbose_name_plural = 'Penerima MBG'
        ordering = ['nama']
    
    def __str__(self):
        return f'{self.nama} - {self.zona}'


class Distribusi(models.Model):
    STATUS_CHOICES = [
        ('dijadwalkan', 'Dijadwalkan'),
        ('berlangsung', 'Berlangsung'),
        ('selesai', 'Selesai'),
        ('dibatalkan', 'Dibatalkan'),
    ]
    
    zona = models.ForeignKey(Zona, on_delete=models.CASCADE, related_name='distribusi')
    tanggal = models.DateField(default=timezone.now)
    waktu_mulai = models.TimeField(default='08:00:00')
    waktu_selesai = models.TimeField(blank=True, null=True)
    jumlah_porsi = models.IntegerField()
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='dijadwalkan')
    petugas = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, related_name='distribusi')
    catatan = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = 'Distribusi'
        verbose_name_plural = 'Distribusi'
        ordering = ['-tanggal', '-waktu_mulai']
    
    def __str__(self):
        return f'Distribusi {self.zona} - {self.tanggal}'


class DetailDistribusi(models.Model):
    distribusi = models.ForeignKey(Distribusi, on_delete=models.CASCADE, related_name='detail')
    penerima = models.ForeignKey(Penerima, on_delete=models.CASCADE)
    jumlah_porsi = models.IntegerField(default=1)
    waktu_serah = models.DateTimeField(blank=True, null=True)
    status_terima = models.BooleanField(default=False)
    catatan = models.TextField(blank=True, null=True)
    
    class Meta:
        verbose_name = 'Detail Distribusi'
        verbose_name_plural = 'Detail Distribusi'
        unique_together = ['distribusi', 'penerima']
    
    def __str__(self):
        return f'{self.distribusi} - {self.penerima}'


class Relawan(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    no_telepon = models.CharField(max_length=15)
    alamat = models.TextField()
    tanggal_bergabung = models.DateField(default=timezone.now)
    status_aktif = models.BooleanField(default=True)
    foto = models.ImageField(upload_to='relawan/', blank=True, null=True)
    
    class Meta:
        verbose_name = 'Relawan'
        verbose_name_plural = 'Relawan'
    
    def __str__(self):
        return self.user.get_full_name() or self.user.username


class StokBahan(models.Model):
    nama_bahan = models.CharField(max_length=200)
    satuan = models.CharField(max_length=50)
    jumlah = models.DecimalField(max_digits=10, decimal_places=2)
    batas_minimum = models.DecimalField(max_digits=10, decimal_places=2)
    tanggal_kadaluarsa = models.DateField(blank=True, null=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = 'Stok Bahan'
        verbose_name_plural = 'Stok Bahan'
        ordering = ['nama_bahan']
    
    def __str__(self):
        return f'{self.nama_bahan} ({self.jumlah} {self.satuan})'
    
    def is_low_stock(self):
        return self.jumlah <= self.batas_minimum