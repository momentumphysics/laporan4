from bson.objectid import ObjectId
from flask import Flask, redirect, render_template, request, url_for
from pymongo import MongoClient

app = Flask(__name__)

# ==========================================
# A. KONEKSI MONGO CLIENT (NIM: 040)
# ==========================================
client = MongoClient("mongodb://localhost:27017/")
db = client["praktikum_mongodb040"]
col = db["mahasiswa040"]

# Seeding Data Awal (Minimal 6 Dokumen)
if col.count_documents({}) == 0:
    data_awal = [
        {
            "nama": "Muh. Abdillah HM",
            "nim": "60200123040",
            "semester": 6,
            "jurusan": "Teknik Informatika",
        },
        {
            "nama": "Ahmad Fauzan",
            "nim": "60200123001",
            "semester": 6,
            "jurusan": "Teknik Informatika",
        },
        {
            "nama": "Siti Nurhaliza",
            "nim": "60200123015",
            "semester": 6,
            "jurusan": "Sistem Informasi",
        },
        {
            "nama": "Rian Hidayat",
            "nim": "60200123022",
            "semester": 6,
            "jurusan": "Teknik Komputer",
        },
        {
            "nama": "Citra Lestari",
            "nim": "60200123035",
            "semester": 6,
            "jurusan": "Teknik Informatika",
        },
        {
            "nama": "Fadel Muhammad",
            "nim": "60200123039",
            "semester": 6,
            "jurusan": "Sistem Informasi",
        },
    ]
    col.insert_many(data_awal)
    print("6 Data awal berhasil dimasukkan ke collection mahasiswa040!")

# ==========================================
# B. ROUTE CRUD
# ==========================================


# READ - Menampilkan semua data
@app.route("/")
def index():
    # Mengonversi cursor ke list objek Python agar aman diolah Jinja2
    semua_mahasiswa = list(col.find())
    return render_template("index.html", mahasiswa=semua_mahasiswa)


# CREATE - Menambahkan data mahasiswa baru
@app.route("/tambah", methods=["POST"])
def tambah_mahasiswa():
    nama = request.form.get("nama")
    nim = request.form.get("nim")
    semester = int(request.form.get("semester"))
    jurusan = request.form.get("jurusan")

    col.insert_one({"nama": nama, "nim": nim, "semester": semester, "jurusan": jurusan})
    return redirect(url_for("index"))


# UPDATE - Mengubah data mahasiswa berdasarkan ObjectId
@app.route("/edit/<id>", methods=["GET", "POST"])
def edit_mahasiswa(id):
    if request.method == "POST":
        nama = request.form.get("nama")
        nim = request.form.get("nim")
        semester = int(request.form.get("semester"))
        jurusan = request.form.get("jurusan")

        # Konversi string ID ke ObjectId MongoDB saat update_one
        col.update_one(
            {"_id": ObjectId(id)},
            {
                "$set": {
                    "nama": nama,
                    "nim": nim,
                    "semester": semester,
                    "jurusan": jurusan,
                }
            },
        )
        return redirect(url_for("index"))
    else:
        mhs = col.find_one({"_id": ObjectId(id)})
        return render_template("edit.html", mhs=mhs)


# DELETE - Menghapus data berdasarkan ObjectId
@app.route("/hapus/<id>")
def hapus_mahasiswa(id):
    # Konversi string ID ke ObjectId MongoDB saat delete_one
    col.delete_one({"_id": ObjectId(id)})
    return redirect(url_for("index"))


if __name__ == "__main__":
    app.run(debug=True)
