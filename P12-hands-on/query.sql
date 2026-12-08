-- 1. Tambahkan diri sendiri ke tabel mahasiswa (hanya kolom nim dan nama)
INSERT INTO mahasiswa (nim, nama)
VALUES ('124140038', 'Amelinda');

-- 2. Ambil tiga mata kuliah lewat INSERT ke krs (semester 3)
INSERT INTO krs (mahasiswa_id, matkul_id, semester)
VALUES 
    ((SELECT id FROM mahasiswa WHERE nim = '124140038'), 1, 3),
    ((SELECT id FROM mahasiswa WHERE nim = '124140038'), 2, 3),
    ((SELECT id FROM mahasiswa WHERE nim = '124140038'), 3, 3);

-- 3. Query KRS lengkap semester 3 dengan JOIN tiga tabel
SELECT 
    m.nim,
    m.nama AS nama_mahasiswa,
    mk.kode AS kode_matkul,
    mk.nama AS nama_matkul,
    mk.sks,
    k.semester
FROM krs k
JOIN mahasiswa m ON k.mahasiswa_id = m.id
JOIN matkul mk ON k.matkul_id = mk.id
WHERE k.semester = 3
ORDER BY m.nim, mk.kode;

-- 4. Query total SKS per mahasiswa yang di atas 6 (GROUP BY dan HAVING)
SELECT 
    m.nim,
    m.nama AS nama_mahasiswa,
    SUM(mk.sks) AS total_sks
FROM krs k
JOIN mahasiswa m ON k.mahasiswa_id = m.id
JOIN matkul mk ON k.matkul_id = mk.id
GROUP BY m.id, m.nim, m.nama
HAVING SUM(mk.sks) > 6;