from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field

app = FastAPI(title="API KRS")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 1. Model Request & Response dengan aturan kode, nama, dan SKS
class MatkulIn(BaseModel):
    kode: str = Field(..., min_length=4, max_length=10, pattern=r"^[A-Z]{2}\d{3}$")
    nama: str = Field(..., min_length=3, max_length=100)
    sks: int = Field(..., ge=1, le=6)

class MatkulOut(BaseModel):
    kode: str
    nama: str
    sks: int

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

@app.get("/matkul")
def ambil_matkul(sks: int | None = None, batas: int = 13):
    hasil = DAFTAR_MATKUL
    if sks is not None:
        hasil = [m for m in hasil if m["sks"] == sks]
    return {"total": len(hasil[:batas]), "data": hasil[:batas]}

@app.get("/matkul/{kode}", response_model=MatkulOut)
def detail_matkul(kode: str):
    for m in DAFTAR_MATKUL:
        if m["kode"].lower() == kode.lower():
            return m
    raise HTTPException(status_code=404, detail=f"Mata kuliah dengan kode '{kode}' tidak ditemukan")

# 2. POST /matkul membalas 201; kode yang sudah ada ditolak 409
@app.post("/matkul", response_model=MatkulOut, status_code=201)
def tambah_matkul(data: MatkulIn):
    for m in DAFTAR_MATKUL:
        if m["kode"].lower() == data.kode.lower():
            raise HTTPException(status_code=409, detail=f"Kode mata kuliah '{data.kode}' sudah terdaftar")
    matkul_baru = data.model_dump()
    DAFTAR_MATKUL.append(matkul_baru)
    return matkul_baru

# 4. PUT /matkul/{kode} membalas 404 bila kode tidak ada
@app.put("/matkul/{kode}", response_model=MatkulOut)
def ubah_matkul(kode: str, data: MatkulIn):
    for i, m in enumerate(DAFTAR_MATKUL):
        if m["kode"].lower() == kode.lower():
            matkul_update = data.model_dump()
            DAFTAR_MATKUL[i] = matkul_update
            return matkul_update
    raise HTTPException(status_code=404, detail=f"Mata kuliah dengan kode '{kode}' tidak ditemukan")

@app.get("/halo/{nama}")
def sapa_nama(nama: str):
    return {"pesan": f"Halo, {nama}! Selamat datang di API KRS."}