# Sistem Informasi Distribusi MBG Beji

Sistem informasi untuk mengelola distribusi Makanan Bergizi Gratis (MBG) di wilayah Beji, Depok.

## Fitur Utama

- Dashboard monitoring distribusi
- Manajemen zona distribusi (A-F)
- Pendataan penerima MBG
- Pelacakan distribusi real-time
- Manajemen relawan
- Monitoring stok bahan makanan
- Laporan dan analitik

## Instalasi

1. Clone repository
```bash
git clone <repository-url>
cd mbg_beji
```

2. Buat virtual environment
```bash
python -m venv venv
source venv/bin/activate  # Linux/Mac
# atau
venv\Scripts\activate  # Windows
```

3. Install dependencies
```bash
pip install -r requirements.txt
```

4. Buat file .env
```bash
SECRET_KEY=your-secret-key-here
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1
```

5. Migrasi database
```bash
python manage.py makemigrations
python manage.py migrate
```

6. Buat superuser
```bash
python manage.py createsuperuser
```

7. Load data awal zona (opsional)
```bash
python manage.py loaddata initial_zona.json
```

8. Jalankan server
```bash
python manage.py runserver
```

9. Akses aplikasi
- Frontend: http://localhost:8000
- Admin: http://localhost:8000/admin

## Struktur Zona

- Zona A: 0-3 km (Beji, Pondok Cina, UI)
- Zona B: 3-8 km (Margonda, sekitar)
- Zona C: 8-15 km (Depok bagian barat/selatan)
- Zona D: 15-30 km (Jabodetabek terdekat)
- Zona E: 30-60 km (Bekasi/Tangerang)
- Zona F: >60 km (Luar Jabodetabek)

## Tech Stack

- Django 4.2
- Bootstrap 5
- SQLite (development)
- PostgreSQL (production - recommended)

## Kontribusi

Silakan buat pull request atau laporkan issue di repository ini.

## Lisensi

MIT License

print("=" * 80)
print("DJANGO PROJECT STRUCTURE CREATED!")
print("=" * 80)
print("\nUntuk memulai project:")
print("\n1. Buat folder project:")
print("   mkdir mbg_beji")
print("   cd mbg_beji")
print("\n2. Buat virtual environment:")
print("   python -m venv venv")
print("   source venv/bin/activate  # Linux/Mac")
print("   venv\\Scripts\\activate  # Windows")
print("\n3. Install Django dan buat project:")
print("   pip install django")
print("   django-admin startproject mbg_beji .")
print("   python manage.py startapp distribusi")
print("\n4. Copy semua kode di atas ke file yang sesuai")
print("\n5. Install requirements:")
print("   pip install -r requirements.txt")
print("\n6. Migrasi database:")
print("   python manage.py makemigrations")
print("   python manage.py migrate")
print("\n7. Buat superuser:")
print("   python manage.py createsuperuser")
print("\n8. Jalankan server:")
print("   python manage.py runserver")
print("\n" + "=" * 80)
