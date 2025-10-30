"""
tracker.rekap_kelas
Menampung banyak Mahasiswa dan Penilaian, operasi tambah, set_hadir, set_penilaian, rekap, predikat.
"""

from .mahasiswa import Mahasiswa
from .penilaian import Penilaian

class RekapKelas:
    def __init__(self):
        # struktur: { nim: {'mhs': Mahasiswa(), 'nilai': Penilaian()} }
        self._data = {}

    def tambah_mahasiswa(self, nim, nama, hadir_persen=0):
        """Tambah mahasiswa baru. Jika sudah ada, update nama/hadir."""
        if nim in self._data:
            m = self._data[nim]['mhs']
            m.nama = nama
            m.hadir_persen = hadir_persen
        else:
            m = Mahasiswa(nim, nama, hadir_persen)
            p = Penilaian()
            self._data[str(nim)] = {'mhs': m, 'nilai': p}

    def set_hadir(self, nim, hadir_persen):
        """Set presensi mahasiswa."""
        n = str(nim)
        if n not in self._data:
            raise KeyError("Mahasiswa tidak ditemukan.")
        self._data[n]['mhs'].hadir_persen = hadir_persen

    def set_penilaian(self, nim, quiz=None, tugas=None, uts=None, uas=None):
        """Set nilai; passing None berarti tidak diubah."""
        n = str(nim)
        if n not in self._data:
            raise KeyError("Mahasiswa tidak ditemukan.")
        p = self._data[n]['nilai']
        if quiz is not None:
            p.quiz = quiz
        if tugas is not None:
            p.tugas = tugas
        if uts is not None:
            p.uts = uts
        if uas is not None:
            p.uas = uas

    def _predikat(self, nilai_akhir):
        """Mapping nilai akhir ke huruf A-E."""
        if nilai_akhir >= 85:
            return "A"
        if nilai_akhir >= 70:
            return "B"
        if nilai_akhir >= 60:
            return "C"
        if nilai_akhir >= 40:
            return "D"
        return "E"

    def rekap(self, filter_bawah=None):
        """
        Kembalikan list of dict:
        [{'nim':..., 'nama':..., 'hadir':..., 'nilai_akhir':..., 'predikat':...}, ...]
        Jika filter_bawah diberikan (angka), hanya mahasiswa dengan nilai_akhir < filter_bawah dikembalikan.
        """
        out = []
        for nim, v in sorted(self._data.items()):
            m = v['mhs']
            p = v['nilai']
            nilai_akhir = p.nilai_akhir()
            pred = self._predikat(nilai_akhir)
            rec = {
                'nim': m.nim,
                'nama': m.nama,
                'hadir_persen': m.hadir_persen,
                'nilai_akhir': round(nilai_akhir, 2),
                'predikat': pred
            }
            if filter_bawah is not None:
                try:
                    th = float(filter_bawah)
                except:
                    th = None
                if th is not None and rec['nilai_akhir'] >= th:
                    continue
            out.append(rec)
        return out
