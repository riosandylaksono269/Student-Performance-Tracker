"""
tracker.mahasiswa
Kelas Mahasiswa: atribut nim, nama, _hadir_persen dengan property hadir_persen.
"""

class Mahasiswa:
    def __init__(self, nim, nama, hadir_persen=0):
        self.nim = str(nim)
        self.nama = str(nama)
        self._hadir_persen = 0
        self.hadir_persen = hadir_persen  # validasi otomatis

    def __repr__(self):
        return f"Mahasiswa(nim={self.nim!r}, nama={self.nama!r}, hadir_persen={self._hadir_persen})"

    @property
    def hadir_persen(self):
        return self._hadir_persen

    @hadir_persen.setter
    def hadir_persen(self, value):
        try:
            v = float(value)
        except Exception:
            raise ValueError("Persentase hadir harus berupa angka antara 0–100.")
        if not 0 <= v <= 100:
            raise ValueError("Persentase hadir harus berada di antara 0 dan 100.")
        self._hadir_persen = v

    def info(self):
        return f"{self.nim} - {self.nama} (Hadir: {self._hadir_persen}%)"
