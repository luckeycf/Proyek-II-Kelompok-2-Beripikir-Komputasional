# Tugas Besar II Mata Kuliah Berpikir Komputasional
# Institut Teknologi Bandung
# WI1102 Berpikir Komputasional - Kelas 33 - Semester 1 2026/2027
# Dosen: Dody Dharma, Ph.D.

# Anggota Kelompok:
# 16526115 Raffalian Abrari Yusuf
# 16526223 Mitchell Theodore A. T. Noya
# 16526157 Mahmud Adam Mukarim
# 19626085 Lucky Lukman Zhamil

# PROGRAM SISTEM PENCARIAN KELOMPOK BELAJAR MAHASISWA
# Program mencari teman belajar berdasarkan mata kuliah, hari, dan waktu luang.

# KAMUS
# String (str)  : nama, nim, matkul, hari, rentang, nim_cari, hari_cari, matkul_cari, jam_teks, teks, pertanyaan, pilih, mulai_teks, selesai_teks
# Integer (int) : no, jam, menit, mulai, selesai, jam_cari
# Boolean (bool): ada, cocok
# List          : DAFTAR_MATKUL, data
# Dictionary    : mhs = data seorang mahasiswa yang berisi nama, NIM, mata kuliah, hari, dan rentang waktu

# ALGORITMA

DAFTAR_MATKUL = [
    "Fisika Dasar I",
    "Kimia Dasar I",
    "Matematika I",
    "Berpikir Komputasional",
    "Pengantar Prinsip Keberlanjutan",
    "Laboratorium Fisika Dasar",
    "Laboratorium Interaksi Komputer",
    "Bahasa Indonesia"
]

# fungsi untuk meminta input teks dari pengguna
def minta_teks(pertanyaan):
    teks = input(pertanyaan).strip()
    if teks.lower() == "batal":
        return None
    return teks

# fungsi untuk meminta input mata kuliah dari pengguna
def minta_mata_kuliah():
    print("\nMata kuliah yang tersedia:")

    for no in range(len(DAFTAR_MATKUL)):
        print(str(no + 1) + ". " + DAFTAR_MATKUL[no])

    while True:
        pilih = minta_teks("Pilih nomor mata kuliah: ")

        if pilih is None:
            return None

        if pilih.isdigit():
            no = int(pilih)

            if 1 <= no <= len(DAFTAR_MATKUL):
                return DAFTAR_MATKUL[no - 1]

        print("Pilihan tidak valid. Masukkan nomor dari daftar.")

# fungsi untuk mengubah format jam menjadi menit
def waktu_ke_menit(teks):
    bagian = teks.strip().split(":")

    if len(bagian) != 2 or len(bagian[0]) != 2 or len(bagian[1]) != 2:
        raise ValueError

    jam = int(bagian[0])
    menit = int(bagian[1])

    if jam < 0 or jam > 23 or menit < 0 or menit > 59:
        raise ValueError

    return jam * 60 + menit

# fungsi untuk meminta input jam dari pengguna dengan validasi
def minta_jam(pertanyaan):
    while True:
        teks = minta_teks(pertanyaan)

        if teks is None:
            return None

        try:
            return waktu_ke_menit(teks), teks
        except ValueError:
            print("Format jam salah. Gunakan HH:MM, contohnya 15:23.")

# fungsi untuk meminta input rentang waktu dari pengguna
def minta_rentang_waktu():
    while True:
        hasil_mulai = minta_jam("Jam mulai (contoh 15:00): ")
        if hasil_mulai is None:
            return None

        mulai, mulai_teks = hasil_mulai

        hasil_selesai = minta_jam("Jam selesai (contoh 16:00): ")
        if hasil_selesai is None:
            return None

        selesai, selesai_teks = hasil_selesai

        if selesai > mulai:
            return mulai_teks + "-" + selesai_teks

        print("Jam selesai harus lebih akhir daripada jam mulai.")

# fungsi untuk menambahkan data mahasiswa ke dalam list
def tambah_mahasiswa(data):
    print("\nTambah Data Mahasiswa")
    print("Ketik 'batal' kapan saja untuk kembali ke menu.")

    nama = minta_teks("Nama: ")
    if nama is None:
        print("Input dibatalkan.")
        return

    nim = minta_teks("NIM: ")
    if nim is None:
        print("Input dibatalkan.")
        return

    hari = minta_teks("Hari yang tersedia: ")
    if hari is None:
        print("Input dibatalkan.")
        return
    hari = hari.lower()

    if nama == "" or nim == "" or hari == "":
        print("Nama, NIM, dan hari wajib diisi. Data tidak disimpan.")
        return

    for mhs in data:
        if mhs["nim"] == nim:
            print("NIM tersebut sudah terdaftar.")
            return

    matkul = minta_mata_kuliah()
    if matkul is None:
        print("Input dibatalkan.")
        return

    rentang = minta_rentang_waktu()
    if rentang is None:
        print("Input dibatalkan.")
        return

    mhs = {
        "nama": nama,
        "nim": nim,
        "matkul": matkul,
        "hari": hari,
        "rentang": rentang
    }

    data.append(mhs)
    print("Data mahasiswa berhasil disimpan.")

# fungsi untuk mencari teman belajar berdasarkan kriteria yang diberikan
def cari_teman(data):
    print("\nCari Teman Belajar")
    print("Ketik 'batal' kapan saja untuk kembali ke menu.")

    nim_cari = minta_teks("NIM kamu: ")
    if nim_cari is None:
        print("Pencarian dibatalkan.")
        return

    hari_cari = minta_teks("Hari yang diinginkan: ")
    if hari_cari is None:
        print("Pencarian dibatalkan.")
        return
    hari_cari = hari_cari.lower()

    matkul_cari = minta_mata_kuliah()
    if matkul_cari is None:
        print("Pencarian dibatalkan.")
        return

    hasil_jam = minta_jam("Jam yang diinginkan (contoh 15:23): ")
    if hasil_jam is None:
        print("Pencarian dibatalkan.")
        return
    jam_cari, jam_teks = hasil_jam

    ada = False

    for mhs in data:
        mulai_teks, selesai_teks = mhs["rentang"].split("-")
        mulai = waktu_ke_menit(mulai_teks)
        selesai = waktu_ke_menit(selesai_teks)

        cocok = (
            mhs["nim"] != nim_cari
            and mhs["hari"] == hari_cari
            and mhs["matkul"] == matkul_cari
            and mulai <= jam_cari < selesai
        )

        if cocok:
            if not ada:
                print("Teman belajar yang cocok pada pukul " + jam_teks + ":")

            print(
                "- " + mhs["nama"]
                + " (NIM " + mhs["nim"] + ")"
                + " | tersedia " + mhs["rentang"]
            )

            ada = True

    if not ada:
        print("Belum ada teman belajar yang cocok pada waktu tersebut.")

# fungsi untuk menampilkan semua data mahasiswa
def tampilkan_mahasiswa(data):
    print("\n--- Data Mahasiswa ---")

    if len(data) == 0:
        print("Belum ada data mahasiswa.")
        return

    for no in range(len(data)):
        mhs = data[no]
        print(
            str(no + 1) + ". " + mhs["nama"]
            + " | NIM: " + mhs["nim"]
            + " | " + mhs["matkul"]
            + " | " + mhs["hari"].title()
            + " | " + mhs["rentang"]
        )

# fungsi utama untuk menjalankan program
def jalankan_program():
    data = []

    while True:
        print("\nSistem Pencarian Kelompok Belajar Mahasiswa")
        print("1. Tambah data mahasiswa")
        print("2. Cari teman belajar")
        print("3. Tampilkan semua data")
        print("4. Keluar")

        pilih = input("Pilih menu (1-4): ").strip()

        if pilih == "1":
            tambah_mahasiswa(data)
        elif pilih == "2":
            cari_teman(data)
        elif pilih == "3":
            tampilkan_mahasiswa(data)
        elif pilih == "4":
            print("Program selesai. Terima kasih.")
            break
        else:
            print("Pilihan tidak valid. Masukkan angka 1 sampai 4.")

jalankan_program()