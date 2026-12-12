# Modul Ajar & RPP — Teknologi Informatika Kelas XI

## Identitas

| | |
|---|---|
| Satuan pendidikan | SMKS Sentosa |
| Kelas / Fase | XI FAR, XI KEP / Fase F |
| Mata pelajaran | Teknologi Informatika (acuan: CP Informatika Fase F) |
| Semester | 2 (Genap) 2026/2027 |
| Alokasi waktu | 16 pertemuan × 2 JP (90 menit) |
| Bab | 1. Analisis Data untuk Keputusan dan Prediksi · 2. Algoritma dan Pemrograman (Python) |
| KKTP | 75 (lihat [kktp.md](kktp.md)) |

## 1. Identifikasi

**Peserta didik**
- Siswa Farmasi dan Keperawatan kelas XI. Mereka sudah mengenal spreadsheet dan berpikir komputasional, tetapi pengalaman pemrograman teks masih minim.
- Kebutuhan:
  - data dan kasus kesehatan yang nyata (data terbuka BPS/Kemenkes)
  - langkah praktik bertahap
  - **semua dikerjakan dari HP** karena sekolah tidak punya komputer (aplikasi Google Sheets, Pydroid 3)

**Materi:**
- Analisis data: sumber data terbuka, pembersihan data, statistik deskriptif, visualisasi, tren, dan prediksi.
- Pemrograman Python: variabel, percabangan, perulangan, list, fungsi.
- Strategi algoritma dan efisiensinya.

**DPL:** Penalaran Kritis, Kemandirian, Kreativitas, Kolaborasi, Kesehatan.

## 2. Desain Pembelajaran

**CP Informatika Fase F (BSKAP 046/H/KR/2025, ringkasan elemen yang dipakai)**
- **Analisis Data:** murid mampu memanfaatkan sumber data yang terbuka, terpercaya, dan legal; mengolah dan menganalisis data; serta menggunakannya untuk pengambilan keputusan dan prediksi.
- **Algoritma dan Pemrograman:** murid mampu menganalisis beberapa strategi algoritmik beserta justifikasi efisiensinya, memilih solusi yang optimal, dan mengimplementasikannya dalam program dengan struktur data yang sesuai.

> Cocokkan redaksi CP dan TP dengan 18 TP yang sudah dipakai di file nilai TI XI. Kode TP di bawah bisa disesuaikan.

**Tujuan Pembelajaran**

| Kode | TP | Pertemuan |
|---|---|---|
| AD.1 | Menjelaskan siklus analisis data dan merumuskan pertanyaan data | 1 |
| AD.2 | Mencari dan menilai sumber data terbuka yang terpercaya dan legal | 2 |
| AD.3 | Membersihkan dan merapikan data | 3 |
| AD.4 | Menghitung dan menafsirkan statistik deskriptif | 4 |
| AD.5 | Membuat visualisasi dan dasbor data yang tepat | 5 |
| AD.6 | Membaca tren dan membuat prediksi sederhana | 6 |
| AD.7 | Mengambil keputusan berbasis data dan mengomunikasikannya | 7 |
| AP.1 | Menulis program Python dengan variabel, tipe data, input/output | 8 |
| AP.2 | Menggunakan operator dan percabangan | 9 |
| AP.3 | Menggunakan perulangan | 10 |
| AP.4 | Mengolah kumpulan data dengan list | 11 |
| AP.5 | Membuat fungsi untuk memecah masalah | 12 |
| AP.6 | Membandingkan strategi pencarian dan efisiensinya | 13 |
| AP.7 | Membandingkan algoritma pengurutan dan efisiensinya | 14 |
| AP.8–9 | Merancang dan membuat program solusi masalah kesehatan sederhana | 15–16 |

**Praktik pedagogis:**
- Bab 1: PBL dengan kasus data kesehatan.
- Bab 2: *live coding*, *pair programming*, dan PjBL mini.

**Kemitraan (opsional):** guru produktif FAR/KEP membantu menilai apakah kesimpulan data masuk akal.

**Digital:**
- Web pusat (MPI, tugas).
- Google Sheets.
- Situs data terbuka: BPS (bps.go.id), Satu Data Indonesia (data.go.id), profil kesehatan Kemenkes.
- Python di HP: aplikasi **Pydroid 3** (Android, gratis, bisa luring) atau **Programiz** di peramban (untuk iPhone).

---

## 3. Pengalaman Belajar per Pertemuan

> Awal dan Penutup mengikuti [kegiatan rutin](README.md#kegiatan-rutin-berlaku-di-semua-rpp). Inti = 70 menit.

### BAB 1 — ANALISIS DATA UNTUK KEPUTUSAN DAN PREDIKSI

#### Pertemuan 1 — Siklus Analisis Data
**TP:** AD.1

**Pemantik:** "Bagaimana Dinas Kesehatan tahu daerah mana yang perlu tambahan vaksin?"

**Materi (acuan MPI)**
- Siklus analisis data:
  1. Rumuskan pertanyaan.
  2. Kumpulkan data.
  3. Bersihkan.
  4. Olah dan analisis.
  5. Visualisasikan.
  6. Simpulkan dan putuskan.
- Pertanyaan data yang baik: spesifik, terukur, bisa dijawab dengan data. Contoh: "Bulan apa kasus DBD tertinggi di provinsi kita?"
- Jenis data:
  - kualitatif dan kuantitatif
  - diskret dan kontinu
  - data primer dan data sekunder

**Memahami (20')** — Siswa mengurutkan siklus di MPI dan memilah pertanyaan data yang baik dan yang buruk.

**Mengaplikasi (40')** — Kelompok memilih 1 topik dari daftar dataset yang disiapkan guru (misalnya DBD, imunisasi, jumlah fasilitas kesehatan), lalu merumuskan 3 pertanyaan data dan menentukan data yang dibutuhkan.

**Merefleksi (10')** — "Pertanyaan mana yang paling bermanfaat untuk masyarakat?"

**Asesmen:** kuis MPI dan lembar pertanyaan data.

#### Pertemuan 2 — Sumber Data Terbuka, Terpercaya, dan Legal
**TP:** AD.2

**Pemantik:** "Data di grup WhatsApp dan data dari BPS, mana yang bisa dipercaya?"

**Materi (acuan MPI)**
- **Data terbuka** = data yang boleh diakses dan dipakai publik.
- Contoh sumber: BPS, Satu Data Indonesia, Kemenkes, WHO.
- Ciri sumber terpercaya:
  - lembaga resmi
  - metodologi jelas
  - tanggal jelas
  - bisa diverifikasi
- **Legal dan etis:** cek lisensi data, cantumkan sumber, jangan memakai data pribadi tanpa izin (UU PDP).
- Cara membuat salinan dataset di Google Sheets. Sebagai wawasan, guru menunjukkan cara mencari dan mengunduh tabel dari BPS.

**Memahami (20')** — Guru mendemokan pencarian tabel di bps.go.id melalui MPI.

**Mengaplikasi (40')** — Guru menyiapkan 3–4 dataset siap pakai di Google Sheets (dari BPS/Kemenkes, sumber dicantumkan). Kelompok memilih 1 dataset sesuai topik, membuat salinannya, lalu mengisi kartu penilaian sumber. Kelompok yang ingin mencari sendiri boleh mencoba bps.go.id.

**Merefleksi (10')** — "Apa bahayanya mengambil keputusan dari data yang tidak jelas sumbernya?"

**Asesmen:** dataset dan kartu penilaian sumber.

#### Pertemuan 3 — Membersihkan Data
**TP:** AD.3

**Pemantik:** "Data ini ada yang kosong, ada yang ganda, ada yang 'Jkt' dan 'Jakarta'. Bisa langsung dianalisis?"

**Materi (acuan MPI)**
- Masalah data:
  - nilai kosong
  - duplikat
  - format tidak seragam
  - salah ketik
  - pencilan (*outlier*)
- Alat di Sheets:
  - hapus duplikat
  - *Find & Replace*
  - `TRIM`, `PROPER`
  - *Split text to columns*
  - filter nilai kosong
- Prinsip: simpan data asli, bersihkan di salinannya, dan catat perubahan.

**Memahami (20')** — Siswa mengikuti langkah membersihkan data contoh yang "kotor" di MPI.

**Mengaplikasi (40')** — Kelompok membersihkan datasetnya (guru sengaja menyisipkan beberapa kesalahan) dan mencatat 3 perubahan yang dilakukan.

**Merefleksi (10')** — "Kesalahan data apa yang paling sering muncul?"

**Asesmen:** data bersih dan log perubahan.

#### Pertemuan 4 — Statistik Deskriptif
**TP:** AD.4

**Pemantik:** "Rata-rata berat badan bayi di desa A normal, tetapi masih ada yang stunting. Kok bisa?"

**Materi (acuan MPI)**
- Ukuran pemusatan: rata-rata (`AVERAGE`), median, modus. Kapan median lebih tepat daripada rata-rata?
- Ukuran sebaran: minimum, maksimum, jangkauan, simpangan baku (`STDEV`).
- Persentase dan perbandingan antarkelompok.
- `COUNTIFS`, `AVERAGEIFS`, dan tabel pivot.

**Memahami (20')** — Siswa menghitung statistik dari data contoh di MPI dan menafsirkan artinya.

**Mengaplikasi (40')** — Siswa menghitung statistik dataset kelompok dan menulis 3 temuan dalam kalimat.

**Merefleksi (10')** — "Mengapa satu angka rata-rata bisa menyesatkan?"

**Asesmen:** tabel statistik dan temuan.

#### Pertemuan 5 — Visualisasi dan Dasbor
**TP:** AD.5

**Pemantik:** "Mana yang lebih cepat dipahami: tabel 100 baris atau satu grafik?"

**Materi (acuan MPI)**
- Memilih grafik:
  - batang untuk membandingkan
  - garis untuk tren waktu
  - pencar (*scatter*) untuk hubungan dua variabel
  - histogram untuk sebaran
- Prinsip visualisasi yang jujur: sumbu dimulai dari 0 untuk grafik batang, judul jelas, satuan, sumber data.
- Dasbor sederhana: beberapa grafik dan angka kunci dalam satu halaman (aplikasi Google Sheets di HP).

**Memahami (20')** — Siswa mengikuti latihan "Grafik menyesatkan" di MPI.

**Mengaplikasi (40')** — Kelompok membuat dasbor berisi 2 grafik dan 2 angka kunci dari datasetnya.

**Merefleksi (10')** — "Apakah grafik saya bisa disalahpahami?"

**Asesmen:** dasbor (rubrik visualisasi).

#### Pertemuan 6 — Tren dan Prediksi Sederhana
**TP:** AD.6

**Pemantik:** "Berdasarkan data 5 tahun terakhir, kira-kira berapa kasus DBD tahun depan?"

**Materi (acuan MPI)**
- **Tren:** naik, turun, musiman.
- **Korelasi** (`CORREL`): hubungan dua variabel. Korelasi bukan sebab-akibat.
- Prediksi sederhana:
  - garis tren pada grafik
  - fungsi `FORECAST` / `TREND`
  - rata-rata bergerak
- Batas prediksi: prediksi adalah perkiraan, bisa salah, dan dipengaruhi kejadian tak terduga.
- Hubungannya dengan KA: model prediksi belajar pola dari data.

**Memahami (20')** — Siswa memakai fungsi FORECAST/TREND pada data contoh di MPI. Garis tren pada grafik cukup didemokan guru.

**Mengaplikasi (40')** — Siswa membuat prediksi 1–2 periode ke depan untuk dataset kelompok dan menulis alasan serta batasannya.

**Merefleksi (10')** — "Seberapa yakin saya pada prediksi ini? Apa yang bisa membuatnya meleset?"

**Asesmen:** prediksi dan penjelasan.

#### Pertemuan 7 — Keputusan Berbasis Data + Sumatif Bab 1
**TP:** AD.7 (sumatif AD.1–AD.7)

**Materi (acuan MPI)**
- Dari temuan ke rekomendasi: "Data menunjukkan … maka sebaiknya …".
- Struktur laporan singkat: pertanyaan, sumber data, metode, temuan (grafik), prediksi, rekomendasi, batasan.
- Etika komunikasi data: jujur, tidak memotong data, dan menyebut sumber.

**Mengaplikasi (40')** — Kelompok menyusun dan mempresentasikan laporan singkat (3 menit).

**Sumatif (30'):** tes tertulis 10 soal, ditambah praktik berupa proyek analisis data kelompok (dataset bersih, statistik, dasbor, prediksi, rekomendasi).

### BAB 2 — ALGORITMA DAN PEMROGRAMAN (PYTHON)

#### Pertemuan 8 — Mengenal Python: Variabel, Tipe Data, Input/Output
**TP:** AP.1

**Pemantik:** "Bisakah komputer menghitung BMI ratusan pasien sekaligus?"

**Materi (acuan MPI)**
- Python: bahasa pemrograman yang mudah dibaca dan dipakai di bidang data, KA, dan web.
- `print()`, `input()`, dan komentar `#`.
- Variabel dan tipe data: `int`, `float`, `str`, `bool`.
- Konversi tipe: `int(input())`, `float(...)`.
- Contoh: `nama = input("Nama: ")` lalu `print("Halo", nama)`.

**Memahami (20')** — Siswa membuka Pydroid 3 (atau Programiz) di HP dan menjalankan program pertama mengikuti MPI. Tips mengetik kode di HP: aktifkan baris simbol di keyboard Pydroid.

**Mengaplikasi (40')** — Siswa membuat program "Kartu Pasien": input nama, umur, berat, dan tinggi, lalu tampilkan rapi.

**Merefleksi (10')** — "Galat apa yang saya temui, dan bagaimana memperbaikinya?"

**Asesmen:** kode dan kuis MPI.

#### Pertemuan 9 — Operator dan Percabangan
**TP:** AP.2

**Pemantik:** "Bagaimana program tahu seseorang termasuk berat badan kurang, normal, atau berlebih?"

**Materi (acuan MPI)**
- Operator aritmetika: `+ - * / // % **`.
- Operator perbandingan: `== != < > <= >=`.
- Operator logika: `and`, `or`, `not`.
- Percabangan `if`, `elif`, `else`, dan pentingnya indentasi.
- Contoh: hitung BMI = berat / (tinggi²), lalu tentukan kategorinya.

**Memahami (20')** — *Live coding* kategori BMI.

**Mengaplikasi (40')** — Siswa membuat program kategori tekanan darah atau suhu tubuh (normal, demam, hipotermia) dengan percabangan.

**Merefleksi (10')** — "Apa yang terjadi jika urutan kondisi `elif` ditukar?"

**Asesmen:** kode dan kuis MPI (menebak keluaran).

#### Pertemuan 10 — Perulangan
**TP:** AP.3

**Pemantik:** "Bagaimana mencetak jadwal minum obat 3 kali sehari selama 5 hari tanpa menulis 15 baris?"

**Materi (acuan MPI)**
- `for i in range(...)` untuk perulangan dengan jumlah tertentu.
- `while` untuk perulangan selama kondisi benar.
- `break` dan `continue`.
- Akumulator: menjumlah dan menghitung di dalam perulangan.

**Memahami (20')** — *Live coding* jadwal minum obat.

**Mengaplikasi (40')** — Siswa membuat program input suhu 5 pasien, lalu menghitung rata-rata dan jumlah pasien demam.

**Merefleksi (10')** — "Kapan saya memakai `for` dan kapan `while`?"

**Asesmen:** kode program.

#### Pertemuan 11 — List (Struktur Data)
**TP:** AP.4

**Pemantik:** "Bagaimana menyimpan daftar 50 nama obat dalam satu variabel?"

**Materi (acuan MPI)**
- List: `obat = ["Paracetamol", "Amoxicillin"]`.
- Indeks (mulai dari 0), `len()`, `append()`, `remove()`, dan *slicing*.
- Perulangan pada list, serta `sum()`, `max()`, `min()`.
- Pengenalan *dictionary*: `{"nama": "Paracetamol", "stok": 20}`.

**Memahami (20')** — *Live coding* daftar stok obat.

**Mengaplikasi (40')** — Siswa membuat program: simpan stok 5 obat, tampilkan obat dengan stok < 10, lalu hitung total stok.

**Merefleksi (10')** — "Apa keuntungan list dibanding banyak variabel terpisah?"

**Asesmen:** kode dan **sumatif lingkup materi 2a** (AP.1–AP.4): tes 10 soal.

#### Pertemuan 12 — Fungsi
**TP:** AP.5

**Pemantik:** "Rumus BMI dipakai di banyak tempat dalam program. Haruskah ditulis berulang-ulang?"

**Materi (acuan MPI)**
- Fungsi: `def hitung_bmi(berat, tinggi): return berat / tinggi**2`.
- Parameter, argumen, dan `return`.
- Dekomposisi: memecah masalah besar menjadi fungsi-fungsi kecil.
- Fungsi bawaan dan fungsi buatan sendiri.

**Memahami (20')** — Siswa mengubah program BMI menjadi fungsi mengikuti MPI.

**Mengaplikasi (40')** — Siswa membuat fungsi `kategori_bmi()`, `kebutuhan_air(berat)` (perkiraan umum 30–35 ml/kg, untuk latihan), lalu memanggilnya dari menu sederhana.

**Merefleksi (10')** — "Bagaimana fungsi membuat program lebih mudah diperbaiki?"

**Asesmen:** kode program.

#### Pertemuan 13 — Strategi Pencarian dan Efisiensi
**TP:** AP.6

**Pemantik:** "Mencari 1 nama di daftar 1.000 pasien: dibaca satu per satu, atau ada cara lebih cepat?"

**Materi (acuan MPI)**
- **Pencarian linear**: memeriksa satu per satu. Langkah terburuk = n.
- **Pencarian biner**: data harus terurut, lalu dibelah dua terus-menerus. Langkah ≈ log₂ n.
- Efisiensi diukur dari jumlah langkah. Untuk 1.000 data: linear sampai 1.000 langkah, biner sekitar 10 langkah.
- Pengenalan notasi O(n) dan O(log n).

**Memahami (20')** — Aktivitas *unplugged* "Tebak angka 1–100": siswa membandingkan jumlah tebakan dengan cara urut dan cara dibelah dua.

**Mengaplikasi (40')** — Siswa menulis fungsi pencarian linear dan biner di Python, lalu menghitung jumlah langkah untuk data berukuran 10, 100, dan 1.000.

**Merefleksi (10')** — "Kapan pencarian biner tidak bisa dipakai?"

**Asesmen:** kode dan tabel perbandingan langkah.

#### Pertemuan 14 — Algoritma Pengurutan dan Efisiensi
**TP:** AP.7

**Pemantik:** "Bagaimana mengurutkan antrean pasien berdasarkan nomor atau tingkat kegawatan?"

**Materi (acuan MPI)**
- *Bubble sort*: menukar pasangan yang bersebelahan, O(n²).
- *Selection sort*: memilih yang terkecil, O(n²).
- Fungsi bawaan `sorted()` jauh lebih efisien untuk data besar.
- Membandingkan algoritma berdasarkan jumlah langkah dan kesederhanaan, lalu memilih yang optimal sesuai kebutuhan.

**Memahami (20')** — Aktivitas *unplugged*: siswa berbaris dan mengurutkan diri berdasarkan nomor dengan cara *bubble sort*. Lalu siswa menonton animasinya di MPI.

**Mengaplikasi (40')** — Siswa membuat *bubble sort* di Python, menghitung jumlah pertukaran, lalu membandingkannya dengan `sorted()`.

**Merefleksi (10')** — "Mengapa memilih algoritma yang tepat penting untuk data rumah sakit yang besar?"

**Asesmen:** kode dan penjelasan perbandingan.

#### Pertemuan 15 — Proyek Program Kesehatan: Rancangan dan Pembuatan
**TP:** AP.8

**Materi (acuan MPI)**
- Langkah proyek:
  1. Masalah.
  2. Input–proses–output.
  3. Algoritma (flowchart/pseudocode).
  4. Kode.
  5. Uji.
- Contoh proyek:
  - pencatat suhu harian kelas
  - pengecek stok obat UKS
  - kalkulator BMI dan kebutuhan air
  - jadwal pengingat obat
- Syarat: ada percabangan, perulangan, list, minimal 2 fungsi, dan pencarian atau pengurutan.

**Mengaplikasi (60')** — Berpasangan, siswa membuat rancangan (flowchart) lalu mulai mengode.

**Merefleksi (10')** — Siswa mengisi daftar periksa kemajuan.

**Asesmen:** flowchart (formatif).

#### Pertemuan 16 — Proyek: Pengujian dan Presentasi + Sumatif Bab 2
**TP:** AP.9 (sumatif AP.5–AP.9)

**Materi (acuan MPI):** cara menguji program (data normal, data batas, data salah) dan cara mendemokan program.

**Mengaplikasi (40')** — Siswa menyelesaikan dan menguji program, lalu demo 2 menit per pasangan. Kelas besar: 5–6 pasangan demo di depan, sisanya demo di meja saat guru berkeliling.

**Sumatif (30'):** tes tertulis 10 soal, ditambah produk program dan demo sebagai praktik.

**Merefleksi** — Siswa merefleksikan pembelajaran satu semester.

---

## 4. Asesmen

- **Awal:** kuis diagnostik di awal bab 1 (spreadsheet) dan bab 2 (logika dasar).
- **Proses:** kuis MPI, lembar kerja, dan observasi *pair programming*.
- **Akhir:** nilai per bab = tes 40% + praktik 60%.

**Rubrik proyek (1–4)**

| Kriteria | 4 | 3 | 2 | 1 |
|---|---|---|---|---|
| Ketepatan analisis/program | Benar semua | Kesalahan kecil | Sebagian benar | Banyak salah |
| Kelengkapan syarat | Semua syarat terpenuhi | Kurang 1 | Kurang 2 | Kurang > 2 |
| Penalaran (kesimpulan/efisiensi) | Logis & berdasar data/langkah | Cukup logis | Kurang | Tidak ada |
| Komunikasi | Jelas & runtut | Cukup | Kurang | Tidak jelas |

**Tindak lanjut**
- Nilai < KKTP: remedial pada TP yang belum tercapai.
- Pengayaan: analisis data dengan Python (pustaka *pandas* di Pydroid 3).

## 5. Daftar Pustaka

- Keputusan Kepala BSKAP No. 046/H/KR/2025 (CP Informatika Fase F).
- Kemendikbudristek. (2021). *Buku Siswa Informatika SMA Kelas XI*.
- BPS. bps.go.id; Satu Data Indonesia. data.go.id.
- Python Software Foundation. *The Python Tutorial*. docs.python.org.
