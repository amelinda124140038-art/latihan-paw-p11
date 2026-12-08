from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="API KRS")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

DAFTAR_MATKUL = [
    {"kode": "IF101", "nama": "Pemrograman Web", "sks": 3},
    {"kode": "IF102", "nama": "Basis Data", "sks": 3},
    {"kode": "IF103", "nama": "Algoritma dan Struktur Data", "sks": 4},
    {"kode": "IF104", "nama": "Jaringan Komputer", "sks": 3},
    {"kode": "IF105", "nama": "Sistem Operasi", "sks": 3},
    {"kode": "IF106", "nama": "Kecerdasan Buatan", "sks": 3},
    {"kode": "IF107", "nama": "Rekayasa Perangkat Lunak", "sks": 3},
    {"kode": "IF108", "nama": "Matematika Diskrit", "sks": 2},
    {"kode": "IF109", "nama": "Pemrograman Mobile", "sks": 3},
    {"kode": "IF110", "nama": "Keamanan Informasi", "sks": 3},
    {"kode": "IF111", "nama": "Interaksi Manusia dan Komputer", "sks": 2},
    {"kode": "IF112", "nama": "Komputasi Awan", "sks": 3},
    {"kode": "IF113", "nama": "Data Mining", "sks": 3},
    {"kode": "IF114", "nama": "Manajemen Proyek TI", "sks": 2},
]

@app.get("/")
def beranda():
    return {"pesan": "API KRS berjalan"}

# TODO 1: GET /matkul dengan query sks opsional dan batas bawaan 5 + A (5 + 8 = 13)
@app.get("/matkul")
def ambil_matkul(sks: int | None = None, batas: int = 13):
    hasil = DAFTAR_MATKUL
    if sks is not None:
        hasil = [m for m in hasil if m["sks"] == sks]
    return {"total": len(hasil[:batas]), "data": hasil[:batas]}

# TODO 2: GET /matkul/{kode} yang membalas 404 bila tidak ada
@app.get("/matkul/{kode}")
def detail_matkul(kode: str):
    for m in DAFTAR_MATKUL:
        if m["kode"].lower() == kode.lower():
            return m
    raise HTTPException(status_code=404, detail=f"Mata kuliah dengan kode '{kode}' tidak ditemukan")

# Nomor 4: GET /halo/{nama} yang membalas pesan sapaan
@app.get("/halo/{nama}")
def sapa_nama(nama: str):
    return {"pesan": f"Halo, {nama}! Selamat datang di API KRS."}