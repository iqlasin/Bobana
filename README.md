# 🧋 Bobana – Sistem Manajemen Minuman Boba

**Bobana** adalah aplikasi berbasis **Django** untuk mengelola bisnis minuman boba.  
Aplikasi ini memiliki fitur untuk Admin dan User, mencakup pengelolaan produk, promosi, penjualan, pelanggan, serta feedback.

## 🚀 Fitur Utama

| Role | Fitur |
| --- | --- |
| **Admin** | Kelola Produk, Harga, Promosi, Area, Reseller, Penjualan, Lihat Feedback |
| **User (Customer)** | Melihat Produk & Harga, Memberikan Feedback |
| **Publik (Landing Page)** | Bisa melihat produk tanpa login |

## 🛠 Teknologi yang Digunakan

- Python 3.10+
- Django 5.x
- SQLite (Default Database)
- TailwindCSS (via CDN)
- Chart.js untuk grafik (admin dashboard)

## 💻 Cara Menjalankan Aplikasi

### 1️⃣ Clone Repository

```bash
git clone https://github.com/username/bobana.git
cd bobana
```

### 2️⃣ Install Django

```bash
pip install django
```

### 3️⃣ Migrasi Database

```bash
python manage.py makemigrations
python manage.py migrate
```

### 4️⃣ Buat Akun Admin (Superuser)

```bash
python manage.py createsuperuser
```

### 5️⃣ Jalankan Server

```bash
python manage.py runserver
```

### 6️⃣ Buka di Browser

```
http://127.0.0.1:8000/
```

## 🔐 Akses Aplikasi

| URL | Deskripsi |
| --- | --- |
| `/` | Landing Page (Publik) |
| `/dashboard/` | Dashboard (Admin/User setelah login) |
| `/accounts/login/` | Login |
| `/accounts/register/` | Registrasi User |

## 📁 Struktur Project (Ringkas)

```
bobana/
├─ accounts/      → Login, Register, Role
├─ catalog/       → Produk & Harga
├─ distribution/  → Area, Reseller
├─ promotion/     → Promosi & Event
├─ sales/         → Penjualan
├─ customers/     → Customer & Feedback
├─ reports/       → Dashboard & Landing Page
├─ media/         → Upload Gambar Produk
└─ templates/     → HTML Templates
```

## HANYA UNTUK TUGAS TIDAK LEBIH!
