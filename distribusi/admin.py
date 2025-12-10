from django.contrib import admin
from .models import Zona, Penerima, Distribusi, DetailDistribusi, Relawan, StokBahan

@admin.register(Zona)
class ZonaAdmin(admin.ModelAdmin):
    list_display = ['nama', 'radius', 'kecepatan_rata', 'jumlah_rumah', 'eta']
    list_filter = ['nama']
    search_fields = ['nama', 'radius']


@admin.register(Penerima)
class PenerimaAdmin(admin.ModelAdmin):
    list_display = ['nama', 'nik', 'zona', 'jumlah_anggota_keluarga', 'status_aktif']
    list_filter = ['zona', 'status_aktif']
    search_fields = ['nama', 'nik', 'alamat']


class DetailDistribusiInline(admin.TabularInline):
    model = DetailDistribusi
    extra = 1


@admin.register(Distribusi)
class DistribusiAdmin(admin.ModelAdmin):
    list_display = ['zona', 'tanggal', 'waktu_mulai', 'jumlah_porsi', 'status', 'petugas']
    list_filter = ['status', 'zona', 'tanggal']
    search_fields = ['zona__nama', 'catatan']
    inlines = [DetailDistribusiInline]


@admin.register(Relawan)
class RelawanAdmin(admin.ModelAdmin):
    list_display = ['user', 'no_telepon', 'tanggal_bergabung', 'status_aktif']
    list_filter = ['status_aktif', 'tanggal_bergabung']
    search_fields = ['user__username', 'user__first_name', 'user__last_name']


@admin.register(StokBahan)
class StokBahanAdmin(admin.ModelAdmin):
    list_display = ['nama_bahan', 'jumlah', 'satuan', 'batas_minimum', 'tanggal_kadaluarsa']
    list_filter = ['satuan']
    search_fields = ['nama_bahan']
    
    def get_queryset(self, request):
        qs = super().get_queryset(request)
        return qs