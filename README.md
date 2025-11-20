# PBODjango — uji10

Panduan singkat untuk menyiapkan dan menjalankan project Django ini secara lokal (Windows PowerShell).

## Ringkasan

Project ini adalah aplikasi Django sederhana dengan aplikasi `ujian`. Database bawaan adalah `SQLite3`.

## Prasyarat

- Python 3.10 atau 3.11 terinstal
- Git (untuk clone) jika mengambil dari GitHub

## Clone dari GitHub

Ganti URL dengan URL repository Anda jika perlu:

```powershell
git clone https://github.com/<username>/PBODjango.git
cd PBODjango
```

> Catatan: workspace awal diambil dari folder `uji10` pada root repository.

## Setup virtual environment (PowerShell)

```powershell
python -m venv .venv
# Aktifkan virtualenv (PowerShell)
.\.venv\Scripts\Activate.ps1
# Jika mengalami policy error, jalankan (opsional):
# Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

Alternatif (Command Prompt):

```cmd
.\.venv\Scripts\activate
```

## Install dependensi

```powershell
pip install --upgrade pip
pip install -r requirements.txt
```

File `requirements.txt` di project ini sudah berisi paket-paket utama seperti Django, djangorestframework, dll.

## Konfigurasi cepat (development)

- Project menggunakan `db.sqlite3` di root project, tidak perlu konfigurasi database tambahan untuk development.
- `SECRET_KEY` dan `DEBUG` saat ini ada di `uji10/uji10/settings.py` (hard-coded). Untuk produksi, letakkan secret key di environment variable.

Jika ingin membuat file `.env` atau mengatur env vars, contohnya di PowerShell:

```powershell
$env:DJANGO_SECRET_KEY='isi_secret_anda'
$env:DJANGO_DEBUG='False'
```

## Migrasi database & buat superuser

```powershell
python manage.py makemigrations
python manage.py migrate
python manage.py createsuperuser
```

## Menjalankan server development

```powershell
python manage.py runserver
```

Buka `http://127.0.0.1:8000/` di browser. Admin tersedia di `http://127.0.0.1:8000/admin/`.

## Menjalankan test

```powershell
python manage.py test
```

## Catatan keamanan & produksi

- Ubah `DEBUG = False` untuk produksi.
- Jangan commit `SECRET_KEY` ke repository publik; gunakan environment variables.
- Atur `ALLOWED_HOSTS` sesuai domain/host server.
- Untuk deployment di Linux, gunakan Gunicorn/uvicorn + Nginx. Contoh singkat:

```bash
# install gunicorn
pip install gunicorn
# collectstatic (jika ada static files yang perlu dikumpulkan)
python manage.py collectstatic --noinput
# jalankan gunicorn (Linux)
gunicorn uji10.wsgi:application --bind 0.0.0.0:8000
```

## Struktur penting

- `manage.py` — utilitas Django
- `uji10/` — project config (`settings.py`, `urls.py`, `wsgi.py`, `asgi.py`)
- `ujian/` — aplikasi utama (views, models, templates)
- `templates/` — template global (direktori di `TEMPLATES['DIRS']`)
- `db.sqlite3` — database SQLite (development)

## Troubleshooting singkat

- Jika `ImportError: Couldn't import Django`, cek virtualenv aktif dan `pip install -r requirements.txt`.
- Jika activation PowerShell diblokir, gunakan Command Prompt activate atau ubah ExecutionPolicy seperti disebutkan di atas.

---

Jika Anda mau, saya bisa:

- commit dan push `README.md` ke branch `main` untuk Anda, atau
- sesuaikan README (bahasa, tambahan langkah deployment) sesuai kebutuhan.
