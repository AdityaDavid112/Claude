"""Isi modul ajar KKA X semester 2 — Elemen Pemanfaatan & Pengembangan KA (TP 16–18)."""

ELEMEN = "Pemanfaatan dan Pengembangan Kecerdasan Artifisial"
CP = ("Pada akhir fase E, peserta didik mampu menerapkan prompt engineering pada KA generatif, mengevaluasi konten "
      "berbasis KA, dan memahami AI system design melalui proses design thinking. (Cocokkan dengan teks resmi Kepka "
      "BSKAP No. 046/H/KR/2025.)")
ATP = [
    "TP 16 Prompt engineering pada KA generatif (3 JP)",
    "TP 17 Mengevaluasi konten hasil KA dengan cek fakta (3 JP)",
    "TP 18 Merancang solusi KA sederhana melalui design thinking (5 JP, sumatif elemen PPKA)",
]
AWAL = ["Salam, doa bersama, presensi, dan cek kesiapan HP (baterai, kuota/Wi-Fi sekolah).", "Berkesadaran", "—"]
AWAL_1JP = ["Salam singkat, presensi, dan cek kesiapan HP.", "Berkesadaran", "—"]
DOA = ["Menyampaikan rencana pertemuan berikutnya dan doa penutup.", "Berkesadaran", "—"]
LINGK = ("Ruang fisik: ruang kelas (belajar memakai HP, berkelompok). Ruang virtual: Google Classroom. Budaya belajar: "
         "kritis terhadap jawaban KA, jujur menyebut bantuan KA, menjaga data pribadi.")
SARANA = ("HP Android (1 HP per kelompok kecil bila kuota terbatas); HP/laptop guru + proyektor bila ada; Wi-Fi sekolah; "
          "kertas plano, spidol, dan catatan tempel untuk kegiatan unplugged.")
ATURAN_KA = ("Siswa memakai layanan KA generatif sesuai batas usia layanan dan izin orang tua/sekolah; bila belum memungkinkan, "
             "guru mendemonstrasikan dari akunnya dan siswa menyusun prompt di kertas/HP. Jangan memasukkan data pribadi "
             "(nama lengkap, NIS, data pasien) ke layanan KA.")
PUSTAKA = [
    "Kemendikdasmen. (2025). Panduan Mata Pelajaran Koding dan Kecerdasan Artifisial (revisi September 2025).",
    "Kepala BSKAP. (2025). Keputusan Kepala BSKAP No. 046/H/KR/2025 tentang Capaian Pembelajaran.",
    "UNESCO. (2024). AI Competency Framework for Students. Paris: UNESCO.",
]

MODUL = [
# =====================================================================
dict(
    no=16, berkas="Prompt_Engineering", elemen=ELEMEN,
    topik="Prompt Engineering: Menyusun Prompt Terstruktur untuk Materi Edukasi Kesehatan",
    alokasi="3 JP (pertemuan 1: 1 JP setelah TP 15 selesai; pertemuan 2: 2 JP)",
    kesiapan=[
        "Siswa sudah mempelajari literasi dan etika KA di semester 1 (cara kerja KA, bias, etika).",
        "Sebagian siswa sudah memakai chatbot KA untuk tugas sekolah, umumnya dengan prompt singkat dan menyalin jawaban apa adanya.",
        "Siswa KEP/FAR sering membutuhkan materi edukasi kesehatan (leaflet, poster, naskah penyuluhan).",
    ],
    karakteristik=[
        "Pengetahuan konseptual (cara kerja KA generatif, unsur prompt) dan prosedural (menyusun dan memperbaiki prompt secara iteratif).",
        "Relevan: tenaga kesehatan memakai KA untuk menyusun draf materi edukasi yang tetap harus diperiksa kebenarannya.",
        "Tingkat kesulitan sedang; tantangan utama adalah menulis prompt yang spesifik dan menilai hasilnya secara kritis.",
    ],
    profil={"Penalaran Kritis", "Kreativitas", "Komunikasi", "Kewargaan"},
    cp=CP,
    tp="TP 16 Menerapkan teknik prompt engineering pada KA generatif. [L]",
    indikator=[
        "Menjelaskan secara sederhana cara kerja KA generatif (memprediksi kata berikutnya dari pola data).",
        "Menyebutkan unsur prompt terstruktur: peran, konteks, tugas, format, dan batasan.",
        "Membandingkan hasil prompt asal dan prompt terstruktur dengan kriteria yang jelas.",
        "Memperbaiki prompt secara bertahap (iterasi) sampai hasil sesuai kebutuhan.",
        "Mencatat penggunaan KA secara jujur dalam jurnal prompt.",
    ],
    atp=ATP,
    lintas="Bahasa Indonesia (teks prosedur dan eksposisi, kalimat efektif), Keperawatan/Farmasi (materi edukasi pasien), PPKn (etika dan kejujuran akademik).",
    pedagogis="Model Problem Based Learning; metode unplugged “robot penurut”, demonstrasi, eksperimen prompt berkelompok, diskusi.",
    kemitraan="Guru Bahasa Indonesia untuk umpan balik kualitas teks edukasi (opsional).",
    lingkungan=LINGK,
    digital="Chatbot KA generatif (misalnya Gemini/ChatGPT/Meta AI) sesuai kebijakan sekolah, Google Docs untuk jurnal prompt, Quizizz/Wayground, Google Form refleksi.",
    sarana=SARANA,
    pemantik=[
        "Mengapa jawaban KA kadang terlalu umum atau tidak sesuai keinginan kita?",
        "Kalau kamu menyuruh teman membuat poster tanpa penjelasan, apakah hasilnya pasti sesuai?",
        "Siapa yang bertanggung jawab jika materi buatan KA ternyata salah?",
    ],
    bermakna="Siswa mampu memanfaatkan KA generatif secara efektif dan bertanggung jawab dengan menulis prompt yang jelas, lalu tetap memeriksa dan menyunting hasilnya.",
    pertemuan=[
        dict(jp=1, judul="Bagaimana KA Generatif Bekerja?", awal=[
            AWAL_1JP,
            ["Asesmen diagnostik lisan (5 soal) dan pemantik.", "Bermakna", "Slide"],
        ], inti=[
            ["Unplugged “tebak kata berikutnya”: guru membaca kalimat terpotong, kelas menebak kata berikutnya; dikaitkan dengan cara KA generatif bekerja.", "Memahami", "Slide kalimat"],
            ["Unplugged “robot penurut”: satu siswa menjadi robot yang hanya mengikuti perintah persis; kelas melihat akibat perintah yang kurang jelas.", "Memahami", "—"],
            ["Guru memperkenalkan unsur prompt terstruktur (peran, konteks, tugas, format, batasan) dan aturan aman memakai KA.", "Memahami", "Slide interaktif"],
        ], penutup=[
            ["Merefleksi: “Apa persamaan robot penurut dengan KA?”", "Merefleksi", "Lisan"],
            DOA,
        ]),
        dict(jp=2, judul="Eksperimen Prompt dan Iterasi", awal=[
            AWAL,
            ["Apersepsi: membandingkan dua jawaban KA (dari prompt asal dan prompt terstruktur) yang ditampilkan guru.", "Bermakna", "Slide"],
            ["Menyampaikan tujuan pembelajaran dan alur kegiatan.", "Berkesadaran", "Slide pembuka"],
        ], inti=[
            ["Kelompok memilih topik edukasi (cuci tangan, minum obat sesuai aturan, gizi seimbang, anemia remaja, tekanan darah).", "Mengaplikasi", "Kartu topik"],
            ["Eksperimen: menulis prompt asal lalu prompt terstruktur, menjalankan keduanya, dan menilai hasil dengan ceklis (LKPD bagian A–B).", "Mengaplikasi", "Chatbot KA, LKPD"],
            ["Iterasi: memperbaiki prompt minimal 2 kali (misalnya menambah sasaran pembaca, panjang, bahasa sederhana) dan mencatatnya di jurnal prompt.", "Mengaplikasi", "Jurnal prompt (LKPD bagian C)"],
            ["Berbagi: kelompok menampilkan prompt terbaik dan menjelaskan perubahan yang paling berpengaruh.", "Mengaplikasi", "Proyektor/HP"],
        ], penutup=[
            ["Merefleksi: “Bagian hasil KA mana yang masih perlu saya periksa atau sunting?”", "Merefleksi", "Google Form refleksi"],
            ["Asesmen tertulis singkat (6 soal) dan pengumpulan jurnal prompt.", "Mengaplikasi", "Google Form, Classroom"],
            DOA,
        ]),
    ],
    dif_dukung="Diberi templat prompt rumpang (“Kamu adalah … Buatkan … untuk … dalam bentuk … maksimal … kata”).",
    dif_mahir="Mencoba teknik lanjutan: memberi contoh (few-shot), meminta KA bertanya balik sebelum menjawab, atau meminta format tabel.",
    asesmen=[
        ["Asesmen Awal (Diagnostik)", "Pertanyaan lisan 5 soal tentang pengalaman memakai KA", "Soal diagnostik (Lampiran 3a)"],
        ["Asesmen Proses (Formatif)", "Observasi eksperimen, ceklis perbandingan, kuis", "LKPD, lembar observasi"],
        ["Asesmen Akhir (TP)", "Tes tertulis singkat dan jurnal prompt", "Soal (Lampiran 3b), rubrik (Lampiran 3c)"],
    ],
    remedial="Siswa dengan nilai < 61 berlatih menyusun prompt dengan templat rumpang dan bimbingan guru, lalu memperbaiki jurnal prompt dan mengerjakan soal setara.",
    pengayaan="Siswa yang tuntas menyusun “Kumpulan Prompt Edukasi Kesehatan” (5 prompt teruji) untuk dipakai kelas.",
    mpi=[
        ["Apersepsi / Pemantik", "Permainan tebak kata berikutnya", "Slide/Wayground"],
        ["Materi Inti", "Slide unsur prompt dan contoh", "Canva"],
        ["LKPD", "Lembar eksperimen dan jurnal prompt", "Google Docs/Classroom"],
        ["Asesmen Formatif", "Kuis prompt engineering", "Quizizz/Wayground"],
        ["Refleksi", "Form refleksi", "Google Form"],
    ],
    lkpd=dict(judul="Jurnal Prompt: Dari Asal Menjadi Tepat", tujuan="Siswa dapat menyusun dan memperbaiki prompt terstruktur untuk materi edukasi kesehatan.",
        petunjuk=[
            "Kerjakan berkelompok (3–4 orang) dengan satu HP.",
            ATURAN_KA,
            "Semua isi kesehatan dari KA wajib dicek ulang (dipelajari lebih dalam di TP 17).",
        ],
        isi=[
            ("judul", "Bagian A: Prompt asal vs prompt terstruktur"),
            ("tabel", ["Unsur", "Contoh", "Prompt kelompok kami"],
             [["Peran", "Kamu adalah perawat puskesmas yang ramah.", ""],
              ["Konteks", "Sasaran: siswa SMP, banyak yang jarang sarapan.", ""],
              ["Tugas", "Buatkan naskah penyuluhan tentang pentingnya sarapan.", ""],
              ["Format", "5 poin singkat dan 1 ajakan penutup.", ""],
              ["Batasan", "Bahasa sederhana, maksimal 120 kata, tanpa istilah asing.", ""]]),
            ("judul", "Bagian B: Ceklis perbandingan hasil"),
            ("tabel", ["Kriteria", "Prompt asal (✓/✗)", "Prompt terstruktur (✓/✗)"],
             [["Sesuai sasaran pembaca", "", ""], ["Format sesuai permintaan", "", ""], ["Panjang sesuai", "", ""], ["Bahasa mudah dipahami", "", ""], ["Tidak ada informasi yang meragukan", "", ""]]),
            ("judul", "Bagian C: Jurnal iterasi"),
            ("tabel", ["Iterasi", "Perubahan pada prompt", "Hasil yang membaik"],
             [["1", "", ""], ["2", "", ""], ["3", "", ""]]),
        ]),
    bacaan=[
        ("judul", "KA Generatif"),
        ("poin", [
            "KA generatif adalah KA yang dapat membuat konten baru (teks, gambar, suara) dari perintah pengguna.",
            "Model bahasa besar belajar dari sangat banyak teks lalu memprediksi kata berikutnya yang paling mungkin; KA tidak “mengerti” seperti manusia dan bisa salah.",
            "Prompt adalah perintah atau pertanyaan yang kita berikan kepada KA. Kualitas hasil sangat dipengaruhi kejelasan prompt.",
        ]),
        ("judul", "Unsur Prompt Terstruktur"),
        ("tabel", ["Unsur", "Pertanyaan pemandu"], [
            ["Peran", "KA diminta berperan sebagai siapa?"], ["Konteks", "Untuk siapa, dalam situasi apa?"],
            ["Tugas", "Apa yang harus dibuat? Gunakan kata kerja jelas."], ["Format", "Bentuk hasil: poin, tabel, dialog, poster?"],
            ["Batasan", "Panjang, gaya bahasa, hal yang dihindari."]]),
        ("judul", "Iterasi dan Etika"),
        ("poin", [
            "Iterasi: perbaiki prompt sedikit demi sedikit berdasarkan hasil sebelumnya.",
            "Jangan memasukkan data pribadi atau data pasien ke layanan KA.",
            "Hasil KA adalah draf; manusia tetap bertanggung jawab memeriksa kebenaran dan menyuntingnya.",
            "Jujur: sebutkan bila sebuah tugas dibuat dengan bantuan KA.",
        ]),
    ],
    diagnostik=[
        "Aplikasi KA apa yang pernah kamu pakai?",
        "Untuk apa biasanya kamu memakai KA?",
        "Pernahkah jawaban KA tidak sesuai keinginanmu? Mengapa?",
        "Benar atau salah: jawaban KA selalu benar.",
        "Data apa saja yang tidak boleh kamu ketik ke aplikasi KA?",
    ],
    soal=[
        "Apa yang dimaksud prompt?",
        "Sebutkan lima unsur prompt terstruktur.",
        "Perbaiki prompt asal berikut menjadi prompt terstruktur: “Buat tentang anemia.”",
        "Mengapa hasil KA perlu diperiksa ulang walaupun bahasanya meyakinkan?",
        "Apa yang dimaksud iterasi prompt? Beri contoh satu perubahan.",
        "Sebutkan dua contoh data yang tidak boleh dimasukkan ke layanan KA dan alasannya.",
    ],
    kunci=[
        "Perintah/pertanyaan yang diberikan kepada KA.",
        "Peran, konteks, tugas, format, batasan.",
        "Contoh: “Kamu perawat puskesmas. Buatkan 5 poin edukasi anemia untuk siswi SMK dengan bahasa sederhana, maksimal 100 kata, sertakan contoh makanan kaya zat besi.”",
        "KA memprediksi kata dan bisa membuat informasi salah (halusinasi) dengan bahasa yang meyakinkan.",
        "Memperbaiki prompt bertahap, misalnya menambah “untuk siswa SMP” agar bahasa lebih sederhana.",
        "Nama lengkap/NIS, data pasien/rekam medis; karena data pribadi dilindungi dan bisa disalahgunakan.",
    ],
    rubrik_judul="Jurnal Prompt",
    rubrik=[
        ["Unsur prompt", "Kelima unsur lengkap dan spesifik", "Empat unsur", "Dua–tiga unsur", "Satu unsur"],
        ["Perbandingan hasil", "Ceklis lengkap dengan alasan", "Ceklis lengkap tanpa alasan", "Ceklis sebagian", "Tidak diisi"],
        ["Iterasi", "≥ 2 iterasi dengan perubahan bermakna", "1 iterasi bermakna", "Iterasi tanpa perubahan berarti", "Tidak ada iterasi"],
        ["Etika & kejujuran", "Tidak ada data pribadi, mencatat penggunaan KA", "Satu kekurangan kecil", "Kurang memperhatikan", "Melanggar aturan"],
    ],
    glosarium=[
        ["KA generatif", "Kecerdasan artifisial yang dapat membuat konten baru."],
        ["Prompt", "Perintah atau pertanyaan untuk KA."],
        ["Prompt engineering", "Teknik menyusun prompt agar hasil KA sesuai kebutuhan."],
        ["Iterasi", "Perbaikan berulang sedikit demi sedikit."],
        ["Model bahasa besar", "Model KA yang dilatih dengan sangat banyak teks."],
        ["Halusinasi KA", "Informasi salah/karangan yang disajikan KA seolah benar."],
    ],
    pustaka=PUSTAKA + ["Kemendikdasmen. (2025). Modul Literasi dan Etika Kecerdasan Artifisial untuk Murid."],
),
# =====================================================================
dict(
    no=17, berkas="Evaluasi_Konten_KA", elemen=ELEMEN,
    topik="Mengevaluasi Konten Hasil KA: Cek Fakta Informasi Obat dan Penyakit",
    alokasi="3 JP (pertemuan 1: 2 JP; pertemuan 2: 1 JP, sisa 1 JP minggu itu untuk TP 18)",
    kesiapan=[
        "Siswa sudah menyusun prompt terstruktur dan mencatat hasil KA (TP 16).",
        "Siswa sering menerima informasi kesehatan dari media sosial dan grup percakapan tanpa memeriksa kebenarannya.",
        "Siswa KEP/FAR mulai mengenal sumber resmi (Kemenkes, BPOM, buku ajar).",
    ],
    karakteristik=[
        "Pengetahuan konseptual (halusinasi, bias, hak cipta, deepfake) dan metakognitif (menilai keandalan informasi).",
        "Sangat relevan: informasi obat dan penyakit yang salah dapat membahayakan pasien.",
        "Literasi tinggi: membaca teliti, membandingkan sumber, menulis penilaian beralasan.",
    ],
    profil={"Penalaran Kritis", "Kewargaan", "Kesehatan", "Komunikasi"},
    cp=CP,
    tp="TP 17 Mengevaluasi konten hasil KA (akurasi, bias, halusinasi, hak cipta) dengan cek fakta. [L]",
    indikator=[
        "Menjelaskan halusinasi, bias, dan masalah hak cipta pada konten KA.",
        "Memeriksa klaim dari jawaban KA dengan minimal dua sumber resmi.",
        "Menilai konten KA dengan kriteria akurasi, kelengkapan, bias, dan sumber.",
        "Memperbaiki konten KA yang keliru dengan mencantumkan sumber.",
        "Mengenali tanda gambar/video hasil rekayasa KA (deepfake) secara sederhana.",
    ],
    atp=ATP,
    lintas="Bahasa Indonesia (membaca kritis, fakta dan opini), Farmasi (informasi obat resmi BPOM), Keperawatan (edukasi pasien), PPKn (hak cipta, etika).",
    pedagogis="Model Problem Based Learning; metode investigasi berkelompok (detektif fakta), diskusi, presentasi.",
    kemitraan="Guru produktif KEP/FAR untuk memvalidasi hasil cek fakta (opsional).",
    lingkungan=LINGK,
    digital="Chatbot KA sesuai kebijakan sekolah, situs resmi (Kemenkes, BPOM, cekbpom.pom.go.id), Google Lens/penelusuran gambar, Google Form, Quizizz/Wayground.",
    sarana=SARANA,
    pemantik=[
        "Jika KA berkata “antibiotik dapat menyembuhkan flu”, apakah kamu percaya? Bagaimana cara memastikannya?",
        "Mengapa KA bisa menyebut sumber atau judul buku yang ternyata tidak ada?",
        "Bolehkah gambar buatan KA dipakai di poster sekolah tanpa keterangan?",
    ],
    bermakna="Siswa terbiasa tidak langsung percaya pada konten KA, terutama informasi kesehatan, dan mampu memeriksa kebenarannya dengan sumber resmi.",
    pertemuan=[
        dict(jp=2, judul="Detektif Fakta: Halusinasi dan Bias", awal=[
            AWAL,
            ["Asesmen diagnostik (5 soal benar/salah tentang mitos kesehatan) dan apersepsi.", "Bermakna", "Quizizz diagnostik"],
            ["Menyampaikan tujuan pembelajaran dan alur kegiatan.", "Berkesadaran", "Slide pembuka"],
        ], inti=[
            ["Guru menjelaskan halusinasi, bias, hak cipta, dan langkah cek fakta (klaim → sumber resmi → bandingkan → putuskan).", "Memahami", "Slide interaktif"],
            ["Investigasi kelompok: setiap kelompok mendapat satu jawaban KA tentang obat/penyakit (disiapkan guru, berisi kesalahan tersembunyi) dan memeriksa setiap klaim (LKPD bagian A).", "Mengaplikasi", "Kartu jawaban KA, LKPD"],
            ["Kelompok mengisi lembar penilaian konten dan menulis versi perbaikan dengan sumber (LKPD bagian B).", "Mengaplikasi", "LKPD bagian B"],
            ["Presentasi temuan: “kesalahan paling berbahaya yang kami temukan”.", "Mengaplikasi", "Proyektor/HP"],
        ], penutup=[
            ["Merefleksi: “Apa yang akan saya lakukan sebelum membagikan informasi kesehatan?”", "Merefleksi", "Google Form refleksi"],
            ["Kuis formatif 5 soal.", "Menggembirakan", "Quizizz"],
            DOA,
        ]),
        dict(jp=1, judul="Gambar Buatan KA, Hak Cipta, dan Tes", awal=[
            AWAL_1JP,
            ["Permainan “asli atau buatan KA?” dengan 5 gambar.", "Menggembirakan", "Slide gambar"],
        ], inti=[
            ["Diskusi tanda gambar buatan KA, deepfake, dan aturan mencantumkan keterangan “dibuat dengan bantuan KA”.", "Memahami", "Slide"],
            ["Asesmen tertulis individu (6 soal).", "Mengaplikasi", "Google Form"],
        ], penutup=[
            ["Merefleksi singkat dan doa penutup.", "Merefleksi", "—"],
        ]),
    ],
    dif_dukung="Diberi jawaban KA yang lebih pendek (3 klaim) dan daftar tautan sumber resmi yang sudah disiapkan.",
    dif_mahir="Meminta dua layanan KA berbeda menjawab pertanyaan yang sama, lalu membandingkan akurasinya dengan sumber resmi.",
    asesmen=[
        ["Asesmen Awal (Diagnostik)", "Kuis benar/salah 5 mitos kesehatan", "Soal diagnostik (Lampiran 3a)"],
        ["Asesmen Proses (Formatif)", "Investigasi kelompok, lembar penilaian konten, presentasi", "LKPD, lembar observasi"],
        ["Asesmen Akhir (TP)", "Tes tertulis dan produk lembar cek fakta", "Soal (Lampiran 3b), rubrik (Lampiran 3c)"],
    ],
    remedial="Siswa dengan nilai < 61 melakukan cek fakta ulang pada satu jawaban KA pendek dengan bimbingan langkah, lalu mengerjakan soal setara.",
    pengayaan="Siswa yang tuntas membuat poster “5 Langkah Cek Fakta Informasi Kesehatan” untuk mading/kelas.",
    mpi=[
        ["Apersepsi / Pemantik", "Kuis mitos atau fakta kesehatan", "Quizizz/Wayground"],
        ["Materi Inti", "Slide halusinasi, bias, dan langkah cek fakta", "Canva"],
        ["LKPD", "Kartu jawaban KA dan lembar cek fakta", "Google Docs/Classroom"],
        ["Asesmen Formatif", "Permainan asli atau buatan KA", "Wayground"],
        ["Refleksi", "Form refleksi", "Google Form"],
    ],
    lkpd=dict(judul="Detektif Fakta Kesehatan", tujuan="Siswa dapat mengevaluasi konten hasil KA dengan cek fakta dari sumber resmi.",
        petunjuk=[
            "Kerjakan berkelompok (3–4 orang).",
            "Gunakan minimal dua sumber resmi: situs Kemenkes, BPOM, WHO, atau buku ajar.",
            "Jangan membagikan informasi yang belum terbukti benar.",
        ],
        isi=[
            ("judul", "Contoh kartu jawaban KA (berisi kesalahan yang harus ditemukan)"),
            ("catatan", "“Flu dapat disembuhkan dengan antibiotik seperti amoksisilin. Minum antibiotik boleh dihentikan saat badan sudah enak. "
                        "Parasetamol aman diminum berapa pun jumlahnya. Menurut penelitian Universitas X tahun 2021, vitamin C dosis tinggi mencegah semua jenis flu.”"),
            ("judul", "Bagian A: Periksa setiap klaim"),
            ("tabel", ["Klaim KA", "Sumber resmi yang dicek", "Benar / Salah / Meragukan", "Fakta yang benar"],
             [["1.", "", "", ""], ["2.", "", "", ""], ["3.", "", "", ""], ["4.", "", "", ""]]),
            ("judul", "Bagian B: Penilaian konten dan perbaikan"),
            ("tabel", ["Kriteria", "Nilai (1–4)", "Alasan"],
             [["Akurasi", "", ""], ["Kelengkapan", "", ""], ["Bebas bias", "", ""], ["Sumber dapat dicek", "", ""]]),
            ("teks", "Tulis versi perbaikan (maksimal 80 kata) dan cantumkan sumbernya: ..........................................................."),
        ]),
    bacaan=[
        ("judul", "Masalah pada Konten KA"),
        ("tabel", ["Masalah", "Penjelasan dan contoh"], [
            ["Halusinasi", "KA mengarang fakta, angka, atau sumber yang tidak ada, misalnya judul penelitian palsu."],
            ["Bias", "Jawaban berat sebelah karena data latih, misalnya contoh perawat selalu perempuan."],
            ["Informasi usang", "Data latih KA punya batas waktu sehingga aturan terbaru bisa tidak diketahui."],
            ["Hak cipta", "Gambar/teks KA bisa mirip karya orang lain; cantumkan keterangan dan hormati karya asli."],
            ["Deepfake", "Gambar/video/suara palsu yang meniru orang nyata."]]),
        ("judul", "Langkah Cek Fakta"),
        ("nomor", [
            "Pisahkan jawaban KA menjadi klaim-klaim kecil.",
            "Cari setiap klaim di sumber resmi (Kemenkes, BPOM, WHO, buku ajar), bukan di media sosial.",
            "Bandingkan minimal dua sumber.",
            "Putuskan: benar, salah, atau meragukan; tulis fakta yang benar beserta sumbernya.",
            "Untuk keputusan pengobatan, selalu ikuti dokter/apoteker.",
        ]),
        ("judul", "Fakta untuk Kartu Contoh (kunci guru)"),
        ("poin", [
            "Flu disebabkan virus; antibiotik tidak membunuh virus (Kemenkes, gerakan penggunaan antibiotik bijak).",
            "Antibiotik harus diminum sesuai resep sampai habis untuk mencegah resistensi.",
            "Parasetamol berlebihan dapat merusak hati; patuhi dosis pada kemasan/anjuran tenaga kesehatan (BPOM).",
            "Klaim penelitian tanpa identitas jelas harus dianggap meragukan sampai sumbernya ditemukan.",
        ]),
    ],
    diagnostik=[
        "Benar atau salah: antibiotik dapat menyembuhkan flu.",
        "Benar atau salah: semua informasi di internet sudah diperiksa kebenarannya.",
        "Sebutkan satu situs resmi informasi kesehatan di Indonesia.",
        "Pernahkah kamu menerima pesan berantai tentang kesehatan? Apa yang kamu lakukan?",
        "Apa arti hoaks?",
    ],
    soal=[
        "Apa yang dimaksud halusinasi KA? Beri contoh.",
        "Sebutkan langkah-langkah cek fakta.",
        "KA menyebut “Menurut penelitian Universitas X tahun 2021…”. Bagaimana kamu memeriksa kebenarannya?",
        "Mengapa informasi obat dari KA harus dicek dengan sumber resmi seperti BPOM?",
        "Berikan satu contoh bias pada konten KA dan dampaknya.",
        "Apa yang sebaiknya dicantumkan saat memakai gambar buatan KA di poster sekolah?",
    ],
    kunci=[
        "KA mengarang informasi/sumber yang tidak ada seolah benar; contoh judul penelitian palsu.",
        "Pisahkan klaim, cari di sumber resmi, bandingkan minimal dua sumber, putuskan dan tulis fakta beserta sumber.",
        "Mencari judul, penulis, dan lembaga di situs resmi/jurnal; jika tidak ditemukan, anggap meragukan.",
        "Kesalahan informasi obat dapat membahayakan kesehatan; BPOM adalah lembaga resmi pengawas obat.",
        "Contoh: gambar dokter selalu laki-laki; memperkuat stereotip.",
        "Keterangan “dibuat dengan bantuan KA” dan nama layanan yang dipakai.",
    ],
    rubrik_judul="Lembar Cek Fakta",
    rubrik=[
        ["Identifikasi klaim", "Semua klaim keliru ditemukan", "Sebagian besar ditemukan", "Sebagian kecil", "Tidak ada"],
        ["Penggunaan sumber", "≥ 2 sumber resmi untuk setiap klaim", "Sumber resmi untuk sebagian klaim", "Sumber tidak resmi", "Tanpa sumber"],
        ["Penilaian konten", "Nilai dan alasan tepat untuk 4 kriteria", "3 kriteria tepat", "1–2 kriteria tepat", "Tidak diisi"],
        ["Versi perbaikan", "Akurat, jelas, dan bersumber", "Akurat tanpa sumber", "Masih ada kesalahan", "Tidak dibuat"],
    ],
    glosarium=[
        ["Cek fakta", "Memeriksa kebenaran informasi dengan sumber tepercaya."],
        ["Klaim", "Pernyataan yang dianggap benar oleh penulisnya."],
        ["Halusinasi KA", "Informasi karangan KA yang tampak meyakinkan."],
        ["Bias", "Kecenderungan berat sebelah dalam data atau jawaban."],
        ["Deepfake", "Konten palsu buatan KA yang meniru orang nyata."],
        ["Hak cipta", "Hak pencipta atas karyanya."],
        ["Resistensi antibiotik", "Kuman menjadi kebal terhadap antibiotik."],
    ],
    pustaka=PUSTAKA + [
        "Badan POM RI. Informasi Obat dan Cek Produk BPOM (cekbpom.pom.go.id).",
        "Kementerian Kesehatan RI. Penggunaan Antibiotik yang Bijak (Gema Cermat).",
    ],
),
# =====================================================================
dict(
    no=18, berkas="Design_Thinking_Proyek_KA", elemen=ELEMEN,
    topik="Merancang Solusi KA dengan Design Thinking: Proyek Pengenal Gambar untuk Edukasi Kesehatan",
    alokasi="5 JP (pertemuan 1: 1 JP setelah TP 17 selesai; pertemuan 2: 2 JP; pertemuan 3: 2 JP), termasuk sumatif elemen PPKA",
    kesiapan=[
        "Siswa sudah menyusun prompt dan mengevaluasi konten KA (TP 16–17) serta mengenal konsep KA belajar dari data (semester 1).",
        "Siswa belum pernah melatih model KA sendiri.",
        "Siswa KEP/FAR memiliki banyak contoh masalah nyata di sekolah dan lingkungan kesehatan yang dapat diangkat menjadi proyek.",
    ],
    karakteristik=[
        "Pengetahuan prosedural dan metakognitif: design thinking (empati, definisi, ide, prototipe, uji) dan pelatihan model klasifikasi gambar.",
        "Relevan: KA klasifikasi gambar dipakai di bidang kesehatan (misalnya membantu membaca citra medis), selalu dengan pengawasan tenaga ahli.",
        "Tingkat kesulitan tinggi; dikerjakan dalam kelompok dengan pembagian peran.",
    ],
    profil={"Kreativitas", "Kolaborasi", "Penalaran Kritis", "Komunikasi", "Kesehatan"},
    cp=CP,
    tp="TP 18 Merancang solusi KA sederhana melalui design thinking (empati → definisi → ide → prototipe → uji). [L][N]",
    indikator=[
        "Menggali masalah pengguna melalui wawancara singkat (empati).",
        "Merumuskan pernyataan masalah dan ide solusi berbantuan KA.",
        "Mengumpulkan dan melabeli data gambar secara seimbang dan sesuai etika.",
        "Melatih model klasifikasi gambar di Teachable Machine dan mengujinya.",
        "Menghitung akurasi uji sederhana (benar ÷ jumlah uji × 100%) dan menjelaskan keterbatasan model.",
        "Mempresentasikan proyek beserta pertimbangan etika.",
    ],
    atp=ATP,
    lintas="Matematika (persentase, akurasi), Bahasa Indonesia (presentasi), Keperawatan/Farmasi (masalah nyata layanan kesehatan), Seni Budaya (desain poster).",
    pedagogis="Model Project Based Learning dengan tahapan design thinking; kerja kelompok berperan (ketua, pengumpul data, pelatih model, penguji, presenter).",
    kemitraan="Petugas UKS, guru produktif KEP/FAR, atau kader kesehatan sebagai narasumber wawancara empati dan penilai tamu presentasi.",
    lingkungan=LINGK,
    digital="Teachable Machine (teachablemachine.withgoogle.com) di browser Chrome HP atau HP/laptop guru, kamera HP, Google Slides/Canva untuk presentasi, Google Form.",
    sarana=SARANA + " Benda contoh sesuai proyek (misalnya kemasan kosong tablet/sirup/salep, contoh sampah non-infeksius).",
    pemantik=[
        "Masalah kecil apa di UKS atau lingkungan kesehatan yang bisa dibantu KA?",
        "Bagaimana KA “belajar” membedakan gambar tablet dan sirup?",
        "Apa yang terjadi jika data latihnya hanya foto dari satu sisi atau satu warna?",
    ],
    bermakna="Siswa mengalami sendiri proses merancang solusi berbantuan KA yang berpusat pada manusia, memahami bahwa kualitas KA bergantung pada data, dan bahwa keputusan kesehatan tetap di tangan manusia.",
    pertemuan=[
        dict(jp=1, judul="Empati dan Definisi Masalah", awal=[
            AWAL_1JP,
            ["Asesmen diagnostik lisan (5 soal) dan contoh video singkat KA pengenal gambar.", "Bermakna", "Video"],
        ], inti=[
            ["Guru menjelaskan design thinking dan contoh proyek (pengenal bentuk sediaan obat untuk edukasi: tablet, kapsul, sirup, salep; atau pemilah sampah medis/non-medis untuk edukasi).", "Memahami", "Slide"],
            ["Kelompok mewawancarai narasumber/teman (empati) dan menulis pernyataan masalah “Bagaimana kita dapat membantu … agar …?” (LKPD bagian A).", "Mengaplikasi", "LKPD bagian A"],
        ], penutup=[
            ["Merefleksi singkat dan pembagian tugas mengumpulkan foto benda (bukan foto orang).", "Merefleksi", "—"],
            DOA,
        ]),
        dict(jp=2, judul="Ide, Data, dan Prototipe Model", awal=[
            AWAL,
            ["Unplugged “mesin belajar”: kelas mengelompokkan kartu gambar dan menebak aturan yang dipakai mesin.", "Menggembirakan", "Kartu gambar"],
            ["Menyampaikan tujuan, kriteria proyek (rubrik), dan alur kegiatan.", "Berkesadaran", "Rubrik"],
        ], inti=[
            ["Guru mendemonstrasikan Teachable Machine: kelas, sampel, melatih (train), dan pratinjau.", "Memahami", "Teachable Machine"],
            ["Kelompok mengumpulkan ≥ 30 foto per kelas dari berbagai sudut, latar, dan cahaya; data seimbang antar kelas (LKPD bagian B).", "Mengaplikasi", "Kamera HP"],
            ["Melatih model dan mencoba pratinjau; mencatat hal yang membuat model salah.", "Mengaplikasi", "Teachable Machine"],
            ["Memperbaiki data (menambah variasi) lalu melatih ulang.", "Mengaplikasi", "LKPD bagian B"],
        ], penutup=[
            ["Merefleksi: “Data seperti apa yang membuat model kami lebih baik?”", "Merefleksi", "Google Form refleksi"],
            DOA,
        ]),
        dict(jp=2, judul="Uji, Presentasi, dan Tes (Sumatif Elemen PPKA)", awal=[
            AWAL,
            ["Menyampaikan tata cara uji, presentasi (3 menit per kelompok), dan tes.", "Berkesadaran", "Rubrik"],
        ], inti=[
            ["Uji: kelompok menguji model dengan 10 foto baru yang tidak dipakai melatih dan menghitung akurasi (LKPD bagian C).", "Mengaplikasi", "LKPD bagian C"],
            ["Presentasi proyek: masalah, solusi, data, hasil uji, keterbatasan, dan etika; kelompok lain memberi umpan balik.", "Mengaplikasi", "Slides/Canva, proyektor"],
            ["Tes tertulis individu (8 soal) elemen PPKA.", "Mengaplikasi", "Google Form"],
        ], penutup=[
            ["Merefleksi perjalanan belajar KKA semester 2 dan persiapan PSAT.", "Merefleksi", "Google Form refleksi"],
            DOA,
        ]),
    ],
    dif_dukung="Diberi topik proyek dan set kelas yang sudah ditentukan (tablet, sirup, salep) serta panduan langkah Teachable Machine bergambar.",
    dif_mahir="Menambah kelas “tidak dikenal”, membandingkan akurasi dengan jumlah data berbeda, atau mengekspor model dan menautkannya ke halaman web sederhana.",
    asesmen=[
        ["Asesmen Awal (Diagnostik)", "Pertanyaan lisan 5 soal tentang KA belajar dari data", "Soal diagnostik (Lampiran 3a)"],
        ["Asesmen Proses (Formatif)", "Lembar empati, catatan data dan pelatihan, observasi kerja kelompok", "LKPD, lembar observasi"],
        ["Asesmen Akhir (Sumatif elemen PPKA)", "Proyek dan presentasi (60%) dan tes tertulis (40%)", "Rubrik (Lampiran 3c) dan soal (Lampiran 3b)"],
    ],
    remedial="Siswa dengan nilai < 61 memperbaiki bagian proyek yang belum tuntas (misalnya uji dan perhitungan akurasi) dengan bimbingan, lalu mengikuti tes ulang setara. Nilai asli tetap dicatat.",
    pengayaan="Siswa yang tuntas mengembangkan model menjadi kuis edukasi kesehatan interaktif atau mempresentasikannya pada kegiatan sekolah.",
    mpi=[
        ["Apersepsi / Pemantik", "Video KA pengenal gambar", "YouTube"],
        ["Materi Inti", "Slide design thinking dan panduan Teachable Machine", "Canva"],
        ["LKPD", "Lembar proyek design thinking", "Google Docs/Classroom"],
        ["Asesmen Formatif", "Kuis konsep data latih dan akurasi", "Quizizz/Wayground"],
        ["Refleksi", "Form refleksi akhir semester", "Google Form"],
    ],
    lkpd=dict(judul="Proyek KA Sahabat Kesehatan", tujuan="Siswa dapat merancang, melatih, dan menguji solusi KA sederhana melalui design thinking.",
        petunjuk=[
            "Kerjakan berkelompok (4–5 orang) dengan peran: ketua, pengumpul data, pelatih model, penguji, presenter.",
            "Foto hanya benda (kemasan kosong, alat, sampah non-infeksius). Jangan memotret wajah orang atau data pasien.",
            "Model ini hanya untuk edukasi; tidak dipakai untuk menentukan obat atau diagnosis.",
            ATURAN_KA,
        ],
        isi=[
            ("judul", "Bagian A: Empati dan definisi"),
            ("tabel", ["Tahap", "Catatan kelompok"],
             [["Siapa pengguna dan apa kesulitannya? (hasil wawancara)", ""],
              ["Pernyataan masalah: Bagaimana kita dapat membantu … agar …?", ""],
              ["Ide solusi berbantuan KA (pilih satu dari 3 ide)", ""]]),
            ("judul", "Bagian B: Data dan pelatihan"),
            ("tabel", ["Kelas", "Jumlah foto", "Variasi (sudut/latar/cahaya)", "Catatan kesalahan model"],
             [["Kelas 1: ...........", "", "", ""], ["Kelas 2: ...........", "", "", ""], ["Kelas 3: ...........", "", "", ""]]),
            ("judul", "Bagian C: Uji model dengan 10 foto baru"),
            ("tabel", ["No", "Jawaban sebenarnya", "Tebakan model (%)", "Benar?"],
             [["1", "", "", ""], ["2", "", "", ""], ["…", "", "", ""], ["10", "", "", ""]]),
            ("teks", "Akurasi = jumlah benar ÷ 10 × 100% = ........ %. Keterbatasan model dan pertimbangan etika: ..................................."),
        ]),
    bacaan=[
        ("judul", "Design Thinking"),
        ("tabel", ["Tahap", "Kegiatan"], [
            ["Empati", "Memahami pengguna melalui wawancara/pengamatan."], ["Definisi", "Merumuskan masalah inti."],
            ["Ide", "Mengumpulkan banyak ide lalu memilih yang paling mungkin."], ["Prototipe", "Membuat versi awal solusi."],
            ["Uji", "Mencoba pada pengguna, mengukur, lalu memperbaiki."]]),
        ("judul", "KA Klasifikasi Gambar dengan Teachable Machine"),
        ("poin", [
            "Klasifikasi gambar: KA menebak kelas (kategori) sebuah gambar, misalnya tablet, sirup, atau salep.",
            "Model belajar dari data latih berlabel. Data harus banyak, bervariasi, dan seimbang antar kelas.",
            "Langkah: buat proyek gambar → beri nama kelas → unggah/ambil foto → Train Model → uji di Preview.",
            "Uji dengan foto baru yang tidak dipakai melatih. Akurasi = benar ÷ jumlah uji × 100%.",
            "Keterbatasan: model bisa salah pada latar/cahaya baru dan tidak memahami arti benda seperti manusia.",
        ]),
        ("judul", "Etika Proyek KA"),
        ("poin", [
            "Tidak memakai foto wajah atau data pribadi tanpa izin.",
            "Menyebut keterbatasan model secara jujur.",
            "Keputusan kesehatan tetap oleh tenaga kesehatan; KA hanya alat bantu.",
        ]),
    ],
    diagnostik=[
        "Bagaimana cara KA belajar? (mengulang semester 1)",
        "Sebutkan satu contoh KA yang mengenali gambar di HP-mu.",
        "Apa yang dimaksud data latih?",
        "Masalah apa yang sering terjadi di UKS atau ruang praktik?",
        "Berapa persen 8 dari 10?",
    ],
    soal=[
        "Sebutkan dan jelaskan lima tahap design thinking.",
        "Mengapa tahap empati penting sebelum membuat solusi?",
        "Apa yang dimaksud data latih dan label?",
        "Mengapa data latih harus bervariasi dan seimbang?",
        "Model diuji dengan 20 foto baru dan benar 17. Berapa akurasinya?",
        "Mengapa pengujian harus memakai foto yang tidak dipakai saat melatih?",
        "Sebutkan dua keterbatasan model klasifikasi gambar yang kamu buat.",
        "Sebutkan dua pertimbangan etika dalam proyek KA di bidang kesehatan.",
    ],
    kunci=[
        "Empati, definisi, ide, prototipe, uji (dengan penjelasan singkat masing-masing).",
        "Agar solusi menjawab kebutuhan nyata pengguna, bukan asumsi pembuat.",
        "Data latih = contoh untuk melatih model; label = nama kelas yang benar untuk setiap contoh.",
        "Agar model tidak hanya mengenali satu kondisi dan tidak berat sebelah ke kelas yang datanya banyak.",
        "17 ÷ 20 × 100% = 85%.",
        "Agar mengukur kemampuan model pada data baru, bukan hafalan.",
        "Contoh: salah pada cahaya gelap/latar baru; tidak bisa membedakan benda yang sangat mirip.",
        "Contoh: tidak memakai data pribadi/wajah tanpa izin; keputusan kesehatan tetap oleh tenaga kesehatan.",
    ],
    rubrik_judul="Proyek dan Presentasi KA",
    rubrik=[
        ["Empati & definisi", "Masalah jelas dari wawancara, pernyataan masalah tepat", "Masalah jelas, pernyataan kurang tepat", "Masalah kurang jelas", "Tidak ada"],
        ["Data latih", "≥ 30 foto per kelas, bervariasi, seimbang", "20–29 foto atau kurang variasi", "< 20 foto per kelas", "Tidak ada data"],
        ["Model & uji", "Model berjalan, uji 10 foto baru, akurasi dihitung benar", "Uji kurang dari 10 foto", "Akurasi keliru", "Tidak diuji"],
        ["Keterbatasan & etika", "Jujur dan tepat menyebut keterbatasan dan etika", "Sebagian", "Sangat singkat", "Tidak ada"],
        ["Presentasi & kerja sama", "Runtut, jelas, semua anggota berperan", "Cukup jelas", "Kurang jelas/sebagian berperan", "Tidak presentasi"],
    ],
    glosarium=[
        ["Design thinking", "Cara merancang solusi yang berpusat pada pengguna."],
        ["Empati", "Memahami perasaan dan kebutuhan pengguna."],
        ["Prototipe", "Versi awal sebuah solusi untuk diuji."],
        ["Klasifikasi", "Mengelompokkan data ke dalam kelas/kategori."],
        ["Data latih", "Contoh data untuk melatih model KA."],
        ["Label", "Nama kelas yang benar pada data latih."],
        ["Akurasi", "Persentase tebakan model yang benar."],
        ["Teachable Machine", "Alat daring gratis untuk melatih model KA sederhana."],
    ],
    pustaka=PUSTAKA + [
        "Google. Teachable Machine (teachablemachine.withgoogle.com).",
        "Hasso Plattner Institute of Design at Stanford. An Introduction to Design Thinking: Process Guide.",
    ],
),
]
