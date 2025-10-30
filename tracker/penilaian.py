"""
tracker.penilaian
Kelas Penilaian: quiz, tugas, uts, uas. Method nilai_akhir() dengan bobot.
"""

class Penilaian:
    def __init__(self, quiz=0, tugas=0, uts=0, uas=0):
        # Jangan panggil setter langsung kalau masih None
        self._quiz = 0
        self._tugas = 0
        self._uts = 0
        self._uas = 0

        # Hanya validasi jika nilai diberikan (bukan None)
        if quiz is not None:
            self.quiz = quiz
        if tugas is not None:
            self.tugas = tugas
        if uts is not None:
            self.uts = uts
        if uas is not None:
            self.uas = uas

    def __repr__(self):
        return f"Penilaian(quiz={self.quiz}, tugas={self.tugas}, uts={self.uts}, uas={self.uas})"

    def _validate(self, value):
        """Validasi nilai antara 0–100"""
        try:
            v = float(value)
        except Exception:
            raise ValueError("Nilai harus berupa angka antara 0–100.")
        if not 0 <= v <= 100:
            raise ValueError("Nilai harus berada di antara 0 dan 100.")
        return v

    @property
    def quiz(self):
        return self._quiz

    @quiz.setter
    def quiz(self, v):
        self._quiz = self._validate(v)

    @property
    def tugas(self):
        return self._tugas

    @tugas.setter
    def tugas(self, v):
        self._tugas = self._validate(v)

    @property
    def uts(self):
        return self._uts

    @uts.setter
    def uts(self, v):
        self._uts = self._validate(v)

    @property
    def uas(self):
        return self._uas

    @uas.setter
    def uas(self, v):
        self._uas = self._validate(v)

    def nilai_akhir(self):
        """
        Hitung nilai akhir:
        quiz 15%, tugas 25%, uts 25%, uas 35%
        """
        return (
            (self.quiz * 0.15) +
            (self.tugas * 0.25) +
            (self.uts * 0.25) +
            (self.uas * 0.35)
        )
