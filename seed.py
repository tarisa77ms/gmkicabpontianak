from werkzeug.security import generate_password_hash
from db import query_one, change_data

def add_user(name, username, password, role):
    found = query_one("SELECT id FROM users WHERE username=%s", (username,))
    if not found:
        change_data("INSERT INTO users (nama,username,password_hash,role) VALUES (%s,%s,%s,%s)",
                    (name, username, generate_password_hash(password), role))

def main():
    add_user("Pengurus GMKI", "pengurus", "gmki12345", "pengurus")
    add_user("Anggota GMKI", "anggota", "gmki12345", "anggota")
    activity = query_one("SELECT id FROM kegiatan WHERE nama_kegiatan=%s", ("MAPER GMKI 2026",))
    if not activity:
        aid = change_data("INSERT INTO kegiatan (nama_kegiatan,tanggal_mulai,tanggal_selesai,tempat,deskripsi,status) VALUES (%s,%s,%s,%s,%s,%s)",
            ("MAPER GMKI 2026","2026-10-24","2026-10-25","STAK Abdi Wacana Kalimantan Barat","Masa Perkenalan GMKI Cabang Pontianak 2026.","Selesai"))
        change_data("INSERT INTO kepanitiaan (kegiatan_id,nama,jabatan,divisi) VALUES (%s,%s,%s,%s)",
                    (aid,"Tarisa Arselia","Ketua Panitia","Panitia Inti"))
        change_data("INSERT INTO jadwal (kegiatan_id,tanggal,waktu,keterangan) VALUES (%s,%s,%s,%s)",
                    (aid,"2026-10-24","08:00:00","Hari pertama Masa Perkenalan"))
    conference = query_one("SELECT id FROM kegiatan WHERE nama_kegiatan=%s", ("Konferensi Cabang GMKI 2026",))
    if not conference:
        cid = change_data("INSERT INTO kegiatan (nama_kegiatan,tanggal_mulai,tempat,deskripsi,status) VALUES (%s,%s,%s,%s,%s)",
            ("Konferensi Cabang GMKI 2026","2026-12-06","Tempat akan dikonfirmasi","Jadwal rencana kegiatan; perbarui sesuai informasi resmi.","Akan Datang"))
        change_data("INSERT INTO jadwal (kegiatan_id,tanggal,keterangan) VALUES (%s,%s,%s)",
                    (cid,"2026-12-06","Konferensi Cabang dan pemilihan kepengurusan"))
    print("Data contoh dibuat. Akun: pengurus/gmki12345 dan anggota/gmki12345")

if __name__ == "__main__":
    main()
