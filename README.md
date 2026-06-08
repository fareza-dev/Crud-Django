# Todo App - Django CRUD

Aplikasi Todo List modern yang dibangun menggunakan framework Django dan Bulma CSS.

## Cara Instalasi & Menjalankan Project (VS Code / Windows)

Ikuti langkah-langkah di bawah ini untuk menjalankan project ini di komputer Anda:

1. **Clone repository ini** ke komputer Anda:
```bash
git clone https://github.com/fareza-dev/Crud-Django.git
```

2. **Masuk ke dalam folder project**:
```bash
cd Crud-Django
```

3. **Buat Virtual Environment** agar library tidak bentrok dengan sistem:
```bash
python -m venv env
```

4. **Beri izin eksekusi** pada terminal VS Code (khusus pengguna Windows PowerShell):
```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
```

5. **Aktifkan Virtual Environment**:
```bash
# Windows (PowerShell):
.\env\Scripts\activate

# Windows (Command Prompt):
env\Scripts\activate.bat

# Linux / Mac OS:
source env/bin/activate
```

6. **Install semua library yang dibutuhkan**:
```bash
pip install Django django-widget-tweaks
```

7. **Jalankan Migrasi Database**:
```bash
python manage.py migrate
```

8. **Jalankan Server Lokal**:
```bash
python manage.py runserver
```
Buka browser dan kunjungi `http://127.0.0.1:8000`
