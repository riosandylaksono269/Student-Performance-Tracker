"""
app.py
Aplikasi CLI Student Performance Tracker
"""

import csv
import os
from tracker import RekapKelas, build_markdown_report, save_text

DATA_DIR = "data"
OUT_DIR = "out"
ATT_FILE = os.path.join(DATA_DIR, "attendance.csv")
GRD_FILE = os.path.join(DATA_DIR, "grades.csv")
OUT_FILE = os.path.join(OUT_DIR, "report.md")


def load_from_csv(rekap: "RekapKelas"):
    """Muat data mahasiswa dan nilai dari CSV"""
    if os.path.exists(ATT_FILE):
        with open(ATT_FILE, newline='', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            for row in reader:
                try:
                    rekap.tambah_mahasiswa(
                        row['nim'], row['nama'], float(row.get('hadir_persen', 0))
                    )
                except Exception as e:
                    print("❌ Error saat memuat attendance:", e)

    if os.path.exists(GRD_FILE):
        with open(GRD_FILE, newline='', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            for row in reader:
                nim = row.get('nim')
                if not nim:
                    continue
                if nim not in rekap._data:
                    rekap.tambah_mahasiswa(nim, row.get('nama', 'Unknown'), 0)
                try:
                    rekap.set_penilaian(
                        nim,
                        quiz=float(row.get('quiz', 0)),
                        tugas=float(row.get('tugas', 0)),
                        uts=float(row.get('uts', 0)),
                        uas=float(row.get('uas', 0)),
                    )
                except Exception as e:
                    print("❌ Error saat memuat grades:", e)


def save_to_csv(rekap: "RekapKelas"):
    """Simpan data mahasiswa ke attendance.csv"""
    os.makedirs(DATA_DIR, exist_ok=True)
    with open(ATT_FILE, mode="w", newline='', encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["nim", "nama", "hadir_persen"])
        for nim, record in rekap._data.items():
            m = record["mhs"]
            writer.writerow([m.nim, m.nama, m.hadir_persen])


def print_menu():
    print("\n=== 🎓 Student Performance Tracker ===")
    print("1) Muat data dari CSV")
    print("2) Tambah mahasiswa")
    print("3) Ubah presensi")
    print("4) Ubah nilai")
    print("5) Lihat rekap")
    print("6) Simpan laporan Markdown")
    print("7) Keluar")


def main():
    rk = RekapKelas()

    # otomatis buat folder jika belum ada
    os.makedirs(DATA_DIR, exist_ok=True)
    os.makedirs(OUT_DIR, exist_ok=True)

    while True:
        print_menu()
        choice = input("Pilih (1-7): ").strip()

        if choice == "1":
            load_from_csv(rk)
            print("✅ Data berhasil dimuat dari folder 'data/'.")

        elif choice == "2":
            nim = input("Masukkan NIM: ").strip()
            nama = input("Masukkan Nama: ").strip()
            hadir = input("Persentase kehadiran [%]: ").strip() or "0"
            try:
                rk.tambah_mahasiswa(nim, nama, float(hadir))
                save_to_csv(rk)
                print(f"✅ Mahasiswa '{nama}' berhasil ditambahkan dan disimpan.")
            except Exception as e:
                print("❌ Gagal menambah mahasiswa:", e)

        elif choice == "3":
            nim = input("Masukkan NIM mahasiswa: ").strip()
            hadir = input("Persentase kehadiran baru [%]: ").strip()
            try:
                rk.set_hadir(nim, float(hadir))
                save_to_csv(rk)
                print("✅ Presensi berhasil diperbarui.")
            except Exception as e:
                print("❌ Gagal memperbarui presensi:", e)

        elif choice == "4":
            nim = input("Masukkan NIM mahasiswa: ").strip()
            print("Kosongkan nilai jika tidak ingin diubah.")
            quiz = input("Quiz: ").strip()
            tugas = input("Tugas: ").strip()
            uts = input("UTS: ").strip()
            uas = input("UAS: ").strip()
            try:
                rk.set_penilaian(
                    nim,
                    quiz=float(quiz) if quiz else None,
                    tugas=float(tugas) if tugas else None,
                    uts=float(uts) if uts else None,
                    uas=float(uas) if uas else None,
                )
                print("✅ Nilai berhasil diperbarui.")
            except Exception as e:
                print("❌ Gagal memperbarui nilai:", e)

        elif choice == "5":
            recs = rk.rekap()
            if not recs:
                print("⚠️  Belum ada data untuk ditampilkan.")
            else:
                print("\n| NIM | Nama | Hadir (%) | Nilai Akhir | Predikat |")
                print("|-----|------|------------|--------------|-----------|")
                for r in recs:
                    print(f"| {r['nim']} | {r['nama']} | {r['hadir_persen']:.1f} | {r['nilai_akhir']:.2f} | {r['predikat']} |")

        elif choice == "6":
            recs = rk.rekap()
            md = build_markdown_report(recs)
            save_text(OUT_FILE, md)
            print("✅ Laporan disimpan ke:", OUT_FILE)

        elif choice == "7":
            print("👋 Program selesai. Sampai jumpa!")
            break

        else:
            print("❌ Pilihan tidak valid. Coba lagi.")

        print("-" * 60)


if __name__ == "__main__":
    main()
