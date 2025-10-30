# 🧮 Sistem Penilaian Mahasiswa (CLI)

Proyek ini adalah aplikasi **Python berbasis terminal (CLI)** untuk mencatat data mahasiswa, mengatur kehadiran, memberikan nilai, dan menampilkan hasil rekap akhir beserta predikat otomatis.  
Seluruh data dikelola secara _in-memory_ tanpa database.

---

## 📁 Struktur Folder
```
📦 sistem_penilaian/
│
├── app.py                 # File utama (jalankan program di sini)
│
└── tracker/
    ├── __init__.py
    ├── mahasiswa.py       # Class Mahasiswa
    ├── penilaian.py       # Class Penilaian
    └── rekap_kelas.py     # Class RekapKelas (menampung semua data)
```

---

## ⚙️ Cara Menjalankan
1. Pastikan Python 3 sudah terinstal di komputer kamu.  
   Cek dengan:
   ```bash
   python --version
   ```
2. Buka terminal atau CMD di folder proyek ini.
3. Jalankan aplikasi:
   ```bash
   python app.py
   ```
4. Pilih menu yang tersedia.

---

## 📋 Menu Utama
| No | Menu | Deskripsi |
|----|------|------------|
| 1 | Tambah Mahasiswa | Menambahkan data mahasiswa baru |
| 2 | Input Kehadiran | Mengatur persentase kehadiran mahasiswa |
| 3 | Input Nilai | Memberikan nilai (Quiz, Tugas, UTS, UAS) |
| 4 | Tampilkan Semua Data | Menampilkan semua data mahasiswa beserta nilai dan predikat |
| 5 | Hasil Rekap | Menampilkan rekap nilai akhir semua mahasiswa |
| 0 | Keluar | Menutup program |

---

## 🧩 Kelas & Fungsinya

### 1. `Mahasiswa`
Menyimpan data dasar mahasiswa:
- `nim`
- `nama`
- `hadir_persen`

### 2. `Penilaian`
Menghitung nilai akhir berdasarkan bobot:
- Quiz: 10%
- Tugas: 20%
- UTS: 30%
- UAS: 40%

Fungsi:
```python
nilai_akhir() -> float
```

### 3. `RekapKelas`
Mengelola seluruh data mahasiswa & nilai:
- `tambah_mahasiswa(nim, nama, hadir_persen)`
- `set_hadir(nim, hadir_persen)`
- `set_penilaian(nim, quiz, tugas, uts, uas)`
- `rekap()` → Mengembalikan semua data nilai akhir dan predikat

Predikat otomatis:
| Nilai Akhir | Predikat |
|--------------|-----------|
| ≥ 85 | A |
| 70–84 | B |
| 60–69 | C |
| 40–59 | D |
| < 40 | E |

---

## 🧠 Contoh Penggunaan
```
=== SISTEM PENILAIAN MAHASISWA ===
1. Tambah Mahasiswa
2. Input Kehadiran
3. Input Nilai
4. Tampilkan Semua Data
5. Hasil Rekap
0. Keluar
Pilih menu: 1
Masukkan NIM: 123
Masukkan Nama: Rio
Mahasiswa berhasil ditambahkan!

Pilih menu: 3
Masukkan NIM: 123
Nilai Quiz: 80
Nilai Tugas: 85
Nilai UTS: 78
Nilai UAS: 90
Data nilai berhasil disimpan!

Pilih menu: 5
=====================================
NIM: 123 | Nama: Rio
Hadir: 0% | Nilai Akhir: 84.7 | Predikat: B
=====================================
```

---

## 📄 Lisensi
Proyek ini dibuat untuk keperluan **tugas praktikum pemrograman Python** dan bersifat bebas untuk digunakan atau dimodifikasi.
"# Student-Performance-Tracker" 
