# Modul Ajar & RPP — Teknologi Informatika Kelas XII

## Identitas

| | |
|---|---|
| Satuan pendidikan | SMKS Sentosa |
| Kelas / Fase | XII FAR, XII KEP / Fase F |
| Mata pelajaran | Teknologi Informatika (acuan: CP Informatika Fase F) |
| Semester | 2 (Genap) 2026/2027 |
| Alokasi waktu | 16 pertemuan × 2 JP (90 menit). **Inti: pertemuan 1–12**; 13–16 dipadatkan bila terpotong ujian sekolah |
| Bab | 1. Jaringan, Internet, dan Keamanan Digital · 2. Dampak Sosial Informatika · 3. Praktik Lintas Bidang |
| KKTP | 75 (lihat [kktp.md](kktp.md)) |

## 1. Identifikasi

**Peserta didik**
- Siswa Farmasi dan Keperawatan tingkat akhir yang akan masuk dunia kerja atau kuliah.
- Sudah mengenal analisis data dan pemrograman dasar.
- Kebutuhan: materi yang langsung berguna di tempat kerja kesehatan (keamanan data pasien, sistem informasi kesehatan, etika digital) dan portofolio digital.

**Materi:**
- Jaringan dan internet.
- Keamanan dan literasi digital.
- Dampak sosial informatika di bidang kesehatan.
- Regulasi (UU ITE, UU PDP).
- Proyek lintas bidang: artefak digital untuk layanan kesehatan.

**DPL:** Kewargaan, Penalaran Kritis, Kolaborasi, Kreativitas, Komunikasi.

## 2. Desain Pembelajaran

**CP Informatika Fase F (BSKAP 046/H/KR/2025, ringkasan elemen yang dipakai)**
- **Literasi Digital** (termasuk jaringan komputer dan internet): murid mampu memahami cara kerja jaringan dan internet, menerapkan keamanan akun dan data, serta memverifikasi konten digital.
- **Dampak Sosial Informatika:** murid mampu mengkritisi kasus-kasus terkini terkait informatika di masyarakat, termasuk aspek hukum, etika, dan profesi.
- **Praktik Lintas Bidang:** murid mampu bekerja dalam tim untuk merancang, membangun, menguji, dan mempresentasikan artefak komputasional untuk menyelesaikan masalah di bidang lain.

> Cocokkan redaksi CP dan TP dengan 18 TP yang sudah dipakai di file nilai TI XII.

**Tujuan Pembelajaran**

| Kode | TP | Pertemuan |
|---|---|---|
| LD.1 | Menjelaskan konsep, jenis, dan topologi jaringan komputer | 1 |
| LD.2 | Menjelaskan cara kerja internet (IP, DNS, paket data, HTTP/HTTPS) | 2 |
| LD.3 | Menganalisis ancaman keamanan jaringan dan cara perlindungannya | 3 |
| LD.4 | Menerapkan keamanan akun dan verifikasi konten digital | 4 |
| DS.1 | Menganalisis transformasi digital layanan kesehatan | 5 |
| DS.2 | Menjelaskan regulasi digital (UU ITE, UU PDP) dan penerapannya | 6 |
| DS.3 | Menganalisis jejak digital dan etika profesional di dunia maya | 7 |
| DS.4 | Mengkritisi kasus terkini informatika di masyarakat | 8 |
| PL.1 | Mengidentifikasi masalah nyata dan merumuskan solusi digital | 9 |
| PL.2 | Merancang solusi (alur, data, tampilan) | 10 |
| PL.3 | Membangun purwarupa artefak digital | 11 |
| PL.4 | Menguji, mempresentasikan, dan merefleksikan solusi | 12 |
| PL.5–6 | Menyempurnakan produk dan memamerkannya (pemadatan) | 13–14 |
| PR.1–2 | Menyusun portofolio dan CV digital untuk dunia kerja (pemadatan) | 15–16 |

**Praktik pedagogis:**
- Bab 1–2: inkuiri, studi kasus, dan diskusi.
- Bab 3: PjBL dengan *design thinking*.

**Kemitraan (opsional):** guru produktif FAR/KEP atau guru UKS berperan sebagai "klien" proyek.

**Digital:**
- Web pusat (MPI, tugas).
- Simulator jaringan sederhana (animasi di MPI).
- Pemeriksa keamanan akun: Google Security Checkup.
- Alat cek fakta: turnbackhoax.id, cekfakta.com.
- Untuk proyek (semua bisa dari HP): situs di aplikasi Canva, atau Google Forms + Sheets + grafik sebagai aplikasi pendataan.

---

## 3. Pengalaman Belajar per Pertemuan

> Awal dan Penutup mengikuti [kegiatan rutin](README.md#kegiatan-rutin-berlaku-di-semua-rpp). Inti = 70 menit.

### BAB 1 — JARINGAN, INTERNET, DAN KEAMANAN DIGITAL

#### Pertemuan 1 — Jaringan Komputer
**TP:** LD.1

**Pemantik:** "Bagaimana data pasien di loket pendaftaran langsung muncul di komputer dokter?"

**Materi (acuan MPI)**
- Jaringan komputer = perangkat yang saling terhubung untuk berbagi data dan sumber daya.
- Jenis jaringan menurut luasnya:
  - **PAN**: Bluetooth
  - **LAN**: satu gedung atau klinik
  - **MAN**: satu kota
  - **WAN**: internet
- Media: kabel (UTP, fiber optik) dan nirkabel (Wi-Fi, seluler).
- Perangkat: *router*, *switch*, *access point*, modem.
- Topologi: bus, *star*, *ring*, *mesh*, beserta kelebihan dan kekurangannya.
- Model *client–server* (SIMRS) dan *peer-to-peer*.

**Memahami (20')** — Siswa mencocokkan perangkat dengan fungsinya dan topologi dengan gambarnya di MPI.

**Mengaplikasi (40')** — Kelompok menggambar rancangan jaringan sebuah klinik atau apotek (loket, ruang periksa, apotek, server, Wi-Fi tamu), lalu menjelaskan pilihan topologinya.

**Merefleksi (10')** — "Apa yang terjadi pada layanan klinik jika switch utama rusak?"

**Asesmen:** kuis MPI dan gambar rancangan.

#### Pertemuan 2 — Cara Kerja Internet
**TP:** LD.2

**Pemantik:** "Saat mengetik alamat situs, apa yang terjadi dalam satu detik itu?"

**Materi (acuan MPI)**
- **Alamat IP** (IPv4/IPv6) sebagai "alamat rumah" perangkat.
- **DNS** sebagai "buku telepon" yang mengubah nama domain menjadi IP.
- Data dipecah menjadi **paket**, dikirim lewat banyak router, lalu disusun ulang di tujuan.
- **Protokol:** TCP/IP, HTTP, dan HTTPS (terenkripsi, ditandai ikon gembok).
- ISP dan *cloud*: data kita tersimpan di pusat data.

**Memahami (20')** — Siswa menonton animasi perjalanan paket di MPI.

**Mengaplikasi (40')** — Bermain peran *unplugged* "Paket data": siswa menjadi router yang meneruskan potongan pesan ke tujuan. Setelah itu siswa membuka pengaturan HP untuk melihat alamat IP dan memeriksa sertifikat HTTPS sebuah situs.

**Merefleksi (10')** — "Mengapa HTTPS penting untuk situs pendaftaran pasien?"

**Asesmen:** kuis MPI (mengurutkan proses).

#### Pertemuan 3 — Ancaman dan Keamanan Jaringan
**TP:** LD.3

**Pemantik:** "Aman tidak membuka data pasien lewat Wi-Fi gratis di kafe?"

**Materi (acuan MPI)**
- Ancaman:
  - *malware*, *ransomware* (pernah menyerang rumah sakit di dunia)
  - *phishing*
  - penyadapan di Wi-Fi publik
  - *brute force*
  - serangan DDoS
- Perlindungan:
  - *firewall*, antivirus
  - enkripsi, VPN
  - pembaruan sistem
  - hak akses minimum
  - cadangan data (aturan 3-2-1: 3 salinan, 2 media berbeda, 1 di luar lokasi)
- Prinsip CIA: kerahasiaan, keutuhan, ketersediaan.

**Memahami (20')** — Siswa membaca studi kasus singkat serangan *ransomware* di layanan kesehatan di MPI.

**Mengaplikasi (40')** — Kelompok menyusun "SOP Keamanan Data" untuk klinik atau apotek: 8 aturan yang mudah dipatuhi petugas.

**Merefleksi (10')** — "Kebiasaan saya sendiri mana yang berisiko?"

**Asesmen:** SOP keamanan.

#### Pertemuan 4 — Keamanan Akun dan Verifikasi Konten + Sumatif Bab 1
**TP:** LD.4 (sumatif LD.1–LD.4)

**Pemantik:** "Pesan berantai 'obat herbal menyembuhkan semua penyakit', disebarkan atau tidak?"

**Materi (acuan MPI)**
- Kata sandi kuat: frasa panjang, berbeda untuk tiap akun, dan *password manager*.
- 2FA dan Google Security Checkup.
- Verifikasi konten:
  - cek sumber
  - cek tanggal
  - pencarian gambar terbalik
  - situs cek fakta
  - sumber kesehatan resmi (Kemenkes, BPOM)
- Hoaks kesehatan dan dampaknya.

**Mengaplikasi (35')** — Siswa memeriksa keamanan akun pribadi (tanpa menyebut kata sandi), lalu memverifikasi 3 klaim kesehatan yang beredar.

**Sumatif (35'):** tes tertulis 10 soal, ditambah praktik berupa rancangan jaringan klinik, SOP keamanan, dan laporan verifikasi 3 klaim.

### BAB 2 — DAMPAK SOSIAL INFORMATIKA

#### Pertemuan 5 — Transformasi Digital Layanan Kesehatan
**TP:** DS.1

**Pemantik:** "Dulu berobat butuh map kertas, sekarang cukup NIK. Apa yang berubah?"

**Materi (acuan MPI)**
- Sistem informasi kesehatan:
  - **Rekam Medis Elektronik** (wajib sesuai Permenkes No. 24 Tahun 2022)
  - SIMRS
  - SatuSehat
  - aplikasi Mobile JKN
  - e-resep
  - telefarmasi dan telemedisin
- Manfaat: cepat, terintegrasi, mengurangi kesalahan.
- Tantangan: kesenjangan digital, keamanan data, kesiapan SDM.
- Peran tenaga farmasi dan perawat dalam sistem digital.

**Memahami (20')** — Siswa menelusuri alur pasien digital di MPI (pendaftaran, pemeriksaan, e-resep, apotek).

**Mengaplikasi (40')** — Kelompok menganalisis 1 layanan digital kesehatan dengan tabel manfaat–tantangan–solusi.

**Merefleksi (10')** — "Keterampilan digital apa yang dibutuhkan saat saya bekerja nanti?"

**Asesmen:** tabel analisis.

#### Pertemuan 6 — Regulasi Digital: UU ITE dan UU PDP
**TP:** DS.2

**Pemantik:** "Bolehkah perawat memotret pasien lalu mengunggahnya ke media sosial?"

**Materi (acuan MPI)**
- UU ITE (UU No. 11/2008 dan perubahannya): penyebaran hoaks, pencemaran nama baik, dan akses ilegal.
- UU PDP (UU No. 27/2022):
  - data kesehatan = data pribadi spesifik
  - hak subjek data
  - kewajiban pengendali data
  - sanksi
- Kerahasiaan rekam medis dan kode etik profesi kesehatan.

**Memahami (20')** — Siswa mempelajari ringkasan pasal penting dalam bahasa sederhana di MPI.

**Mengaplikasi (40')** — Siswa menganalisis 4 kasus (boleh atau tidak, dasar hukum, akibat), lalu mempresentasikannya singkat.

**Merefleksi (10')** — "Aturan mana yang paling sering dilanggar tanpa disadari?"

**Asesmen:** lembar analisis kasus.

#### Pertemuan 7 — Jejak Digital dan Etika Profesional
**TP:** DS.3

**Pemantik:** "HRD rumah sakit memeriksa media sosial pelamar. Apa yang akan mereka temukan tentangmu?"

**Materi (acuan MPI)**
- Jejak digital aktif dan pasif. Jejak digital sulit dihapus.
- *Personal branding* positif untuk tenaga kesehatan.
- Etika komunikasi digital profesional: email, grup kerja, tidak membagikan informasi pasien.
- Kesehatan digital: kecanduan gawai, *cyberbullying*, keseimbangan hidup.

**Memahami (20')** — Siswa membaca kasus nyata (yang sudah diberitakan) tentang tenaga kesehatan yang viral karena unggahan tidak etis.

**Mengaplikasi (40')** — Siswa mengaudit jejak digital pribadi (mencari nama sendiri, memeriksa pengaturan privasi), lalu membuat rencana perbaikan.

**Merefleksi (10')** — "Citra digital seperti apa yang ingin saya bangun?"

**Asesmen:** rencana perbaikan jejak digital (formatif, tidak perlu dikumpulkan secara detail).

#### Pertemuan 8 — Kasus Terkini Informatika + Sumatif Bab 2
**TP:** DS.4 (sumatif DS.1–DS.4)

**Materi (acuan MPI):** cara mengkritisi kasus dengan pola "fakta → dampak (sosial, ekonomi, hukum, etika) → pihak terdampak → solusi". Contoh topik:
- kebocoran data
- KA di diagnosis
- penipuan daring
- disinformasi kesehatan

**Mengaplikasi (35')** — Kelompok mempresentasikan analisis 1 kasus terkini dari berita resmi selama 3 menit.

**Sumatif (35'):** tes tertulis 10 soal, ditambah analisis kasus dan presentasi sebagai praktik.

### BAB 3 — PRAKTIK LINTAS BIDANG

#### Pertemuan 9 — Menemukan Masalah dan Merumuskan Solusi
**TP:** PL.1

**Pemantik:** "Masalah apa di UKS, apotek, atau ruang praktik yang bisa dibantu teknologi?"

**Materi (acuan MPI)**
- Tahap *design thinking*: empati, definisi, ide, purwarupa, uji.
- Rumusan masalah: "Bagaimana kita bisa membantu [pengguna] untuk [tujuan] agar [manfaat]?"
- Contoh proyek:
  - situs edukasi kesehatan remaja
  - pencatat stok obat UKS (Forms + Sheets)
  - formulir skrining kesehatan siswa beserta dasbornya
  - kalender pengingat imunisasi
- Ingat: gunakan data fiktif atau anonim.

**Mengaplikasi (60')** — Kelompok 3–4 orang mewawancarai pengguna (teman sekelas atau guru; guru UKS bila diizinkan), merumuskan masalah, mengumpulkan ide, lalu memilih 1 solusi.

**Merefleksi (10')** — "Apakah solusi ini benar-benar dibutuhkan pengguna?"

**Asesmen:** lembar empati dan definisi.

#### Pertemuan 10 — Merancang Solusi
**TP:** PL.2

**Materi (acuan MPI)**
- Rancangan alur pengguna.
- Struktur data: tabel, kolom, tipe.
- Sketsa tampilan.
- Pembagian tugas tim dan papan Kanban.
- Pemilihan alat (semua dari HP): situs Canva untuk situs informasi; Google Forms + Sheets + grafik untuk pendataan dan dasbor.

**Mengaplikasi (60')** — Kelompok membuat dokumen rancangan berisi alur, tabel data, dan sketsa 3 layar, lalu membagi tugas.

**Merefleksi (10')** — Kelompok mengecek kelengkapan rancangan dengan daftar periksa.

**Asesmen:** dokumen rancangan (formatif).

#### Pertemuan 11 — Membangun Purwarupa
**TP:** PL.3

**Materi (acuan MPI):** tutorial singkat alat terpilih di HP (situs Canva, Forms + Sheets), prinsip tampilan ramah HP, dan aksesibilitas (huruf terbaca, kontras).

**Mengaplikasi (60')** — Kelompok membangun purwarupa dengan bimbingan guru per kelompok.

**Merefleksi (10')** — "Kendala apa yang muncul, dan siapa yang bisa membantu?"

**Asesmen:** observasi kemajuan.

#### Pertemuan 12 — Uji, Presentasi, dan Refleksi + Sumatif Bab 3
**TP:** PL.4 (sumatif PL.1–PL.4)

**Materi (acuan MPI):** uji kegunaan (pengguna diberi 3 tugas), cara memperbaiki berdasarkan masukan, dan struktur presentasi (masalah, solusi, demo, hasil uji, rencana).

**Mengaplikasi (40')** — Kelompok melakukan uji dengan 2 pengguna, melakukan perbaikan kilat, lalu presentasi 3 menit.

**Sumatif (30'):** tes tertulis 10 soal, ditambah produk dan presentasi sebagai praktik (rubrik di bawah).

> **Bila waktu semester terpotong ujian sekolah,** pembelajaran cukup sampai pertemuan 12. Pertemuan 13–16 di bawah adalah pemadatan atau pengayaan.

#### Pertemuan 13 — Menyempurnakan Produk
**TP:** PL.5

**Materi (acuan MPI):** iterasi produk berdasarkan umpan balik, dokumentasi (panduan singkat untuk pengguna), dan serah terima ke pengguna.

**Mengaplikasi (60')** — Kelompok memperbaiki produk dan membuat panduan pengguna 1 halaman.

**Merefleksi (10')** — "Apa yang berubah dari versi pertama?"

**Asesmen:** produk versi 2 (formatif).

#### Pertemuan 14 — Pameran Produk
**TP:** PL.6

**Materi (acuan MPI):** cara membuat poster produk dan *elevator pitch* (30 detik).

**Mengaplikasi (60')** — Pameran di dalam kelas: kelompok bergiliran berkeliling mencoba produk kelompok lain dan memberi penilaian.

**Merefleksi (10')** — Kelompok merefleksikan masukan dari pengunjung.

**Asesmen:** penilaian pengunjung (pengayaan nilai praktik).

#### Pertemuan 15 — Portofolio Digital
**TP:** PR.1

**Pemantik:** "Bagaimana membuktikan keterampilanmu kepada calon pemberi kerja?"

**Materi (acuan MPI)**
- Portofolio digital: kumpulan karya (proyek, sertifikat, PKL) dalam satu tautan, misalnya situs Canva atau LinkedIn (keduanya bisa dari HP).
- Memilih karya terbaik dan menulis deskripsi peran.
- Menjaga privasi: jangan mencantumkan data pasien atau data pribadi berlebihan.

**Mengaplikasi (60')** — Siswa membuat portofolio 1 halaman (Canva atau Google Docs, disimpan sebagai PDF) berisi proyek PL, pengalaman PKL, dan keterampilan.

**Merefleksi (10')** — "Karya mana yang paling menunjukkan kemampuan saya?"

**Asesmen:** tautan portofolio (formatif).

#### Pertemuan 16 — CV Digital dan Melamar Kerja secara Daring
**TP:** PR.2

**Materi (acuan MPI)**
- Struktur CV yang ringkas (ATS-*friendly*).
- Surat lamaran melalui email: subjek, isi, lampiran PDF, dan nama file yang rapi.
- Menghindari lowongan palsu: ciri penipuan, misalnya meminta biaya.
- Persiapan wawancara daring.

**Mengaplikasi (60')** — Siswa menyusun CV (Docs/Canva) dan draf email lamaran, lalu saling memeriksa berpasangan.

**Merefleksi (10')** — Siswa merefleksikan pembelajaran TI selama 3 tahun dan rencana setelah lulus.

**Asesmen:** CV dan email lamaran (formatif / pengayaan).

---

## 4. Asesmen

- **Awal:** kuis diagnostik di awal tiap bab.
- **Proses:** kuis MPI, lembar kasus, dan observasi kerja tim.
- **Akhir:** 3 sumatif lingkup materi (bab 1, 2, 3), masing-masing tes 40% + praktik 60%.

**Rubrik proyek Praktik Lintas Bidang (1–4)**

| Kriteria | 4 | 3 | 2 | 1 |
|---|---|---|---|---|
| Masalah & pengguna | Masalah nyata, berdasar wawancara | Nyata, data kurang | Kurang jelas | Tidak jelas |
| Rancangan | Alur, data, tampilan lengkap | Kurang 1 | Kurang 2 | Tidak ada |
| Produk | Berfungsi & mudah dipakai di HP | Berfungsi, kurang rapi | Sebagian berfungsi | Tidak berfungsi |
| Uji & perbaikan | Diuji pengguna & diperbaiki | Diuji, belum diperbaiki | Diuji sendiri | Tidak diuji |
| Etika data | Data fiktif/anonim, sumber dicantumkan | Sebagian | Kurang | Melanggar privasi |

**Tindak lanjut**
- Nilai < KKTP: remedial berupa perbaikan produk atau tes ulang pada TP yang belum tercapai.
- Pengayaan: menambah fitur, misalnya dasbor atau notifikasi.

## 5. Daftar Pustaka

- Keputusan Kepala BSKAP No. 046/H/KR/2025 (CP Informatika Fase F).
- Kemendikbudristek. (2021). *Buku Siswa Informatika SMA Kelas XI*.
- UU No. 11 Tahun 2008 jo. UU No. 1 Tahun 2024 (ITE); UU No. 27 Tahun 2022 (PDP); Permenkes No. 24 Tahun 2022 tentang Rekam Medis.
