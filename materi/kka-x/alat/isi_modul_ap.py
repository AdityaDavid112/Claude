"""Isi modul ajar KKA X semester 2 — Elemen Algoritma Pemrograman (TP 10–12)."""

ELEMEN = "Algoritma Pemrograman"
CP = ("Pada akhir fase E, peserta didik mampu membandingkan beberapa algoritma dan menerapkan algoritma "
      "pemrograman untuk menghasilkan aplikasi. (Cocokkan dengan teks resmi Kepka BSKAP No. 046/H/KR/2025.)")
ATP = [
    "TP 10 Variabel, tipe data, operator, program input–proses–output (4 JP)",
    "TP 11 Percabangan dan perulangan (4 JP)",
    "TP 12 Membandingkan algoritma pencarian dan aplikasi mini dengan fungsi (4 JP, sumatif elemen AP)",
]
AWAL_UMUM = ["Salam, doa bersama, presensi, dan cek kesiapan HP (baterai, aplikasi Pydroid 3/editor daring).",
             "Berkesadaran", "—"]
TUTUP_DOA = ["Menyampaikan rencana pertemuan berikutnya dan doa penutup.", "Berkesadaran", "—"]
HP = ("HP Android siswa (1 HP untuk 1–2 siswa) dengan aplikasi Pydroid 3 (gratis, bisa offline) atau editor "
      "Python daring; HP/laptop guru + proyektor bila ada; kartu dan kertas untuk kegiatan unplugged.")
LINGKUNGAN = ("Ruang fisik: ruang kelas (belajar memakai HP, tanpa komputer). Ruang virtual: Google Classroom/"
              "grup kelas untuk berbagi templat kode. Budaya belajar: berani mencoba, salah itu wajar, saling membantu.")
PUSTAKA_AP = [
    "Kemendikdasmen. (2025). Panduan Mata Pelajaran Koding dan Kecerdasan Artifisial (revisi September 2025).",
    "Kepala BSKAP. (2025). Keputusan Kepala BSKAP No. 046/H/KR/2025 tentang Capaian Pembelajaran.",
    "Python Software Foundation. Dokumentasi Python 3 (docs.python.org/id/3/tutorial).",
]

MODUL = [
# =====================================================================
dict(
    no=10, berkas="Variabel_Tipe_Data_Operator", elemen=ELEMEN,
    topik="Variabel, Tipe Data, dan Operator: Program Hitung IMT dan Konversi Dosis",
    alokasi="4 JP (2 pertemuan × 2 JP @45 menit)",
    kesiapan=[
        "Siswa sudah mempelajari Berpikir Komputasional di semester 1 (dekomposisi, pola, abstraksi, algoritma) melalui MPI-KKA.",
        "Sebagian besar siswa belum pernah menulis kode program; perangkat yang tersedia hanya HP Android.",
        "Siswa KEP dan FAR tertarik pada konteks kesehatan: menimbang berat badan, menghitung dosis, membaca label obat.",
    ],
    karakteristik=[
        "Pengetahuan konseptual (variabel, tipe data, operator) dan prosedural (menulis program input–proses–output).",
        "Relevan dengan dunia kerja kesehatan: perhitungan IMT dan konversi satuan dosis dipakai di layanan kesehatan dan apotek.",
        "Tingkat kesulitan sedang; tantangan utama adalah mengetik kode di HP dan memahami pesan galat (error).",
    ],
    profil={"Penalaran Kritis", "Kemandirian", "Kesehatan", "Komunikasi"},
    cp=CP,
    tp="TP 10 Menjelaskan variabel, tipe data, dan operator, lalu menulis program input–proses–output sederhana. [N]",
    indikator=[
        "Menjelaskan pengertian variabel dan memberi nama variabel yang tepat.",
        "Membedakan tipe data int, float, str, dan bool beserta contohnya.",
        "Menggunakan operator aritmetika (+, -, *, /, //, %, **) dengan urutan operasi yang benar.",
        "Menulis program yang menerima input, mengolahnya, dan menampilkan output.",
        "Memperbaiki galat sederhana (salah ketik, lupa mengubah input menjadi angka).",
    ],
    atp=ATP,
    lintas="Matematika (operasi hitung, pembulatan, satuan), IPAS/Biologi (gizi dan IMT), Farmasi/Keperawatan (perhitungan dosis).",
    pedagogis="Model Problem Based Learning; metode unplugged (kotak variabel), demonstrasi kode, praktik berpasangan (pair programming: satu mengetik, satu memeriksa), dan diskusi.",
    kemitraan="Petugas UKS sebagai narasumber singkat tentang pengukuran IMT (bila memungkinkan).",
    lingkungan=LINGKUNGAN,
    digital="Pydroid 3 atau editor Python daring, templat kode di Google Classroom, kuis Quizizz/Wayground, Google Form refleksi.",
    sarana=HP + " Timbangan dan meteran (opsional) untuk data IMT.",
    pemantik=[
        "Kalkulator di HP bisa menghitung, lalu apa bedanya dengan program yang kita buat sendiri?",
        "Bagaimana komputer “mengingat” berat badan yang kita ketik?",
        "Kalau dokter menulis 240 mg, berapa mL sirup yang harus diminum?",
    ],
    bermakna="Siswa memahami bahwa program bekerja dengan menyimpan data dalam variabel lalu mengolahnya, sehingga mampu membuat alat hitung sederhana yang berguna di bidang kesehatan.",
    pertemuan=[
        dict(jp=2, judul="Variabel dan Tipe Data", awal=[
            AWAL_UMUM,
            ["Asesmen diagnostik lisan (5 pertanyaan) dan apersepsi: guru menunjukkan kartu berobat fiktif berisi nama, umur, berat, dan status alergi.", "Bermakna", "Kartu berobat fiktif"],
            ["Menyampaikan tujuan pembelajaran dan alur kegiatan.", "Berkesadaran", "Slide pembuka"],
        ], inti=[
            ["Unplugged “kotak variabel”: beberapa siswa memegang kotak berlabel (nama, umur, berat, alergi); kelas mengisi, membaca, dan mengganti isi kotak.", "Memahami", "Kotak/amplop berlabel"],
            ["Guru menjelaskan variabel, aturan penamaan, dan tipe data int, float, str, bool dengan data kartu berobat.", "Memahami", "Slide interaktif"],
            ["Demonstrasi memasang Pydroid 3 dan menjalankan program pertama print(\"Halo\").", "Memahami", "Pydroid 3"],
            ["Praktik berpasangan: mengetik program data pasien (LKPD bagian A), lalu mengubah isi variabel dan mengamati hasilnya.", "Mengaplikasi", "LKPD bagian A"],
            ["Berburu galat: guru memberi kode yang salah ketik; pasangan mencari dan memperbaikinya.", "Mengaplikasi", "Templat kode"],
        ], penutup=[
            ["Merefleksi: siswa menuliskan satu galat yang ia temui dan cara memperbaikinya.", "Merefleksi", "Google Form refleksi"],
            ["Kuis formatif 5 soal tipe data.", "Menggembirakan", "Quizizz"],
            TUTUP_DOA,
        ]),
        dict(jp=2, judul="Operator dan Program Input–Proses–Output", awal=[
            AWAL_UMUM,
            ["Apersepsi: menebak hasil 7 // 2, 7 % 2, dan 2 ** 3 sebelum dicoba di HP.", "Menggembirakan", "Slide tebak hasil"],
            ["Menyampaikan tujuan pembelajaran dan alur kegiatan.", "Berkesadaran", "Slide pembuka"],
        ], inti=[
            ["Guru menjelaskan operator aritmetika, urutan operasi, input(), float(), dan round().", "Memahami", "Slide interaktif"],
            ["Masalah 1: menyusun algoritma (langkah) menghitung IMT, lalu menulis programnya (LKPD bagian B).", "Mengaplikasi", "LKPD bagian B"],
            ["Masalah 2: program konversi dosis mg ke mL dari label sirup fiktif (LKPD bagian C).", "Mengaplikasi", "LKPD bagian C"],
            ["Uji program dengan 3 data berbeda dan bandingkan dengan hitungan kalkulator.", "Mengaplikasi", "Tabel uji"],
            ["Beberapa pasangan menampilkan program dan menjelaskan alurnya.", "Mengaplikasi", "Proyektor/HP"],
        ], penutup=[
            ["Merefleksi: “Bagian mana dari program yang paling sulit? Apa yang membantu saya?”", "Merefleksi", "Google Form refleksi"],
            ["Asesmen tertulis singkat (6 soal) dan pengumpulan kode program.", "Mengaplikasi", "Google Form"],
            TUTUP_DOA,
        ]),
    ],
    dif_dukung="Diberi templat kode berisi titik-titik (tinggal melengkapi) dan kartu bantuan arti pesan galat; berpasangan dengan teman yang lebih lancar.",
    dif_mahir="Menambah fitur: kategori IMT sederhana (dipelajari lebih lanjut di TP 11) atau konversi berat badan dari pon ke kg.",
    asesmen=[
        ["Asesmen Awal (Diagnostik)", "Pertanyaan lisan 5 soal tentang data dan algoritma", "Soal diagnostik (Lampiran 3a)"],
        ["Asesmen Proses (Formatif)", "Observasi praktik berpasangan, LKPD, kuis Quizizz", "LKPD, lembar observasi"],
        ["Asesmen Akhir (TP)", "Tes tertulis singkat dan produk program IMT/dosis", "Soal (Lampiran 3b), rubrik (Lampiran 3c)"],
    ],
    remedial="Siswa dengan nilai < 61 mengulang dengan templat kode berbantuan (titik-titik) dan pendampingan teman sebaya, lalu memperbaiki programnya dan mengerjakan soal yang setara.",
    pengayaan="Siswa yang tuntas membuat program kalkulator kebutuhan cairan harian sederhana (data fiktif) dan membantu teman sebagai tutor sebaya.",
    mpi=[
        ["Apersepsi / Pemantik", "Tebak hasil operator", "Quizizz/Wayground"],
        ["Materi Inti", "Slide interaktif variabel dan tipe data", "Canva"],
        ["LKPD", "Templat kode program IMT dan dosis", "Google Docs/Classroom"],
        ["Asesmen Formatif", "Kuis tipe data dan operator", "Quizizz/Wayground"],
        ["Refleksi", "Form refleksi", "Google Form"],
    ],
    lkpd=dict(judul="Kalkulator Kesehatan Pertamaku", tujuan="Siswa dapat menulis program input–proses–output untuk menghitung IMT dan konversi dosis.",
        petunjuk=[
            "Kerjakan berpasangan: satu mengetik, satu memeriksa; bergantian setiap bagian.",
            "Gunakan aplikasi Pydroid 3 (atau editor Python daring). Tekan tombol ▶ untuk menjalankan.",
            "Semua data adalah data fiktif untuk latihan. Dosis obat sesungguhnya hanya ditentukan tenaga kesehatan.",
            "Kirim tangkapan layar kode dan hasilnya ke Google Classroom.",
        ],
        isi=[
            ("judul", "Bagian A: Data pasien"),
            ("kode", '''
nama = "Rina"
umur = 16
berat = 52.5
alergi = False
print("Nama  :", nama)
print("Umur  :", umur, "tahun")
print("Berat :", berat, "kg")
print("Alergi:", alergi)
'''),
            ("tabel", ["Variabel", "Isi", "Tipe data (int/float/str/bool)"],
             [["nama", "\"Rina\"", ""], ["umur", "16", ""], ["berat", "52.5", ""], ["alergi", "False", ""]]),
            ("judul", "Bagian B: Program IMT (lengkapi titik-titik)"),
            ("kode", '''
nama = input("Nama: ")
berat = float(input("Berat badan (kg): "))
tinggi = float(input("Tinggi badan (cm): ")) / 100
imt = berat / (tinggi * ......)
print("IMT", nama, "=", round(imt, 1))
'''),
            ("judul", "Bagian C: Konversi dosis mg ke mL"),
            ("teks", "Label sirup fiktif: 120 mg per 5 mL. Lengkapi program agar menghitung berapa mL yang diminum."),
            ("kode", '''
dosis_mg = float(input("Dosis (mg): "))
kekuatan = 120 / 5          # mg setiap 1 mL
volume = dosis_mg / ......
print("Minum", round(volume, 1), "mL")
'''),
            ("tabel", ["Data uji", "Hasil program", "Hasil kalkulator", "Sama?"],
             [["Berat 52,5 kg, tinggi 160 cm", "", "", ""], ["Berat 45 kg, tinggi 155 cm", "", "", ""], ["Dosis 240 mg", "", "", ""], ["Dosis 180 mg", "", "", ""]]),
        ]),
    bacaan=[
        ("judul", "Variabel dan Tipe Data"),
        ("poin", [
            "Variabel adalah tempat menyimpan data yang diberi nama, seperti kotak berlabel. Contoh: berat = 52.5.",
            "Aturan nama variabel: diawali huruf, tanpa spasi (pakai garis bawah, misalnya berat_badan), tidak memakai kata khusus Python seperti if atau print.",
            "Tipe data utama: int (bilangan bulat: 16), float (bilangan desimal: 52.5), str (teks dalam tanda petik: \"Rina\"), bool (True/False).",
            "Fungsi type(x) menampilkan tipe data sebuah variabel.",
        ]),
        ("judul", "Operator Aritmetika"),
        ("tabel", ["Operator", "Arti"], [
            ["+  -  *  /", "tambah, kurang, kali, bagi (hasil desimal)"],
            ["//", "bagi bulat: 7 // 2 = 3"], ["%", "sisa bagi: 7 % 2 = 1"], ["**", "pangkat: 2 ** 3 = 8"]]),
        ("poin", ["Urutan operasi: kurung, pangkat, kali/bagi, tambah/kurang (sama seperti matematika)."]),
        ("judul", "Input–Proses–Output"),
        ("poin", [
            "Input: input() selalu menghasilkan teks (str). Ubah ke angka dengan int() atau float().",
            "Proses: perhitungan dengan operator, misalnya IMT = berat (kg) ÷ (tinggi (m) × tinggi (m)).",
            "Output: print() menampilkan hasil; round(x, 1) membulatkan ke 1 angka di belakang koma.",
            "Galat umum: TypeError (lupa float()), NameError (salah ketik nama variabel), SyntaxError (lupa tanda petik/kurung).",
        ]),
        ("catatan", "Catatan kesehatan: IMT hanya alat skrining awal. Konversi dosis di modul ini latihan hitung; dosis obat ditentukan dokter/apoteker."),
    ],
    diagnostik=[
        "Pernahkah kamu menulis kode program? Dengan aplikasi apa?",
        "Apa yang dimaksud data? Sebutkan tiga data di kartu berobat.",
        "Urutkan langkah membuat teh manis (mengulang algoritma semester 1).",
        "Berapa hasil 10 + 2 × 3?",
        "Bagaimana cara menghitung IMT, kalau kamu tahu?",
    ],
    soal=[
        "Apa yang dimaksud variabel dalam program?",
        "Tentukan tipe data dari: 16, 52.5, \"Paracetamol\", True.",
        "Mengapa input(\"Berat: \") perlu dibungkus float() sebelum dihitung?",
        "Berapa hasil 17 // 5 dan 17 % 5?",
        "Tulis rumus IMT dalam bentuk kode Python bila berat dan tinggi (meter) sudah ada di variabel.",
        "Sirup 125 mg/5 mL. Berapa mL untuk dosis 250 mg? Tunjukkan perhitungannya.",
    ],
    kunci=[
        "Tempat menyimpan data yang diberi nama dan isinya dapat diubah.",
        "int, float, str, bool.",
        "Karena input() menghasilkan teks; teks tidak bisa dihitung secara matematika.",
        "3 dan 2.",
        "imt = berat / (tinggi * tinggi) atau berat / tinggi ** 2.",
        "Kekuatan 125 ÷ 5 = 25 mg/mL; 250 ÷ 25 = 10 mL.",
    ],
    rubrik_judul="Produk Program IMT dan Dosis",
    rubrik=[
        ["Variabel & tipe data", "Nama variabel jelas, semua tipe data tepat", "Sebagian besar tepat", "Beberapa keliru", "Banyak keliru"],
        ["Ketepatan rumus", "Rumus IMT dan dosis benar", "Satu rumus benar", "Rumus ada tetapi keliru", "Tidak ada rumus"],
        ["Program berjalan", "Berjalan tanpa galat untuk semua data uji", "Berjalan dengan sedikit perbaikan", "Berjalan sebagian", "Tidak berjalan"],
        ["Pengujian", "Menguji 4 data dan membandingkan dengan kalkulator", "Menguji 2–3 data", "Menguji 1 data", "Tidak menguji"],
    ],
    glosarium=[
        ["Variabel", "Nama untuk tempat menyimpan data di program."],
        ["Tipe data", "Jenis data: bilangan bulat, desimal, teks, atau benar/salah."],
        ["Operator", "Simbol untuk melakukan operasi, misalnya +, -, *, /."],
        ["Input", "Data yang dimasukkan ke program."],
        ["Output", "Hasil yang ditampilkan program."],
        ["Galat (error)", "Kesalahan yang membuat program tidak berjalan sesuai harapan."],
        ["IMT", "Indeks Massa Tubuh, berat (kg) dibagi kuadrat tinggi (m)."],
    ],
    pustaka=PUSTAKA_AP + ["Kementerian Kesehatan RI. Klasifikasi Indeks Massa Tubuh (P2PTM Kemenkes)."],
),
# =====================================================================
dict(
    no=11, berkas="Percabangan_Perulangan", elemen=ELEMEN,
    topik="Percabangan dan Perulangan: Kategori Tekanan Darah dan Jadwal Minum Obat",
    alokasi="4 JP (2 pertemuan × 2 JP @45 menit)",
    kesiapan=[
        "Siswa sudah menulis program input–proses–output dan memakai variabel serta operator (TP 10).",
        "Siswa sudah mengenal diagram alir (flowchart) dari materi Berpikir Komputasional semester 1.",
        "Siswa KEP sudah mengenal pengukuran tekanan darah; siswa FAR sudah mengenal aturan pakai obat (3 × sehari).",
    ],
    karakteristik=[
        "Pengetahuan konseptual (kondisi, perbandingan, logika) dan prosedural (menulis if–elif–else, for, while).",
        "Relevan: pengambilan keputusan berdasarkan kondisi (kategori hasil ukur) dan kegiatan berulang (jadwal obat) sering terjadi di layanan kesehatan.",
        "Tingkat kesulitan sedang–tinggi; perhatian khusus pada indentasi (spasi di awal baris) saat mengetik di HP.",
    ],
    profil={"Penalaran Kritis", "Kolaborasi", "Kesehatan", "Kemandirian"},
    cp=CP,
    tp="TP 11 Menerapkan percabangan dan perulangan untuk menyelesaikan masalah sehari-hari. [N]",
    indikator=[
        "Menggunakan operator perbandingan (==, !=, <, >, <=, >=) dan logika (and, or, not).",
        "Menyusun diagram alir percabangan lalu menerjemahkannya ke if–elif–else.",
        "Menggunakan perulangan for dengan range() untuk kegiatan yang jumlahnya diketahui.",
        "Menggunakan perulangan while untuk kegiatan yang berhenti karena suatu kondisi.",
        "Menguji program dengan data batas (misalnya tepat 120 atau 140).",
    ],
    atp=ATP,
    lintas="Matematika (pertidaksamaan, bilangan modulo), Keperawatan (tekanan darah), Farmasi (aturan pakai obat).",
    pedagogis="Model Problem Based Learning; metode unplugged (diagram alir dengan kartu dan permainan peran), demonstrasi, pair programming, dan diskusi.",
    kemitraan="Petugas UKS atau guru produktif KEP untuk menjelaskan kategori tekanan darah.",
    lingkungan=LINGKUNGAN,
    digital="Pydroid 3 atau editor Python daring, templat kode, kuis Quizizz/Wayground, Google Form refleksi.",
    sarana=HP + " Kartu diagram alir (bentuk oval, jajar genjang, persegi, belah ketupat).",
    pemantik=[
        "Bagaimana alat tensi digital bisa langsung menulis “Normal” atau “Tinggi”?",
        "Obat diminum 3 × sehari setiap 8 jam. Jika minum pertama jam 06.00, kapan saja jadwalnya?",
        "Apa yang terjadi kalau program mengulang terus tanpa berhenti?",
    ],
    bermakna="Siswa mampu membuat program yang dapat mengambil keputusan dan mengulang pekerjaan secara otomatis, seperti alat ukur kesehatan dan pengingat minum obat.",
    pertemuan=[
        dict(jp=2, judul="Percabangan: Kategori Tekanan Darah", awal=[
            AWAL_UMUM,
            ["Asesmen diagnostik (5 soal) dan apersepsi: guru menunjukkan foto layar alat tensi digital fiktif.", "Bermakna", "Gambar alat tensi"],
            ["Menyampaikan tujuan pembelajaran dan alur kegiatan.", "Berkesadaran", "Slide pembuka"],
        ], inti=[
            ["Unplugged: kelompok menyusun diagram alir kategori tekanan darah sistolik dengan kartu bentuk, lalu “menjalankan” diagram dengan data dari guru.", "Memahami", "Kartu diagram alir"],
            ["Guru menjelaskan operator perbandingan, logika, dan struktur if–elif–else beserta indentasi.", "Memahami", "Slide interaktif"],
            ["Praktik berpasangan: menerjemahkan diagram alir ke program (LKPD bagian A).", "Mengaplikasi", "LKPD bagian A"],
            ["Uji data batas: 119, 120, 139, 140, 160; catat hasil di tabel uji.", "Mengaplikasi", "Tabel uji"],
        ], penutup=[
            ["Merefleksi: “Mengapa urutan kondisi if–elif penting?”", "Merefleksi", "Google Form refleksi"],
            ["Kuis formatif 5 soal percabangan.", "Menggembirakan", "Quizizz"],
            TUTUP_DOA,
        ]),
        dict(jp=2, judul="Perulangan: Jadwal Minum Obat dan Sisa Stok", awal=[
            AWAL_UMUM,
            ["Apersepsi: permainan “ulangi 5 kali” (tepuk tangan) dan “ulangi sampai…” (berhitung sampai guru berkata stop).", "Menggembirakan", "—"],
            ["Menyampaikan tujuan pembelajaran dan alur kegiatan.", "Berkesadaran", "Slide pembuka"],
        ], inti=[
            ["Guru menjelaskan for dengan range() dan while beserta bahaya perulangan tanpa henti.", "Memahami", "Slide interaktif"],
            ["Praktik: program jadwal minum obat setiap 8 jam memakai for (LKPD bagian B).", "Mengaplikasi", "LKPD bagian B"],
            ["Praktik: program sisa stok tablet memakai while sampai stok habis (LKPD bagian C).", "Mengaplikasi", "LKPD bagian C"],
            ["Tantangan kelompok: memilih for atau while untuk 4 kasus dan memberi alasan.", "Mengaplikasi", "Kartu kasus"],
            ["Presentasi singkat hasil dan umpan balik guru.", "Mengaplikasi", "Proyektor/HP"],
        ], penutup=[
            ["Merefleksi: siswa menuliskan perbedaan for dan while dengan bahasanya sendiri.", "Merefleksi", "Google Form refleksi"],
            ["Asesmen tertulis singkat (6 soal) dan pengumpulan kode program.", "Mengaplikasi", "Google Form"],
            TUTUP_DOA,
        ]),
    ],
    dif_dukung="Diberi diagram alir yang sudah jadi dan templat kode dengan indentasi lengkap (tinggal mengisi kondisi); didampingi tutor sebaya.",
    dif_mahir="Menambah kategori dengan tekanan diastolik (memakai and/or) atau membuat pengingat jadwal untuk 3 hari.",
    asesmen=[
        ["Asesmen Awal (Diagnostik)", "Kuis 5 soal tentang kondisi dan diagram alir", "Soal diagnostik (Lampiran 3a)"],
        ["Asesmen Proses (Formatif)", "Observasi kegiatan unplugged, LKPD, tabel uji, kuis", "LKPD, lembar observasi"],
        ["Asesmen Akhir (TP)", "Tes tertulis singkat dan produk program percabangan/perulangan", "Soal (Lampiran 3b), rubrik (Lampiran 3c)"],
    ],
    remedial="Siswa dengan nilai < 61 berlatih ulang dengan diagram alir dan templat kode, lalu memperbaiki program dan mengerjakan soal setara.",
    pengayaan="Siswa yang tuntas membuat program kategori IMT (kurus–normal–gemuk–obesitas) yang dapat dipakai berulang sampai pengguna mengetik “selesai”.",
    mpi=[
        ["Apersepsi / Pemantik", "Gambar alat tensi dan polling", "Wayground/Mentimeter"],
        ["Materi Inti", "Slide interaktif if dan perulangan", "Canva"],
        ["LKPD", "Templat kode tekanan darah dan jadwal obat", "Google Docs/Classroom"],
        ["Asesmen Formatif", "Kuis percabangan dan perulangan", "Quizizz/Wayground"],
        ["Refleksi", "Form refleksi", "Google Form"],
    ],
    lkpd=dict(judul="Program Pintar yang Bisa Memutuskan dan Mengulang", tujuan="Siswa dapat menerapkan percabangan dan perulangan pada masalah kesehatan sehari-hari.",
        petunjuk=[
            "Kerjakan berpasangan dan bergantian mengetik.",
            "Perhatikan indentasi: baris di dalam if/for/while diawali 4 spasi.",
            "Data tekanan darah dan obat adalah data fiktif untuk latihan.",
            "Kirim tangkapan layar kode dan hasilnya ke Google Classroom.",
        ],
        isi=[
            ("judul", "Bagian A: Kategori tekanan darah (sistolik saja, disederhanakan)"),
            ("kode", '''
sistolik = int(input("Tekanan sistolik (mmHg): "))
if sistolik < 120:
    print("Normal")
elif sistolik < 140:
    print("Prahipertensi")
else:
    print("Hipertensi, sarankan periksa ke tenaga kesehatan")
'''),
            ("tabel", ["Data uji (mmHg)", "Hasil yang diharapkan", "Hasil program", "Sesuai?"],
             [["119", "Normal", "", ""], ["120", "Prahipertensi", "", ""], ["139", "Prahipertensi", "", ""], ["140", "Hipertensi", "", ""]]),
            ("judul", "Bagian B: Jadwal minum obat setiap 8 jam (for)"),
            ("kode", '''
jam = int(input("Jam minum pertama (0-23): "))
for ke in range(1, 4):
    print("Minum ke-" + str(ke), "pukul", str(jam) + ".00")
    jam = (jam + 8) % 24
'''),
            ("judul", "Bagian C: Sisa stok tablet (while)"),
            ("kode", '''
stok = int(input("Jumlah tablet: "))
hari = 0
while stok >= 3:
    stok = stok - 3
    hari = hari + 1
print("Cukup untuk", hari, "hari, sisa", stok, "tablet")
'''),
            ("tabel", ["Kasus", "for atau while?", "Alasan"],
             [["Mencetak nomor antrean 1 sampai 20", "", ""], ["Meminta sandi sampai benar", "", ""], ["Menghitung rata-rata 5 nilai", "", ""], ["Mengurangi stok obat sampai habis", "", ""]]),
        ]),
    bacaan=[
        ("judul", "Percabangan"),
        ("poin", [
            "Percabangan membuat program memilih tindakan berdasarkan kondisi benar (True) atau salah (False).",
            "Operator perbandingan: == sama dengan, != tidak sama, <, >, <=, >=. Operator logika: and (keduanya benar), or (salah satu benar), not (kebalikan).",
            "Struktur: if kondisi: … elif kondisi lain: … else: … Kondisi diperiksa dari atas; yang pertama benar dijalankan.",
            "Indentasi (4 spasi) menandai baris yang termasuk di dalam if. Salah indentasi menimbulkan IndentationError.",
        ]),
        ("judul", "Perulangan"),
        ("poin", [
            "for dipakai jika jumlah pengulangan diketahui: for i in range(1, 4) menghasilkan 1, 2, 3.",
            "while dipakai jika pengulangan berhenti karena kondisi: while stok >= 3.",
            "Perulangan tanpa henti (infinite loop) terjadi jika kondisi while tidak pernah salah. Hentikan program dengan tombol stop.",
            "Operator % membantu menghitung jam: (22 + 8) % 24 = 6, artinya jam 06.00 keesokan harinya.",
        ]),
        ("judul", "Kategori Tekanan Darah (dewasa)"),
        ("tabel", ["Kategori", "Sistolik / Diastolik (mmHg)"], [
            ["Normal", "< 120 dan < 80"], ["Prahipertensi", "120–139 atau 80–89"],
            ["Hipertensi derajat 1", "140–159 atau 90–99"], ["Hipertensi derajat 2", "≥ 160 atau ≥ 100"]]),
        ("catatan", "Sumber: klasifikasi JNC 7 yang dipakai Kemenkes RI. Program di LKPD hanya memakai sistolik untuk latihan; diagnosis tetap oleh tenaga kesehatan."),
    ],
    diagnostik=[
        "Apa arti simbol belah ketupat pada diagram alir?",
        "Benar atau salah: 120 < 120.",
        "Sebutkan satu kegiatan sehari-hari yang memakai “jika … maka …”.",
        "Sebutkan satu kegiatan yang diulang-ulang dalam pekerjaan perawat atau apoteker.",
        "Apa hasil 10 % 3?",
    ],
    soal=[
        "Apa fungsi percabangan dalam program?",
        "Tentukan hasil (True/False): 140 >= 140; 90 < 80 or 150 > 140.",
        "Pada program Bagian A, apa output untuk sistolik 135? Jelaskan alurnya.",
        "Apa perbedaan for dan while? Beri satu contoh masing-masing.",
        "Berapa kali perintah print dijalankan pada for i in range(2, 7)?",
        "Obat diminum setiap 6 jam mulai jam 20.00. Tulis keempat jam minumnya dan jelaskan peran operator %.",
    ],
    kunci=[
        "Memilih tindakan berdasarkan kondisi benar atau salah.",
        "True; True (karena 150 > 140).",
        "Prahipertensi; 135 < 120 salah, lalu 135 < 140 benar.",
        "for untuk jumlah pengulangan yang diketahui (cetak nomor 1–10); while sampai kondisi tidak terpenuhi (minta sandi sampai benar).",
        "5 kali (2, 3, 4, 5, 6).",
        "20.00, 02.00, 08.00, 14.00; % 24 mengembalikan jam ke 0–23 setelah lewat tengah malam.",
    ],
    rubrik_judul="Produk Program Percabangan dan Perulangan",
    rubrik=[
        ["Diagram alir", "Lengkap, simbol tepat, alur benar", "Alur benar, simbol kurang tepat", "Alur sebagian benar", "Tidak membuat"],
        ["Percabangan", "Semua kondisi dan urutan benar, data batas tepat", "Sebagian besar benar", "Ada kondisi keliru", "Tidak berjalan"],
        ["Perulangan", "for dan while tepat dan berhenti dengan benar", "Salah satu tepat", "Berjalan tetapi hasil keliru", "Tidak berjalan"],
        ["Pengujian & alasan", "Tabel uji lengkap dan alasan pilihan tepat", "Sebagian besar lengkap", "Sedikit diisi", "Tidak diisi"],
    ],
    glosarium=[
        ["Percabangan", "Struktur program untuk memilih tindakan berdasarkan kondisi."],
        ["Kondisi", "Pernyataan yang bernilai benar (True) atau salah (False)."],
        ["Indentasi", "Spasi di awal baris yang menandai kelompok perintah."],
        ["Perulangan (loop)", "Struktur untuk menjalankan perintah berulang kali."],
        ["Infinite loop", "Perulangan yang tidak pernah berhenti."],
        ["Data batas", "Data uji tepat di perbatasan kondisi, misalnya 120."],
        ["Sistolik", "Angka atas tekanan darah saat jantung memompa."],
    ],
    pustaka=PUSTAKA_AP + ["Kementerian Kesehatan RI. Klasifikasi Tekanan Darah (P2PTM Kemenkes, mengacu JNC 7)."],
),
# =====================================================================
dict(
    no=12, berkas="Membandingkan_Algoritma_Fungsi", elemen=ELEMEN,
    topik="Membandingkan Algoritma Pencarian dan Membuat Aplikasi Mini “Cari Obat” dengan Fungsi",
    alokasi="4 JP (2 pertemuan × 2 JP @45 menit), termasuk sumatif elemen Algoritma Pemrograman",
    kesiapan=[
        "Siswa sudah menguasai variabel, operator, percabangan, dan perulangan (TP 10–11).",
        "Siswa belum mengenal list (daftar) dan fungsi buatan sendiri.",
        "Siswa FAR terbiasa mencari obat di rak yang diurutkan abjad; siswa KEP terbiasa mencari data pasien di buku register.",
    ],
    karakteristik=[
        "Pengetahuan konseptual (efisiensi algoritma, list, fungsi) dan prosedural (membuat aplikasi mini).",
        "Relevan: pencarian data obat dan pasien dengan cepat penting di apotek dan rumah sakit.",
        "Tingkat kesulitan tinggi; dibantu permainan unplugged sebelum menulis kode.",
    ],
    profil={"Penalaran Kritis", "Kreativitas", "Kolaborasi", "Komunikasi"},
    cp=CP,
    tp="TP 12 Membandingkan dua algoritma (jumlah langkah/efisiensi) dan membuat aplikasi mini dengan fungsi. [N][L]",
    indikator=[
        "Menjalankan algoritma pencarian linear dan pencarian biner pada kartu obat.",
        "Membandingkan jumlah langkah kedua algoritma dan menyimpulkan kapan masing-masing cocok.",
        "Menyimpan banyak data dalam list dan mengaksesnya dengan perulangan.",
        "Membuat dan memanggil fungsi (def) dengan parameter dan nilai kembali (return).",
        "Membuat aplikasi mini “Cari Obat” dengan menu, perulangan, dan fungsi.",
    ],
    atp=ATP,
    lintas="Matematika (logaritma secara intuitif: membagi dua berulang), Farmasi (penataan obat abjad), Bahasa Indonesia (menulis petunjuk penggunaan aplikasi).",
    pedagogis="Model Project Based Learning mini; metode permainan unplugged, demonstrasi, pair programming, presentasi produk.",
    kemitraan="Apotek/instalasi farmasi sekitar sekolah sebagai contoh penataan obat (melalui foto atau cerita guru produktif FAR).",
    lingkungan=LINGKUNGAN,
    digital="Pydroid 3 atau editor Python daring, templat aplikasi mini, Google Form untuk tes, Google Classroom untuk pengumpulan produk.",
    sarana=HP + " 16 kartu nama obat fiktif per kelompok (diurutkan abjad dan diacak).",
    pemantik=[
        "Di apotek ada 500 jenis obat. Bagaimana petugas menemukan satu obat dengan cepat?",
        "Mencari kata di kamus: dari halaman pertama, atau langsung membuka bagian tengah?",
        "Kalau satu perhitungan dipakai berkali-kali, apakah kodenya harus ditulis berulang-ulang?",
    ],
    bermakna="Siswa memahami bahwa satu masalah bisa diselesaikan dengan beberapa algoritma yang efisiensinya berbeda, dan mampu membuat aplikasi kecil yang rapi dengan fungsi.",
    pertemuan=[
        dict(jp=2, judul="Pencarian Linear vs Biner", awal=[
            AWAL_UMUM,
            ["Asesmen diagnostik (5 soal) dan apersepsi: tebak angka 1–100 dengan petunjuk “lebih besar/lebih kecil”.", "Menggembirakan", "—"],
            ["Menyampaikan tujuan pembelajaran dan alur kegiatan.", "Berkesadaran", "Slide pembuka"],
        ], inti=[
            ["Permainan kartu obat: kelompok mencari satu obat pada kartu acak (linear) dan kartu urut abjad (biner), mencatat jumlah langkah di tabel.", "Memahami", "Kartu obat, LKPD bagian A"],
            ["Diskusi kelas: membandingkan jumlah langkah; kapan pencarian biner bisa dipakai (data harus urut).", "Memahami", "Tabel kelas"],
            ["Guru menjelaskan list dan menunjukkan program pencarian linear yang menghitung langkah.", "Memahami", "Slide, Pydroid 3"],
            ["Praktik berpasangan: menjalankan program linear dan biner dari templat, lalu membandingkan langkah untuk beberapa obat.", "Mengaplikasi", "Templat kode"],
        ], penutup=[
            ["Merefleksi: siswa menuliskan algoritma yang ia pilih untuk 1.000 data urut dan alasannya.", "Merefleksi", "Google Form refleksi"],
            ["Kuis formatif 5 soal.", "Menggembirakan", "Quizizz"],
            TUTUP_DOA,
        ]),
        dict(jp=2, judul="Fungsi dan Aplikasi Mini “Cari Obat” (Sumatif Elemen AP)", awal=[
            AWAL_UMUM,
            ["Apersepsi: menunjukkan kode yang berulang dan bertanya bagaimana membuatnya lebih ringkas.", "Bermakna", "Slide"],
            ["Menyampaikan tujuan, kriteria produk (rubrik), dan alur sumatif.", "Berkesadaran", "Rubrik"],
        ], inti=[
            ["Guru menjelaskan fungsi: def, parameter, return, dan memanggil fungsi.", "Memahami", "Slide interaktif"],
            ["Praktik berpasangan: melengkapi aplikasi mini “Cari Obat” (menu, fungsi cari, perulangan) dan menambah 5 obat fiktif sendiri (LKPD bagian B).", "Mengaplikasi", "LKPD bagian B"],
            ["Uji coba silang: pasangan lain mencoba aplikasi dan memberi umpan balik.", "Mengaplikasi", "Lembar umpan balik"],
            ["Tes tertulis individu (8 soal) untuk elemen Algoritma Pemrograman.", "Mengaplikasi", "Google Form"],
        ], penutup=[
            ["Merefleksi: “Apa yang paling saya banggakan dari aplikasi saya? Apa yang masih ingin saya perbaiki?”", "Merefleksi", "Google Form refleksi"],
            ["Pengumpulan kode dan tangkapan layar aplikasi.", "Berkesadaran", "Google Classroom"],
            TUTUP_DOA,
        ]),
    ],
    dif_dukung="Diberi templat aplikasi yang hampir lengkap (tinggal mengisi daftar obat dan memanggil fungsi) serta kartu langkah pencarian biner bergambar.",
    dif_mahir="Menambah menu “tambah obat” (append lalu sort) atau fungsi pencarian biner pada aplikasinya sendiri.",
    asesmen=[
        ["Asesmen Awal (Diagnostik)", "Kuis 5 soal tentang perulangan dan pencarian", "Soal diagnostik (Lampiran 3a)"],
        ["Asesmen Proses (Formatif)", "Tabel langkah permainan kartu, observasi pair programming, kuis", "LKPD bagian A, lembar observasi"],
        ["Asesmen Akhir (Sumatif elemen AP)", "Produk aplikasi mini (60%) dan tes tertulis (40%)", "Rubrik (Lampiran 3c) dan soal (Lampiran 3b)"],
    ],
    remedial="Siswa dengan nilai < 61 memperbaiki aplikasinya dengan templat terbimbing dan mengikuti tes ulang setara untuk bagian yang belum tuntas. Nilai asli tetap dicatat.",
    pengayaan="Siswa yang tuntas membuat aplikasi “Cek Stok Obat” yang memberi peringatan bila stok di bawah batas minimum.",
    mpi=[
        ["Apersepsi / Pemantik", "Permainan tebak angka", "Wayground"],
        ["Materi Inti", "Animasi pencarian linear vs biner", "Canva/Video YouTube"],
        ["LKPD", "Templat aplikasi “Cari Obat”", "Google Docs/Classroom"],
        ["Asesmen Formatif", "Kuis efisiensi algoritma", "Quizizz/Wayground"],
        ["Refleksi", "Form refleksi", "Google Form"],
    ],
    lkpd=dict(judul="Detektif Obat: Siapa Lebih Cepat?", tujuan="Siswa dapat membandingkan algoritma pencarian dan membuat aplikasi mini dengan fungsi.",
        petunjuk=[
            "Bagian A dikerjakan berkelompok (4 orang) dengan kartu obat; Bagian B berpasangan di HP.",
            "Satu langkah = membuka/membandingkan satu kartu.",
            "Nama obat fiktif/umum untuk latihan, bukan anjuran pengobatan.",
            "Kumpulkan kode dan tangkapan layar ke Google Classroom.",
        ],
        isi=[
            ("judul", "Bagian A: Permainan kartu (catat jumlah langkah)"),
            ("tabel", ["Obat yang dicari", "Linear (kartu acak)", "Biner (kartu urut)", "Mana lebih cepat?"],
             [["Amoksisilin", "", "", ""], ["Ibuprofen", "", "", ""], ["Vitamin C", "", "", ""], ["(obat yang tidak ada)", "", "", ""]]),
            ("judul", "Program pembanding langkah"),
            ("kode", '''
obat = ["Amoksisilin", "Antasida", "Asam Mefenamat", "Cetirizin",
        "Deksametason", "Domperidon", "Ibuprofen", "Loperamid",
        "Metformin", "Omeprazol", "Oralit", "Parasetamol",
        "Ranitidin", "Salbutamol", "Simvastatin", "Vitamin C"]

def cari_linear(daftar, dicari):
    langkah = 0
    for nama in daftar:
        langkah = langkah + 1
        if nama == dicari:
            return langkah
    return langkah

def cari_biner(daftar, dicari):
    kiri, kanan, langkah = 0, len(daftar) - 1, 0
    while kiri <= kanan:
        langkah = langkah + 1
        tengah = (kiri + kanan) // 2
        if daftar[tengah] == dicari:
            return langkah
        elif daftar[tengah] < dicari:
            kiri = tengah + 1
        else:
            kanan = tengah - 1
    return langkah

x = input("Nama obat: ")
print("Linear:", cari_linear(obat, x), "langkah")
print("Biner :", cari_biner(obat, x), "langkah")
'''),
            ("judul", "Bagian B: Aplikasi mini “Cari Obat” (lengkapi dan tambah 5 obat)"),
            ("kode", '''
stok = {"Parasetamol": 40, "Oralit": 25, "Antasida": 12, "Vitamin C": 60}

def cari(nama):
    if nama in stok:
        return "Stok " + nama + ": " + str(stok[nama])
    return nama + " tidak ditemukan"

while True:
    print("1. Cari obat   2. Lihat semua   3. Keluar")
    pilih = input("Pilih: ")
    if pilih == "1":
        print(cari(input("Nama obat: ")))
    elif pilih == "2":
        for nama in stok:
            print("-", nama, stok[nama])
    elif pilih == "3":
        break
'''),
            ("tabel", ["Pertanyaan", "Jawaban"],
             [["Untuk 16 obat urut, berapa langkah terbanyak pencarian biner?", ""], ["Mengapa pencarian biner tidak bisa dipakai pada kartu acak?", ""], ["Apa kegunaan fungsi cari() pada aplikasi?", ""]]),
        ]),
    bacaan=[
        ("judul", "Algoritma Pencarian"),
        ("poin", [
            "Pencarian linear: memeriksa data satu per satu dari awal. Bisa untuk data acak; langkah terbanyak = banyak data (16 data → 16 langkah).",
            "Pencarian biner: data harus urut; periksa bagian tengah, lalu buang separuh yang tidak mungkin. Langkah terbanyak sangat sedikit (16 data → 5 langkah; 1.000 data → 10 langkah).",
            "Membandingkan algoritma berarti membandingkan jumlah langkah (efisiensi) untuk masalah yang sama.",
        ]),
        ("judul", "List, Dictionary, dan Fungsi"),
        ("poin", [
            "List menyimpan banyak data berurutan: obat = [\"Oralit\", \"Parasetamol\"]; obat[0] adalah data pertama; len(obat) jumlah data.",
            "Dictionary menyimpan pasangan kunci–nilai: stok = {\"Oralit\": 25}; stok[\"Oralit\"] menghasilkan 25.",
            "Fungsi adalah kumpulan perintah yang diberi nama: def cari(nama): … return hasil. Fungsi membuat kode tidak berulang dan lebih mudah diperbaiki.",
            "break menghentikan perulangan while True (misalnya saat memilih menu Keluar).",
        ]),
    ],
    diagnostik=[
        "Apa perbedaan for dan while?",
        "Bagaimana cara kamu mencari nama teman di daftar hadir?",
        "Mengapa obat di apotek disusun menurut abjad atau golongan?",
        "Berapa kali 16 dapat dibagi 2 sampai menjadi 1?",
        "Tuliskan satu perintah Python yang sering kamu ulang di program.",
    ],
    soal=[
        "Jelaskan cara kerja pencarian linear.",
        "Jelaskan cara kerja pencarian biner dan syarat datanya.",
        "Data 32 obat urut abjad. Berapa langkah terbanyak pencarian linear dan biner?",
        "Kapan pencarian linear lebih tepat dipakai daripada biner?",
        "Apa hasil dari obat[1] jika obat = [\"Oralit\", \"Antasida\", \"Ibuprofen\"]?",
        "Apa kegunaan fungsi dalam program? Sebutkan dua manfaat.",
        "Perhatikan fungsi cari() di LKPD. Apa outputnya jika dipanggil cari(\"Insulin\")?",
        "Bacalah teks: “Petugas apotek mencari obat di rak yang tidak disusun urut.” Algoritma mana yang ia gunakan? Jelaskan.",
    ],
    kunci=[
        "Memeriksa data satu per satu dari awal sampai ketemu atau habis.",
        "Memeriksa tengah lalu membuang separuh data berulang-ulang; data harus urut.",
        "Linear 32 langkah; biner 6 langkah.",
        "Saat data tidak urut atau datanya sangat sedikit.",
        "\"Antasida\".",
        "Kode tidak ditulis berulang, lebih rapi, dan mudah diperbaiki.",
        "Insulin tidak ditemukan.",
        "Linear, karena data tidak urut sehingga biner tidak dapat dipakai.",
    ],
    rubrik_judul="Produk Aplikasi Mini “Cari Obat”",
    rubrik=[
        ["Fungsi", "Fungsi dengan parameter dan return berjalan benar", "Fungsi berjalan dengan sedikit kekurangan", "Fungsi ada tetapi keliru", "Tidak ada fungsi"],
        ["Menu & perulangan", "Semua menu berjalan dan bisa keluar dengan benar", "Sebagian besar menu berjalan", "Satu menu berjalan", "Tidak berjalan"],
        ["Data", "Menambah ≥ 5 obat dengan format benar", "3–4 obat", "1–2 obat", "Tidak menambah"],
        ["Perbandingan algoritma", "Tabel langkah lengkap dan kesimpulan tepat", "Tabel lengkap, kesimpulan kurang tepat", "Tabel sebagian", "Tidak diisi"],
        ["Presentasi & umpan balik", "Menjelaskan aplikasi dengan jelas dan memakai umpan balik", "Cukup jelas", "Kurang jelas", "Tidak presentasi"],
    ],
    glosarium=[
        ["Algoritma", "Langkah-langkah runtut untuk menyelesaikan masalah."],
        ["Efisiensi", "Seberapa sedikit langkah/waktu yang dibutuhkan algoritma."],
        ["Pencarian linear", "Mencari dengan memeriksa data satu per satu."],
        ["Pencarian biner", "Mencari pada data urut dengan membagi dua berulang."],
        ["List", "Kumpulan data berurutan dalam satu variabel."],
        ["Dictionary", "Kumpulan pasangan kunci dan nilai."],
        ["Fungsi", "Kumpulan perintah bernama yang dapat dipanggil berulang."],
        ["Parameter", "Data yang dikirim ke fungsi saat dipanggil."],
    ],
    pustaka=PUSTAKA_AP + ["Bell, T., Witten, I. H., & Fellows, M. (2015). CS Unplugged (csunplugged.org), aktivitas Searching Algorithms."],
),
]
