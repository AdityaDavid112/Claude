# Modul Ajar & RPP — Koding dan Kecerdasan Artifisial (KKA)

## Identitas

| | |
|---|---|
| Satuan pendidikan | SMKS Sentosa |
| Kelas / Fase | X FAR, X KEP / Fase E |
| Semester | 2 (Genap) 2026/2027 |
| Alokasi waktu | 16 pertemuan × 2 JP (90 menit) |
| Bab | 1. Analisis Data (Basis Data) · 2. Literasi & Etika KA · 3. Pemanfaatan & Pengembangan KA |
| KKTP | 75 |

## 1. Identifikasi

**Peserta didik**
- Siswa Farmasi dan Keperawatan. Umumnya akrab dengan HP dan media sosial, tetapi belum terbiasa mengolah data secara terstruktur.
- Di semester 1 mereka sudah mempelajari berpikir komputasional, literasi digital, dan algoritma pemrograman dasar.
- Kebutuhan: contoh yang dekat dengan dunia kesehatan (data obat, data pasien, data kesehatan kelas), langkah praktik yang jelas, dan **semua dikerjakan dari HP** (sekolah tidak punya komputer).

**Materi**
- Fakta: istilah data, basis data, tabel, field, record, kunci primer, KA, model, prompt.
- Konsep: struktur basis data, relasi, cara mesin belajar dari data, KA generatif.
- Prosedur: membuat tabel, validasi, mengurutkan dan menyaring data, membuat query, melatih model sederhana, menyusun prompt.
- Metakognitif: menilai keandalan data dan keluaran KA, serta menggunakan KA secara jujur dan etis.

**Dimensi Profil Lulusan (DPL):** Penalaran Kritis, Kreativitas, Kolaborasi, Kewargaan (etika digital), dan Komunikasi.

## 2. Desain Pembelajaran

**Capaian Pembelajaran (Fase E, BSKAP 046/H/KR/2025) — elemen semester 2**
- **Analisis Data:** murid mampu memahami konsep dasar basis data dan menerapkan pengolahan data pada basis data.
- **Literasi dan Etika Kecerdasan Artifisial:** murid mampu memahami prinsip kerja teknologi KA secara tepat guna, termasuk cara KA mengenali pola citra dan suara, dampak dan etika KA, serta profesi di bidang KA.
- **Pemanfaatan dan Pengembangan Kecerdasan Artifisial:** murid mampu menerapkan rekayasa *prompt* pada KA generatif, mengevaluasi konten berbasis KA, dan memahami perancangan sistem KA melalui *design thinking*.

**Tujuan Pembelajaran (TP) semester 2**

| Kode | Tujuan Pembelajaran | Pertemuan |
|---|---|---|
| AD.1 | Menjelaskan perbedaan data dan informasi serta manfaat basis data dalam layanan kesehatan | 1 |
| AD.2 | Mengidentifikasi struktur tabel (entitas, field, record, tipe data, kunci primer) | 2 |
| AD.3 | Merancang tabel dan relasi sederhana dari sebuah kasus | 3 |
| AD.4 | Menginput data dengan aturan validasi agar data rapi dan benar | 4 |
| AD.5 | Mengolah data (urut, saring, hitung, query) untuk menjawab pertanyaan | 5 |
| AD.6 | Menyajikan data dan menarik kesimpulan dari hasil pengolahan | 6 |
| KA.1 | Menjelaskan pengertian KA dan contohnya di bidang kesehatan | 7 |
| KA.2 | Menjelaskan cara mesin belajar dari data (pelatihan, pola, model) | 8 |
| KA.3 | Melatih model pengenal citra/suara sederhana dan menguji akurasinya | 9 |
| KA.4 | Menganalisis isu etika KA (bias, privasi, deepfake, hak cipta) | 10 |
| KA.5 | Menjelaskan profesi bidang KA dan dampak KA pada dunia kerja kesehatan | 11 |
| PK.1 | Menjelaskan cara kerja, kelebihan, dan keterbatasan KA generatif | 12 |
| PK.2 | Menyusun *prompt* yang efektif dan memperbaikinya secara bertahap | 13 |
| PK.3 | Mengevaluasi keakuratan dan keandalan konten buatan KA | 14 |
| PK.4 | Merancang ide solusi berbasis KA dengan *design thinking* | 15 |
| PK.5 | Mempresentasikan purwarupa solusi KA dan merefleksikan dampaknya | 16 |

**Lintas disiplin:** Farmasi (stok dan data obat), Keperawatan (data tanda vital, catatan pasien), Matematika (statistika sederhana), Bahasa Indonesia (menulis prompt, presentasi).

**Praktik pedagogis**
- Bab 1: *Problem Based Learning* (kasus data apotek/klinik).
- Bab 2: inkuiri dan eksperimen (Teachable Machine).
- Bab 3: *Project Based Learning* dengan *design thinking*.

**Kemitraan (opsional):** guru produktif FAR/KEP memberi contoh kasus nyata. Contoh data selalu fiktif.

**Lingkungan belajar:** ruang kelas dengan HP siswa (berpasangan bila ada yang tidak membawa HP), kelompok 3–4 orang, dan kelas yang aman untuk bertanya.

**Pemanfaatan digital (semua lewat HP):** web pusat (MPI, tugas), aplikasi Google Sheets, Google Forms, Teachable Machine di peramban Chrome HP (teachablemachine.withgoogle.com), dan chatbot KA generatif yang diizinkan sekolah.

**Alat dan bahan:** HP siswa, HP guru + proyektor/TV bila ada, kartu kasus (cetak), contoh data **fiktif**.

---

## 3. Pengalaman Belajar per Pertemuan

> Kegiatan rutin Awal dan Penutup (10 + 10 menit) mengikuti [README](README.md#kegiatan-rutin-berlaku-di-semua-rpp). Bagian inti di bawah ini 70 menit.

### BAB 1 — ANALISIS DATA (BASIS DATA)

#### Pertemuan 1 — Data, Informasi, dan Basis Data
**TP:** AD.1

**Pemantik:** "Bagaimana apotek tahu obat apa yang hampir habis, padahal ada ratusan jenis obat?"

**Materi (acuan MPI)** — 9 layar materi
1. **Data** = fakta mentah yang belum diolah. Jenis: angka, teks, tanggal/waktu, gambar/suara.
2. **Informasi** = data yang sudah diolah dan bermakna. Ciri informasi yang baik: akurat, tepat waktu, relevan, lengkap.
3. **Pengolahan data:** input → proses → output → keputusan (contoh: suhu tubuh satu kelas).
4. **Basis data** = kumpulan data yang saling berhubungan, disimpan teratur (analogi kardus vs lemari arsip).
5. **Susunan data:** karakter → field → record → tabel → basis data.
6. Tantangan: mencari stok obat di catatan acak vs tabel urut A–Z.
7. Masalah tanpa basis data (data ganda, tidak konsisten, sulit dicari, mudah hilang) beserta solusinya; data bisa dipakai bersama.
8. **DBMS** dan **CRUD** (tambah, baca/cari, ubah, hapus). Contoh: spreadsheet, MySQL, PostgreSQL, Microsoft Access, SQLite di HP.
9. Basis data dalam perjalanan pasien puskesmas (pendaftaran → pemeriksaan → resep → apotek → laporan); data kesehatan dilindungi UU PDP.

**Memahami (25')** — Siswa membaca materi di MPI (guru menayangkan lewat proyektor dan membahas tiap layar). Tantangan mencari obat dikerjakan bersama.

**Cek pemahaman (5')** — 5 soal pilihan ganda di MPI, langsung ada pembahasan.

**Mengaplikasi (30')** — Berpasangan: (1) memilah 12 pernyataan "data" atau "informasi" di MPI; (2) menulis di buku tabel 3 tempat di sekitar mereka (tempat, data yang disimpan, informasi yang dihasilkan), lalu satu foto per pasangan dikirim ke Tugas.

**Merefleksi (10')** — Diskusi lisan berpasangan: "Data apa tentang diri saya yang tersimpan di basis data orang lain? Siapa yang boleh melihatnya?" 2–3 siswa berbagi. Siswa memilih tingkat paham di MPI.

**Asesmen**
- Awal: pemantik (dugaan siswa).
- Proses: 5 soal cek pemahaman, hasil pemilahan, foto tabel di buku.
- Akhir: tiket keluar di MPI (ketuk jawaban): mana informasi dari data "Suhu tubuh Rani 38,5 °C".

#### Pertemuan 2 — Struktur Tabel Basis Data
**TP:** AD.2

**Pemantik:** "Kalau kamu harus mencatat data 30 pasien, kolom apa saja yang kamu butuhkan?"

**Materi (acuan MPI)**
- **Entitas** = objek yang datanya disimpan (Pasien, Obat, Dokter).
- **Tabel** = tempat menyimpan satu entitas.
- **Field / atribut / kolom** = ciri entitas (nama_obat, harga, stok).
- **Record / baris** = satu data lengkap (satu obat).
- **Tipe data:** teks, angka bulat, angka desimal, tanggal, ya/tidak.
- **Kunci primer** (*primary key*) = field unik yang membedakan setiap record (kode_obat, no_rm). Tidak boleh kosong dan tidak boleh kembar.
- Aturan penamaan field: singkat, jelas, tanpa spasi (pakai garis bawah).

**Memahami (20')** — Siswa membedah tabel "Obat" di MPI dan menandai field, record, serta kunci primer.

**Mengaplikasi (40')** — Kelompok mendapat kasus (ditampilkan di MPI):
- FAR: daftar obat apotek
- KEP: daftar tanda vital pasien

Tiap kelompok menentukan entitas, menulis 5–7 field beserta tipe datanya, memilih kunci primer, lalu menulisnya di buku dan membuatnya di aplikasi Google Sheets (1 HP per kelompok) dengan 5 record **fiktif**.

**Merefleksi (10')** — "Mengapa nama pasien tidak cocok dijadikan kunci primer?"

**Asesmen**
- Proses: lembar rancangan tabel.
- Akhir: kuis MPI, 5 soal mencocokkan istilah.

#### Pertemuan 3 — Merancang Tabel dan Relasi
**TP:** AD.3

**Pemantik:** "Satu pasien bisa berobat berkali-kali. Apakah data pasien perlu ditulis ulang setiap kali berobat?"

**Materi (acuan MPI)**
- **Redundansi data** dan cara menghindarinya: memecah data ke beberapa tabel.
- **Relasi** = hubungan antartabel lewat **kunci tamu** (*foreign key*).
- Jenis relasi:
  - 1–1, contoh pasien – kartu BPJS
  - 1–banyak, contoh pasien – kunjungan
  - banyak–banyak, contoh resep – obat, yang memerlukan tabel penghubung
- **Diagram sederhana (ERD):** kotak = entitas, garis = relasi, dengan label 1/N.
- Contoh: Pasien(no_rm, nama, tgl_lahir) — 1:N — Kunjungan(id_kunjungan, no_rm, tanggal, keluhan).

**Memahami (20')** — Guru menunjukkan tabel yang kacau, berisi data pasien yang berulang di setiap kunjungan. Siswa menemukan masalahnya, lalu melihat versi yang dipecah menjadi 2 tabel di MPI.

**Mengaplikasi (40')** — Kelompok merancang 2–3 tabel beserta relasinya untuk kasus:
- FAR: transaksi penjualan obat
- KEP: jadwal jaga perawat

Hasilnya digambar sebagai ERD di kertas, lalu ditukar dengan kelompok sebelah untuk saling diperiksa.

**Merefleksi (10')** — Siswa menulis 1 kesalahan rancangan yang mereka temukan di kelompok lain dan cara memperbaikinya.

**Asesmen**
- Proses: ERD kelompok (rubrik: entitas tepat, kunci tepat, relasi tepat).
- Akhir: kuis MPI.

#### Pertemuan 4 — Input dan Validasi Data
**TP:** AD.4

**Pemantik:** "Ada yang menulis umur pasien '17 tahun', ada yang '17', ada yang 'tujuh belas'. Apa masalahnya?"

**Materi (acuan MPI)**
- Prinsip "*garbage in, garbage out*": data yang salah menghasilkan informasi yang salah.
- **Validasi data:** membatasi isian agar sesuai aturan. Contohnya:
  - angka 0–200
  - tanggal
  - daftar pilihan (dropdown)
  - teks wajib diisi
- Praktik di Spreadsheet: *Data → Validasi data* untuk dropdown, rentang angka, dan tanggal.
- **Formulir** (Google Forms) sebagai pintu masuk data. Hasil isian otomatis tersusun rapi di Sheets.
- Menjaga data pribadi: hanya kumpulkan data yang diperlukan (prinsip UU PDP).

**Memahami (15')** — Siswa menonton demo di MPI: membuat dropdown "Bentuk sediaan" (tablet, sirup, salep) dan membatasi "stok" ≥ 0.

**Mengaplikasi (45')** — Berpasangan, siswa menambahkan 2 aturan validasi (dropdown dan angka ≥ 0) ke tabel dari pertemuan 2. Lalu mereka membuat Google Form kecil (3–5 pertanyaan) dengan jenis isian yang tepat, misalnya kebiasaan minum air putih **tanpa nama**, dan mengirim tautannya ke pasangan lain untuk dicoba. Siswa yang belum punya akun Google bergabung dengan teman yang punya.

**Merefleksi (10')** — "Isian mana di form saya yang masih bisa diisi salah?"

**Asesmen**
- Proses: tangkapan layar validasi dan tautan form.
- Akhir: kuis MPI.

#### Pertemuan 5 — Mengolah Data: Urut, Saring, Hitung, Query
**TP:** AD.5

**Pemantik:** "Dari 200 data penjualan, obat apa yang paling laku bulan ini?"

**Materi (acuan MPI)**
- **Mengurutkan** (*sort*) A–Z dan terbesar–terkecil.
- **Menyaring** (*filter*) data berdasarkan syarat.
- **Fungsi ringkasan:** `COUNT`, `COUNTIF`, `SUM`, `SUMIF`, `AVERAGE`, `MAX`, `MIN`.
- **Query:** pertanyaan ke basis data. Di Google Sheets: `=QUERY(A1:E200; "select B, sum(D) group by B order by sum(D) desc")`.
- Pengenalan bahasa SQL: `SELECT kolom FROM tabel WHERE syarat ORDER BY kolom`.
- Membaca hasil: jawab pertanyaan, jangan hanya menampilkan angka.

**Memahami (20')** — Siswa membuka salinan data penjualan obat fiktif (tautan Google Sheets dari guru, ±50 baris), lalu mengikuti langkah di MPI: sort → filter → COUNTIF. Untuk QUERY, siswa cukup menyalin rumus contoh dari MPI dan mengubah sedikit.

**Mengaplikasi (40')** — Berpasangan, siswa menjawab 3–5 pertanyaan kasus dengan pengolahan data. Contoh pertanyaan:
- Berapa transaksi sirup?
- Obat apa yang stoknya di bawah 20?
- Berapa rata-rata tekanan darah pasien laki-laki?

**Merefleksi (10')** — "Fungsi apa yang paling memudahkan? Kapan saya memakai filter dan kapan memakai query?"

**Asesmen**
- Proses: jawaban 5 pertanyaan beserta rumus yang dipakai.
- Akhir: kuis MPI.

#### Pertemuan 6 — Menyajikan Data dan Menarik Kesimpulan + Sumatif Bab 1
**TP:** AD.6 (dan sumatif AD.1–AD.6)

**Pemantik:** "Grafik apa yang tepat untuk menunjukkan obat terlaris?"

**Materi (acuan MPI)**
- Jenis grafik dan kegunaannya:
  - batang untuk membandingkan
  - garis untuk perubahan waktu
  - lingkaran untuk proporsi (sedikit kategori)
- **Tabel pivot** untuk meringkas data per kategori.
- Kesimpulan yang baik: berdasarkan data, menyebut angka, dan tidak berlebihan.
- Contoh kesimpulan: "Penjualan obat batuk naik 40% pada bulan hujan."

**Memahami (15')** — Siswa membuat grafik (dan pivot bila sempat) dari data pertemuan 5 mengikuti MPI.

**Mengaplikasi (25')** — Siswa membuat 1 grafik dan menulis 2 kalimat kesimpulan.

**Sumatif Bab 1 (30')** — Tes tertulis (40%) dan tugas praktik (60%):
- **Tes tertulis:** 10 soal di menu Ujian.
- **Praktik:** mini proyek berpasangan "Basis Data Stok Obat / Data Kesehatan Kelas" di Google Sheets, dikumpulkan paling lambat sebelum pertemuan 7. Isinya:
  - tabel berkunci primer
  - validasi
  - 3 hasil olahan (rumus/query)
  - 1 grafik dan kesimpulan

**Asesmen:** rubrik mini proyek (lihat bagian 4).

### BAB 2 — LITERASI DAN ETIKA KECERDASAN ARTIFISIAL

#### Pertemuan 7 — Mengenal Kecerdasan Artifisial
**TP:** KA.1

**Pemantik:** "Apakah kalkulator itu cerdas? Bagaimana dengan Google Maps?"

**Materi (acuan MPI)**
- **KA** = cabang ilmu komputer yang membuat mesin mampu melakukan tugas yang biasanya butuh kecerdasan manusia, seperti mengenali, memahami bahasa, memutuskan, dan memprediksi.
- Perbedaan program biasa dan KA:
  - program biasa mengikuti aturan yang ditulis manusia
  - KA belajar pola dari data
- Contoh KA sehari-hari: rekomendasi video, *face unlock*, terjemahan, asisten suara.
- KA di kesehatan:
  - membaca hasil rontgen
  - deteksi interaksi obat
  - chatbot informasi kesehatan
  - prediksi stok obat
  - pemantauan pasien
- KA *sempit* (satu tugas) dibandingkan dengan gagasan KA *umum*.

**Memahami (20')** — Siswa membuka MPI, lalu mengikuti kuis "KA atau bukan?" berisi 10 alat. Setiap jawaban dibahas alasannya.

**Mengaplikasi (40')** — Kelompok membuat peta pikiran "KA di dunia Farmasi/Keperawatan": 3 contoh, manfaat, dan risikonya. Peta dipresentasikan 2 menit per kelompok.

**Merefleksi (10')** — "Pekerjaan apa di bidang saya yang sebaiknya tetap dilakukan manusia? Mengapa?"

**Asesmen**
- Proses: peta pikiran.
- Akhir: kuis MPI.

#### Pertemuan 8 — Bagaimana Mesin Belajar?
**TP:** KA.2

**Pemantik:** "Bagaimana kamu dulu belajar membedakan kucing dan anjing?"

**Materi (acuan MPI)**
- *Machine learning*: mesin belajar dari **contoh data**, bukan dari aturan.
- Alurnya: **data latih → pelatihan → model → prediksi → evaluasi**.
- **Label:** jawaban benar pada data latih (misalnya "tablet", "kapsul").
- *Supervised learning* (dengan label) dibandingkan *unsupervised* (mengelompokkan tanpa label).
- Kualitas model bergantung pada data: jumlah, keragaman, dan kebenaran label.
- **Akurasi** = persentase tebakan benar.

**Memahami (20')** — Aktivitas *unplugged* "Mesin Penebak". Guru menampilkan 10 gambar berlabel di MPI sebagai data latih, lalu siswa menebak label 5 gambar baru. Setelah itu dibahas aturan atau pola yang mereka temukan.

**Mengaplikasi (40')** — Kelompok merancang data latih untuk masalah "mengenali bentuk sediaan obat". Mereka menentukan kelas, jumlah contoh, dan variasi (cahaya, sudut), lalu menulis potensi kesalahan model.

**Merefleksi (10')** — "Apa yang terjadi kalau data latih hanya berisi tablet putih?"

**Asesmen**
- Proses: rancangan data latih.
- Akhir: kuis MPI (urutkan alur machine learning).

#### Pertemuan 9 — KA Mengenali Citra dan Suara (Teachable Machine)
**TP:** KA.3

**Pemantik:** "Bisakah kita membuat KA sendiri dalam 30 menit?"

**Materi (acuan MPI)**
- **Pengenalan citra:** gambar dipecah menjadi piksel, lalu model menemukan pola warna dan bentuk.
- **Pengenalan suara:** suara diubah menjadi pola frekuensi.
- Langkah di Teachable Machine:
  1. Buat kelas.
  2. Ambil contoh (kamera HP/unggah foto).
  3. Latih (*train*).
  4. Uji (*preview*).
- **Uji model** dengan data baru, lalu catat benar/salah dan hitung akurasi.
- **Bias data:** model gagal jika data latih tidak beragam.

**Memahami (15')** — Guru mendemokan dari HP guru sebuah model sederhana "pakai masker vs tanpa masker".

**Mengaplikasi (45')** — Kelompok memakai 1 HP yang paling lancar untuk membuat model 2 kelas dari benda di kelas, misalnya botol vs kotak pensil, dengan ±20 foto per kelas. Model diuji 10 kali dan akurasinya dicatat. Lalu foto latih ditambah (sudut dan cahaya berbeda) dan model diuji lagi.

**Rencana cadangan:** bila Teachable Machine tidak berjalan di HP siswa, guru melatih model dari HP guru di depan kelas, lalu siswa bergiliran mengujinya dan tiap kelompok mencatat hasilnya.

**Merefleksi (10')** — "Mengapa akurasi berubah setelah data latih ditambah?"

**Asesmen**
- Proses: lembar uji (tabel 10 percobaan dan akurasi sebelum/sesudah).
- Akhir: tangkapan layar model.

#### Pertemuan 10 — Etika Kecerdasan Artifisial
**TP:** KA.4

**Pemantik:** Video atau foto *deepfake* tokoh (contoh aman yang sudah diberitakan media resmi). "Asli atau palsu?"

**Materi (acuan MPI)**
- **Bias:** KA bisa tidak adil bila datanya tidak seimbang.
- **Privasi:** data kesehatan termasuk data pribadi spesifik (UU PDP No. 27/2022). Jangan memasukkan data pasien ke aplikasi KA umum.
- **Deepfake dan hoaks:** cara mengenalinya dan langkah verifikasi.
- **Hak cipta:** karya buatan KA dan kejujuran akademik.
- **Tanggung jawab:** keputusan klinis tetap pada tenaga kesehatan, bukan KA.
- Prinsip KA yang bertanggung jawab: adil, transparan, aman, menjaga privasi, dan akuntabel.

**Memahami (20')** — Siswa membaca 4 kartu kasus etika di MPI.

**Mengaplikasi (40')** — Diskusi kelompok dengan teknik "Setuju–Tidak Setuju". Contoh kasus:
- Perawat memasukkan foto luka pasien ke aplikasi KA gratis.
- Siswa menyalin jawaban KA untuk tugas.

Tiap kelompok menulis keputusan beserta alasannya berdasarkan prinsip etika.

**Merefleksi (10')** — Siswa menulis 1 janji pribadi penggunaan KA yang etis.

**Asesmen**
- Proses: argumen kelompok (rubrik penalaran).
- Akhir: kuis MPI.

#### Pertemuan 11 — Profesi Bidang KA dan Dampaknya + Sumatif Bab 2
**TP:** KA.5 (dan sumatif KA.1–KA.5)

**Pemantik:** "Lima tahun lagi, apakah apoteker dan perawat masih dibutuhkan?"

**Materi (acuan MPI)**
- Profesi bidang KA:
  - *data scientist*, *data annotator* (pelabel data)
  - *machine learning engineer*, *prompt engineer*
  - *AI ethicist*
  - spesialis informatika kesehatan
- Dampak KA pada dunia kerja: pekerjaan berubah, bukan sekadar hilang. Keterampilan baru yang dibutuhkan: literasi data dan kemampuan memeriksa keluaran KA.
- Contoh peran baru di farmasi dan keperawatan: farmasi klinis berbasis data, perawat informatika.

**Memahami (15')** — Siswa membaca 4 profil profesi di MPI.

**Mengaplikasi (25')** — Siswa membuat kartu "Aku 5 tahun lagi": profesi impian, cara KA membantu, dan keterampilan yang perlu dipelajari.

**Sumatif Bab 2 (30')**
- **Tes tertulis:** 10 soal.
- **Praktik:** laporan model Teachable Machine (pertemuan 9) ditambah analisis 1 kasus etika.

**Asesmen:** rubrik laporan (bagian 4).

### BAB 3 — PEMANFAATAN DAN PENGEMBANGAN KECERDASAN ARTIFISIAL

#### Pertemuan 12 — KA Generatif: Cara Kerja dan Batasannya
**TP:** PK.1

**Pemantik:** "Bagaimana chatbot bisa menjawab hampir semua pertanyaan? Apakah selalu benar?"

**Materi (acuan MPI)**
- **KA generatif** = KA yang menghasilkan konten baru: teks, gambar, suara, video.
- **Model bahasa besar** (LLM) dilatih dengan teks yang sangat banyak, lalu memprediksi kata berikutnya yang paling mungkin.
- Kelebihan: cepat, membantu meringkas, menjelaskan, dan memberi ide.
- Keterbatasan:
  - **halusinasi** (jawaban meyakinkan tetapi salah)
  - pengetahuan terbatas waktu
  - bias
  - tidak memahami seperti manusia
- Aturan pakai di sekolah: KA sebagai **asisten belajar**, bukan pengganti berpikir. Cantumkan bila memakai KA.

**Memahami (20')** — Permainan "Tebak kata berikutnya" untuk memahami prediksi kata.

**Mengaplikasi (40')** — Berpasangan, siswa mengajukan 3 pertanyaan seputar obat atau kesehatan ke chatbot. Jawabannya dibandingkan dengan sumber tepercaya (buku, situs Kemenkes/BPOM), lalu siswa menandai bagian yang benar, kurang tepat, atau salah.

**Merefleksi (10')** — "Kapan saya boleh percaya pada jawaban KA?"

**Asesmen**
- Proses: tabel perbandingan.
- Akhir: kuis MPI.

#### Pertemuan 13 — Rekayasa Prompt
**TP:** PK.2

**Pemantik:** Tampilkan jawaban dari prompt "jelaskan obat" dan dari prompt yang lengkap. "Mengapa hasilnya berbeda?"

**Materi (acuan MPI)**
- *Prompt* = perintah atau pertanyaan untuk KA.
- Unsur prompt yang baik:
  - **Peran:** "Kamu adalah guru farmasi…"
  - **Tugas:** "Jelaskan…"
  - **Konteks:** "untuk siswa SMK kelas X…"
  - **Format:** "dalam 5 poin, tabel…"
  - **Batasan:** "maksimal 100 kata, bahasa sederhana"
- Teknik:
  - beri contoh (*few-shot*)
  - minta langkah demi langkah
  - minta sumber
  - **iterasi**: perbaiki prompt berdasarkan hasil
- Larangan: data pribadi atau data pasien, serta permintaan yang melanggar aturan.

**Memahami (15')** — Siswa mempelajari contoh prompt buruk dan prompt baik di MPI.

**Mengaplikasi (45')** — Tantangan prompt: membuat leaflet edukasi kesehatan untuk remaja (cuci tangan, minum obat sesuai aturan, dan sebagainya). Siswa menulis versi 1, versi 2, dan versi 3 prompt, lalu mencatat perbaikan di setiap versi.

**Merefleksi (10')** — "Unsur prompt mana yang paling memengaruhi hasil?"

**Asesmen**
- Proses: lembar iterasi prompt (rubrik: unsur lengkap, ada perbaikan).
- Akhir: kuis MPI.

#### Pertemuan 14 — Mengevaluasi Konten Buatan KA
**TP:** PK.3

**Pemantik:** "Gambar ini buatan KA atau foto asli?"

**Materi (acuan MPI)**
- Ciri konten buatan KA:
  - teks: terlalu umum, sumber fiktif
  - gambar: jari, tulisan, atau bayangan yang aneh
- Langkah cek fakta **SIFT**:
  1. **S**top: berhenti dulu.
  2. **I**nvestigasi sumbernya.
  3. **F**ind: cari liputan lain.
  4. **T**race: telusuri asal klaim.
- Sumber tepercaya kesehatan: Kemenkes, BPOM, WHO, jurnal.
- Daftar periksa evaluasi: akurat, lengkap, terbaru, tidak bias, aman diterapkan.
- Kejujuran: cara mencantumkan penggunaan KA dalam tugas.

**Memahami (20')** — Siswa mengerjakan latihan "asli atau buatan KA" di MPI (teks dan gambar).

**Mengaplikasi (40')** — Siswa mengevaluasi leaflet dari pertemuan 13 memakai daftar periksa, memperbaiki minimal 2 kesalahan atau kekurangan, lalu menulis sumber pembanding.

**Merefleksi (10')** — "Kesalahan KA apa yang paling berbahaya di bidang kesehatan?"

**Asesmen**
- Proses: leaflet versi akhir dan daftar periksa.
- Akhir: kuis MPI.

#### Pertemuan 15 — Merancang Solusi KA dengan Design Thinking
**TP:** PK.4

**Pemantik:** "Masalah apa di apotek, klinik, atau sekolah yang bisa dibantu KA?"

**Materi (acuan MPI)**
- *Design thinking* terdiri dari 5 tahap:
  1. **Empati:** pahami pengguna.
  2. **Definisi:** rumuskan masalah.
  3. **Ide:** cari banyak solusi.
  4. **Purwarupa:** buat contoh sederhana.
  5. **Uji:** minta masukan.
- Komponen sistem KA: data masukan → model → keluaran → pengguna, ditambah risiko dan etika.
- Contoh ide:
  - pengingat minum obat
  - pengenal kemasan obat
  - chatbot edukasi gizi remaja
  - prediksi stok UKS

**Memahami (15')** — Siswa mempelajari studi kasus singkat penerapan *design thinking* di MPI.

**Mengaplikasi (45')** — Kelompok menjalankan tahap empati (wawancara singkat dengan teman atau guru), definisi ("Bagaimana kita bisa…?"), dan ide. Mereka memilih 1 ide, lalu membuat purwarupa sederhana di kertas: sketsa layar dan alur kerja (boleh ditambah contoh prompt).

**Merefleksi (10')** — "Data apa yang dibutuhkan solusi kami? Apakah ada risiko privasi?"

**Asesmen**
- Proses: lembar kerja design thinking.

#### Pertemuan 16 — Presentasi Purwarupa + Sumatif Bab 3
**TP:** PK.5 (dan sumatif PK.1–PK.5)

**Pemantik:** "Apa yang membuat sebuah solusi teknologi benar-benar dipakai orang?"

**Materi (acuan MPI)**
- Cara presentasi solusi: masalah → pengguna → solusi → cara kerja KA → uji → risiko dan etika.
- Memberi umpan balik yang membangun dengan pola "suka – saran – pertanyaan".

**Mengaplikasi (40')** — Tiap kelompok presentasi 4 menit, lalu tanya jawab. Kelompok lain mengisi lembar umpan balik.

**Sumatif Bab 3 (30')**
- **Tes tertulis:** 10 soal.
- **Praktik:** produk purwarupa dan presentasi.

**Merefleksi** — Siswa merefleksikan pembelajaran KKA satu semester: hal yang paling bermanfaat dan rencana belajar selanjutnya.

---

## 4. Asesmen

**Asesmen awal (diagnostik):** kuis 5 soal di awal tiap bab, untuk melihat pengetahuan awal.

**Asesmen proses (formatif):** kuis MPI, lembar kerja, dan observasi diskusi. Tidak masuk rapor, dipakai untuk umpan balik dan pemberian box.

**Asesmen akhir (sumatif lingkup materi):** nilai per bab = **tes tertulis 40% + praktik/produk 60%**.

**Rubrik praktik (skor 1–4 per kriteria; nilai = total ÷ maksimum × 100)**

| Kriteria | 4 | 3 | 2 | 1 |
|---|---|---|---|---|
| Ketepatan konsep | Semua tepat | Sebagian besar tepat | Sebagian tepat | Banyak keliru |
| Kelengkapan produk | Semua komponen ada | Kurang 1 | Kurang 2 | Kurang >2 |
| Penalaran/kesimpulan | Berdasar data, jelas | Berdasar data, kurang jelas | Kurang berdasar data | Tidak ada |
| Etika & kejujuran | Data fiktif/anonim, KA dicantumkan | Sebagian | Kurang | Melanggar |
| Kerja sama/komunikasi | Aktif & jelas | Cukup | Kurang | Pasif |

**Tindak lanjut**
- Nilai < KKTP 75: remedial berupa perbaikan produk atau tes ulang pada TP yang belum tercapai.
- Nilai ≥ 90: pengayaan berupa tantangan tambahan, misalnya query SQL di sqliteonline.com (lewat peramban HP) atau model 4 kelas.

## 5. Daftar Pustaka

- Keputusan Kepala BSKAP No. 046/H/KR/2025 tentang Capaian Pembelajaran pada PAUD, Jenjang Pendidikan Dasar, dan Jenjang Pendidikan Menengah.
- Kemendikdasmen. (2025). *Panduan Mata Pelajaran Koding dan Kecerdasan Artifisial* (revisi 3, September 2025).
- Undang-Undang No. 27 Tahun 2022 tentang Pelindungan Data Pribadi.
- Google. *Teachable Machine*. teachablemachine.withgoogle.com.
