from django.core.management.base import BaseCommand
from distribusi.models import Zona


class Command(BaseCommand):
    help = 'Load data awal zona distribusi MBG Beji'

    def handle(self, *args, **kwargs):
        zona_data = [
            {
                'nama': 'A',
                'radius': '0-3 km',
                'kecepatan_rata': 30,
                'jumlah_rumah': 20,
                'waktu_stop': 100,
                'durasi_total': 136.4,
                'eta': '08:19',
                'warna_hex': '#10b981',
                'deskripsi': 'Zona terdekat: Beji, Pondok Cina, UI. Gunakan motor untuk efisiensi.'
            },
            {
                'nama': 'B',
                'radius': '3-8 km',
                'kecepatan_rata': 30,
                'jumlah_rumah': 30,
                'waktu_stop': 150,
                'durasi_total': 205.7,
                'eta': '08:26',
                'warna_hex': '#3b82f6',
                'deskripsi': 'Margonda dan sekitarnya. Akses mudah, gunakan motor atau mobil kecil.'
            },
            {
                'nama': 'C',
                'radius': '8-15 km',
                'kecepatan_rata': 50,
                'jumlah_rumah': 35,
                'waktu_stop': 175,
                'durasi_total': 238.7,
                'eta': '08:29',
                'warna_hex': '#eab308',
                'deskripsi': 'Depok bagian barat/selatan. Gunakan mobil box untuk kapasitas lebih besar.'
            },
            {
                'nama': 'D',
                'radius': '15-30 km',
                'kecepatan_rata': 50,
                'jumlah_rumah': 45,
                'waktu_stop': 225,
                'durasi_total': 323.4,
                'eta': '08:42',
                'warna_hex': '#f97316',
                'deskripsi': 'Jabodetabek terdekat. Manfaatkan tol Cijago/Cinere-Jagorawi.'
            },
            {
                'nama': 'E',
                'radius': '30-60 km',
                'kecepatan_rata': 70,
                'jumlah_rumah': 60,
                'waktu_stop': 300,
                'durasi_total': 431.2,
                'eta': '09:06',
                'warna_hex': '#ef4444',
                'deskripsi': 'Bekasi bagian barat, Tangerang. Rute tol untuk kecepatan optimal.'
            },
            {
                'nama': 'F',
                'radius': '>60 km',
                'kecepatan_rata': 70,
                'jumlah_rumah': 80,
                'waktu_stop': 400,
                'durasi_total': 588.5,
                'eta': '09:15+',
                'warna_hex': '#a855f7',
                'deskripsi': 'Luar Jabodetabek. Rute khusus antar-kota, koordinasi terbaik diperlukan.'
            }
        ]

        for data in zona_data:
            zona, created = Zona.objects.update_or_create(
                nama=data['nama'],
                defaults=data
            )
            
            if created:
                self.stdout.write(
                    self.style.SUCCESS(f'✓ Zona {zona.nama} berhasil dibuat')
                )
            else:
                self.stdout.write(
                    self.style.WARNING(f'⟳ Zona {zona.nama} sudah ada, diupdate')
                )

        self.stdout.write(
            self.style.SUCCESS('\n✓ Semua data zona berhasil dimuat!')
        )
