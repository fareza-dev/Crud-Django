# Instalasi Django CRUD
1. Untuk sebelum menggunakan Django, pertama-tama update sistem nya terlebih dahulu. Dengan ketik perintah:
```bash
sudo apt update
```

2. Untuk mengupgrade semua paket yang terinstall ke versi terbaru, ketik perintah:
```bash
sudo apt upgrade
```

3. Untuk menginstall paket yang berisi utilitas untuk mengelola software repositories di Ubuntu. Ketik perintah:
```bash
sudo apt install software-properties-common -y
```

4. Untuk sebagai Personal Package Archive (PPA) bernama deadsnakes ke daftar sumber ubuntu, karena repo bawaan Ubuntu sering ketinggalan versi Python terbaru. Ketik Perintah:
```bash
sudo add-apt-repository ppa:deadsnakes/ppa -y
```

5. Untuk memperbarui daftar paket semua repo yang ada, ketik perintah:
```bash
sudo apt update
```

6. Install python versi terbaru, ketik perintah:
```bash
sudo apt install python3.12 python3.12-venv python3.12-dev -y
```

5. Untuk menginstall kebutuhkan library, ketik perintah:
```bash
sudo apt install python3-pip -y
```

6. Buat Folder Project nya, dengan ketik perintah:
```bash
mkdir tantangan && cd tantangan
```

7. Membuat dan mengaktifkan virtual environment, Framework Django terinstal secara local atau hanya dalam folder project saja. Ketik perintah:
```bash
python3.12 -m venv env
```

8. Untuk mengaktifkan virtual environment, ketik perintah:
```bash
# Linux/Mac OS:
source env/bin/activate

# Windows:
env\Scripts\activate.bat
```

9. Untuk install Django, ketik perintah:
```bash
pip install Django
```

10. Untuk membuat project baru atau core framework, ketik perintah:
```bash
django-admin startproject app .
```

11. Untuk membuat application baru, ketik perintah:
```bash
django-admin startapp todo
```

12. Untuk membantu memodifikasi atribut HTML Form di template tanpa harus custom widget di python, ketik perintah:
```bash
python -m pip install django-widget-tweaks
```

13. Agar bisa mengambil project git nya, maka install terlebih dahulu pada git nya. Dengan ketik perintah:
```bash
apt install git
```

14. Untuk mengambil source project nya, ketik perintah:
```bash
git clone https://github.com/fareza-dev/Crud-Django
```