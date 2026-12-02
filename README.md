# GMKI — Sistem Informasi Kegiatan Organisasi dan Jadwal Kepanitiaan

Website sederhana untuk membantu GMKI Cabang Pontianak menyimpan informasi kegiatan, jadwal, dan data kepanitiaan. Aplikasi memiliki dua hak akses: **Pengurus** (mengelola data) dan **Anggota** (melihat informasi).

## Teknologi

| Bagian | Teknologi |
|---|---|
| Frontend | React + Vite |
| Backend / API | Python Flask |
| Database | MySQL |
| Login API | JWT |

## Fitur

- Login pengurus dan anggota.
- Dashboard jumlah kegiatan, jadwal, dan data kepanitiaan.
- Melihat informasi kegiatan GMKI.
- Melihat jadwal kegiatan.
- Melihat riwayat kepanitiaan.
- Pengurus dapat menambah dan menghapus kegiatan, jadwal, dan data kepanitiaan.
- Anggota hanya dapat melihat data.

## Struktur folder

```text
GMKI-Sistem-Informasi-Organisasi/
├── README.md
├── .gitignore
├── railway.toml
├── Dockerfile
├── database/
│   └── schema.sql
├── backend/
│   ├── app.py
│   ├── auth.py
│   ├── db.py
│   ├── seed.py
│   ├── requirements.txt
│   └── .env.example
└── frontend/
    ├── index.html
    ├── package.json
    ├── vite.config.js
    ├── .env.example
    └── src/
        ├── main.jsx
        ├── App.jsx
        ├── api.js
        └── style.css
```

## Menjalankan di komputer lokal (Windows / VS Code)

### 1. Siapkan database MySQL

Jalankan MySQL melalui Laragon atau MySQL Server. Buka HeidiSQL / MySQL Workbench, lalu jalankan seluruh isi `database/schema.sql`. Database yang dibuat bernama `gmki_db`.

### 2. Jalankan backend Python

Buka terminal VS Code:

```powershell
cd backend
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
Copy-Item .env.example .env
```

Buka `backend/.env`, lalu sesuaikan `DB_USER`, `DB_PASSWORD`, `DB_HOST`, dan `DB_NAME` dengan MySQL di laptop. Isi `JWT_SECRET_KEY` dengan teks acak yang panjang. Setelah itu:

```powershell
python seed.py
python app.py
```

Backend berjalan di `http://localhost:5000`. Cek `http://localhost:5000/api/health` untuk memastikan API aktif.

### 3. Jalankan frontend React

Buka terminal VS Code kedua:

```powershell
cd frontend
npm install
Copy-Item .env.example .env
npm run dev
```

Buka alamat yang muncul, biasanya `http://localhost:5173`.

### Akun demo lokal

| Peran | Username | Password |
|---|---|---|
| Pengurus | `pengurus` | `gmki12345` |
| Anggota | `anggota` | `gmki12345` |

Akun demo dibuat oleh `python seed.py`. Ganti password dan secret sebelum aplikasi dipakai sungguhan. Jangan mengunggah file `.env` ke GitHub.

## Alur Git sesuai milestone tugas

**Aturan utama:** `master` hanya menerima `README.md` pada milestone awal. File kode aplikasi tetap berada di branch fitur sampai dosen memberi instruksi berikutnya.

### A. Buat repository GitHub kosong

Buat repository bernama `GMKI-Sistem-Informasi-Organisasi` di akun GitHub. Jangan centang pembuatan README otomatis jika README lokal sudah tersedia.

Di folder proyek paling luar:

```bash
git init
git branch -M master
git remote add origin https://github.com/USERNAME/GMKI-Sistem-Informasi-Organisasi.git
```

Ganti `USERNAME` dengan username GitHub sendiri.

### B. Push README saja melalui branch `chore`

Pastikan hanya README yang masuk commit ini:

```bash
git switch -c chore/readme-project
git add README.md
git commit -m "chore: add project README"
git push -u origin chore/readme-project
```

Buka GitHub, buat Pull Request dari `chore/readme-project` ke `master`, lalu merge. Dengan cara ini, hanya README yang masuk ke `master` pada milestone awal.

### C. Push kode aplikasi ke branch fitur, bukan master

Setelah README selesai, kembali ke `master` yang sudah berisi README, lalu buat branch pengembangan:

```bash
git switch master
git pull origin master
git switch -c feat/gmki-website
```

Tambahkan file kode selain README dan push ke branch tersebut:

```bash
git add frontend backend database Dockerfile railway.toml vercel.json .gitignore
git commit -m "feat: build GMKI organization information system"
git push -u origin feat/gmki-website
```

**Jangan menjalankan `git push origin master` untuk kode aplikasi.** Periksa branch dan daftar file sebelum commit:

```bash
git branch --show-current
git status
```

Jika belum diminta dosen, jangan merge branch fitur ke `master`.

## Deployment untuk demo

Aplikasi lokal dan aplikasi deployment adalah dua hal berbeda. Demo harus menggunakan URL aplikasi yang sudah online, tetapi source code tetap disimpan di laptop agar bisa langsung dibuka dan diubah.

Contoh pembagian layanan:

1. **Frontend React:** deploy folder `frontend` ke Vercel. Build command `npm run build`, output folder `dist`, root directory `frontend`. Atur environment variable `VITE_API_URL` ke URL backend ditambah `/api`.
2. **Backend Python:** deploy service dari root proyek ke Railway menggunakan `Dockerfile` dan `railway.toml`. Atur environment variable `DB_HOST`, `DB_PORT`, `DB_USER`, `DB_PASSWORD`, `DB_NAME`, `JWT_SECRET_KEY`, `CORS_ORIGINS`, dan `PORT`.
3. **Database:** gunakan MySQL yang dapat diakses dari backend deployment. Isi kredensial database pada environment variable backend. Jalankan `database/schema.sql` pada database tersebut.

Setelah deploy, ubah `CORS_ORIGINS` backend menjadi URL frontend Vercel yang sebenarnya, dan `VITE_API_URL` frontend menjadi URL backend Railway yang sebenarnya. Redeploy keduanya setelah mengubah environment variable.

**Penting:** file konfigurasi deployment hanya menyiapkan cara build/start. Deployment belum dianggap berhasil sampai URL frontend dapat login dan membaca data dari database online. Jangan masukkan password database, JWT secret, atau file `.env` ke repository.

## Persiapan demo 7 menit

1. (1 menit) Jelaskan masalah pencatatan kegiatan dan jadwal organisasi.
2. (1 menit) Login sebagai anggota dan tunjukkan dashboard serta informasi kegiatan.
3. (1 menit) Tunjukkan jadwal kegiatan dan data kepanitiaan.
4. (2 menit) Login sebagai pengurus, tambah satu data contoh, lalu tunjukkan hasilnya.
5. (1 menit) Jelaskan React, Python Flask API, dan MySQL.
6. (1 menit) Tunjukkan aplikasi online dan simpulkan manfaatnya.

Sisakan 1 menit buffer transisi sesuai instruksi demo.

## Catatan data contoh

`backend/seed.py` memasukkan contoh MAPER GMKI 2026 dan Konferensi Cabang GMKI 2026. Periksa dan sesuaikan tanggal, tempat, serta susunan panitia dengan informasi resmi organisasi sebelum presentasi. Data contoh bukan pengumuman resmi.

## Status proyek

Starter project untuk tugas perkuliahan. Uji kembali koneksi MySQL, akun demo, hak akses, dan deployment pada lingkungan yang akan digunakan untuk presentasi.
