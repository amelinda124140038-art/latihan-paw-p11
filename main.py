from fastapi import FastAPI, HTTPException, Response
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
]

@app.get("/")
def beranda():
    return {"pesan": "API KRS berjalan"}

# 1. READ ALL (200)
@app.get("/matkul")
def ambil_matkul(sks: int | None = None, batas: int = 13):
    hasil = DAFTAR_MATKUL
    if sks is not None:
        hasil = [m for m in hasil if m["sks"] == sks]
    return {"total": len(hasil[:batas]), "data": hasil[:batas]}

# 2. READ ONE (200 / 404)
@app.get("/matkul/{kode}", response_model=MatkulOut)
def detail_matkul(kode: str):
    for m in DAFTAR_MATKUL:
        if m["kode"].lower() == kode.lower():
            return m
    raise HTTPException(status_code=404, detail=f"Mata kuliah '{kode}' tidak ditemukan")

# 3. CREATE (201 / 409)
@app.post("/matkul", response_model=MatkulOut, status_code=201)
def tambah_matkul(data: MatkulIn):
    for m in DAFTAR_MATKUL:
        if m["kode"].lower() == data.kode.lower():
            raise HTTPException(status_code=409, detail=f"Kode '{data.kode}' sudah terdaftar")
    matkul_baru = data.model_dump()
    DAFTAR_MATKUL.append(matkul_baru)
    return matkul_baru

# 4. UPDATE (200 / 404)
@app.put("/matkul/{kode}", response_model=MatkulOut)
def ubah_matkul(kode: str, data: MatkulIn):
    for i, m in enumerate(DAFTAR_MATKUL):
        if m["kode"].lower() == kode.lower():
            matkul_update = data.model_dump()
            DAFTAR_MATKUL[i] = matkul_update
            return matkul_update
    raise HTTPException(status_code=404, detail=f"Mata kuliah '{kode}' tidak ditemukan")

# 5. DELETE (204 / 404)
@app.delete("/matkul/{kode}", status_code=204)
def hapus_matkul(kode: str):
    for i, m in enumerate(DAFTAR_MATKUL):
        if m["kode"].lower() == kode.lower():
            DAFTAR_MATKUL.pop(i)
            return Response(status_code=204)
    raise HTTPException(status_code=404, detail=f"Mata kuliah '{kode}' tidak ditemukan")