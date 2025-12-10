from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Count, Sum, Q, F
from django.utils import timezone
from .models import Zona, Penerima, Distribusi, DetailDistribusi, Relawan, StokBahan

def dashboard(request):
    today = timezone.now().date()
    
    # Statistics
    total_penerima = Penerima.objects.filter(status_aktif=True).count()
    distribusi_hari_ini = Distribusi.objects.filter(tanggal=today)
    total_porsi_hari_ini = distribusi_hari_ini.aggregate(Sum('jumlah_porsi'))['jumlah_porsi__sum'] or 0
    selesai_hari_ini = distribusi_hari_ini.filter(status='selesai').count()
    relawan_aktif = Relawan.objects.filter(status_aktif=True).count()
    
    # Recent distributions
    distribusi_terkini = Distribusi.objects.select_related('zona', 'petugas').order_by('-created_at')[:5]
    
    # All zones
    zona_list = Zona.objects.all()
    
    # Low stock items
    stok_rendah = StokBahan.objects.filter(jumlah__lte=F('batas_minimum'))
    
    context = {
        'total_penerima': total_penerima,
        'total_porsi_hari_ini': total_porsi_hari_ini,
        'selesai_hari_ini': selesai_hari_ini,
        'relawan_aktif': relawan_aktif,
        'distribusi_terkini': distribusi_terkini,
        'zona_list': zona_list,
        'stok_rendah': stok_rendah,
    }
    
    return render(request, 'distribusi/dashboard.html', context)


def zona_list(request):
    zona_list = Zona.objects.annotate(
        total_penerima=Count('penerima', filter=Q(penerima__status_aktif=True))
    )
    
    context = {
        'zona_list': zona_list,
    }
    
    return render(request, 'distribusi/zona_list.html', context)


def distribusi_list(request):
    distribusi_list = Distribusi.objects.select_related('zona', 'petugas').order_by('-tanggal', '-waktu_mulai')
    
    # Filter by status if provided
    status_filter = request.GET.get('status')
    if status_filter:
        distribusi_list = distribusi_list.filter(status=status_filter)
    
    # Filter by zone if provided
    zona_filter = request.GET.get('zona')
    if zona_filter:
        distribusi_list = distribusi_list.filter(zona__nama=zona_filter)
    
    context = {
        'distribusi_list': distribusi_list,
        'zona_choices': Zona.objects.all(),
    }
    
    return render(request, 'distribusi/distribusi_list.html', context)


def penerima_list(request):
    penerima_list = Penerima.objects.select_related('zona').filter(status_aktif=True)
    
    # Filter by zone if provided
    zona_filter = request.GET.get('zona')
    if zona_filter:
        penerima_list = penerima_list.filter(zona__nama=zona_filter)
    
    context = {
        'penerima_list': penerima_list,
        'zona_choices': Zona.objects.all(),
    }
    
    return render(request, 'distribusi/penerima_list.html', context)


@login_required
def distribusi_detail(request, pk):
    distribusi = get_object_or_404(Distribusi, pk=pk)
    detail_list = distribusi.detail.select_related('penerima').all()
    
    context = {
        'distribusi': distribusi,
        'detail_list': detail_list,
    }
    
    return render(request, 'distribusi/distribusi_detail.html', context)
