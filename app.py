import os
from flask import Flask, request, jsonify
from flask_cors import CORS
from werkzeug.security import check_password_hash
from dotenv import load_dotenv
from db import query_all, query_one, change_data
from auth import make_token, login_required

load_dotenv()
app = Flask(__name__)
origins = [x.strip() for x in os.getenv("CORS_ORIGINS", "http://localhost:5173").split(",")]
CORS(app, resources={r"/api/*": {"origins": origins}})

@app.get("/api/health")
def health():
    return jsonify({"message": "Backend GMKI berjalan."})

@app.post("/api/login")
def login():
    body = request.get_json(silent=True) or {}
    username = body.get("username", "").strip()
    password = body.get("password", "")
    if not username or not password:
        return jsonify({"message": "Username dan password wajib diisi."}), 400
    user = query_one("SELECT * FROM users WHERE username=%s", (username,))
    if not user or not check_password_hash(user["password_hash"], password):
        return jsonify({"message": "Username atau password salah."}), 401
    token = make_token(user)
    return jsonify({"token": token, "user": {
        "id": user["id"], "nama": user["nama"],
        "username": user["username"], "role": user["role"]
    }})

@app.get("/api/dashboard")
@login_required()
def dashboard():
    return jsonify({
        "total_kegiatan": query_one("SELECT COUNT(*) AS n FROM kegiatan")["n"],
        "total_jadwal": query_one("SELECT COUNT(*) AS n FROM jadwal")["n"],
        "total_kepanitiaan": query_one("SELECT COUNT(*) AS n FROM kepanitiaan")["n"],
    })

@app.get("/api/kegiatan")
@login_required()
def get_kegiatan():
    return jsonify(query_all("SELECT * FROM kegiatan ORDER BY tanggal_mulai DESC"))

@app.post("/api/kegiatan")
@login_required(roles=["pengurus"])
def add_kegiatan():
    b = request.get_json(silent=True) or {}
    if not b.get("nama_kegiatan") or not b.get("tanggal_mulai") or not b.get("tempat"):
        return jsonify({"message": "Nama, tanggal mulai, dan tempat wajib diisi."}), 400
    new_id = change_data(
        "INSERT INTO kegiatan (nama_kegiatan,tanggal_mulai,tanggal_selesai,tempat,deskripsi,status) VALUES (%s,%s,%s,%s,%s,%s)",
        (b["nama_kegiatan"], b["tanggal_mulai"], b.get("tanggal_selesai") or None,
         b["tempat"], b.get("deskripsi",""), b.get("status","Akan Datang"))
    )
    return jsonify({"message": "Kegiatan ditambahkan.", "id": new_id}), 201

@app.delete("/api/kegiatan/<int:item_id>")
@login_required(roles=["pengurus"])
def delete_kegiatan(item_id):
    change_data("DELETE FROM kegiatan WHERE id=%s", (item_id,))
    return jsonify({"message": "Kegiatan dihapus."})

@app.get("/api/jadwal")
@login_required()
def get_jadwal():
    return jsonify(query_all("SELECT j.*, k.nama_kegiatan FROM jadwal j JOIN kegiatan k ON k.id=j.kegiatan_id ORDER BY j.tanggal,j.waktu"))

@app.post("/api/jadwal")
@login_required(roles=["pengurus"])
def add_jadwal():
    b = request.get_json(silent=True) or {}
    if not b.get("kegiatan_id") or not b.get("tanggal") or not b.get("keterangan"):
        return jsonify({"message": "Kegiatan, tanggal, dan keterangan wajib diisi."}), 400
    new_id = change_data("INSERT INTO jadwal (kegiatan_id,tanggal,waktu,keterangan) VALUES (%s,%s,%s,%s)",
        (b["kegiatan_id"], b["tanggal"], b.get("waktu") or None, b["keterangan"]))
    return jsonify({"message": "Jadwal ditambahkan.", "id": new_id}), 201

@app.delete("/api/jadwal/<int:item_id>")
@login_required(roles=["pengurus"])
def delete_jadwal(item_id):
    change_data("DELETE FROM jadwal WHERE id=%s", (item_id,))
    return jsonify({"message": "Jadwal dihapus."})

@app.get("/api/kepanitiaan")
@login_required()
def get_kepanitiaan():
    return jsonify(query_all("SELECT p.*, k.nama_kegiatan FROM kepanitiaan p JOIN kegiatan k ON k.id=p.kegiatan_id ORDER BY k.tanggal_mulai DESC"))

@app.post("/api/kepanitiaan")
@login_required(roles=["pengurus"])
def add_kepanitiaan():
    b = request.get_json(silent=True) or {}
    if not b.get("kegiatan_id") or not b.get("nama") or not b.get("jabatan"):
        return jsonify({"message": "Kegiatan, nama, dan jabatan wajib diisi."}), 400
    new_id = change_data("INSERT INTO kepanitiaan (kegiatan_id,nama,jabatan,divisi) VALUES (%s,%s,%s,%s)",
        (b["kegiatan_id"], b["nama"], b["jabatan"], b.get("divisi","")))
    return jsonify({"message": "Data panitia ditambahkan.", "id": new_id}), 201

@app.delete("/api/kepanitiaan/<int:item_id>")
@login_required(roles=["pengurus"])
def delete_kepanitiaan(item_id):
    change_data("DELETE FROM kepanitiaan WHERE id=%s", (item_id,))
    return jsonify({"message": "Data panitia dihapus."})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.getenv("PORT", 5000)),
            debug=os.getenv("FLASK_DEBUG", "0") == "1")
