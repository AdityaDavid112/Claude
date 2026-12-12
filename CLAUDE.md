# Catatan Proyek: Web Pusat Pengajaran (SMKS Sentosa)

Pemilik repo ini seorang guru di SMKS Sentosa. Komunikasi selalu dalam **Bahasa Indonesia**, dengan bahasa sederhana dan langkah yang bisa diikuti dari HP.

## Kelas dan mapel (semester mendatang)

| Kelas | Mapel |
|---|---|
| X KEP, X FAR | KKA (Koding dan Kecerdasan Artifisial), Fase E |
| X PPLG | PPLG |
| XI FAR, XI KEP | Informatika / Teknologi Informatika (TI) |
| XII FAR, XII KEP | Informatika / Teknologi Informatika (TI) |

Total sekitar 250 siswa (±36 per kelas). KEP = Keperawatan, FAR = Farmasi, PPLG = Pengembangan Perangkat Lunak dan Gim.

## Tujuan: satu web pusat pengajaran

Satu web untuk **guru dan siswa** (tampilan menyesuaikan setelah login).

- **Guru:** dashboard, kelas & siswa, absensi, jurnal mengajar, MPI (Media Pembelajaran Interaktif), penilaian (formatif/sumatif, bobot, KKTP), ujian, remedial & pengayaan, project, rekap & ekspor (Excel/PDF, format e-Rapor).
- **Siswa:** beranda, MPI, tugas & project, ujian, nilai saya, kehadiran saya. Siswa hanya melihat data kelasnya sendiri.
- Alur terhubung: ujian → nilai otomatis → siswa < KKTP masuk remedial → nilai remedial masuk rekap.
- **Harus gratis.** Utamakan tampilan HP (absensi diisi dari HP di kelas).
- Data siswa adalah data pribadi (UU PDP): wajib login, jangan terbuka publik, ada backup.

**Status:** tahap gambaran umum selesai. **Teknologi diputuskan: Supabase (paket Free)** untuk database, login, dan file kecil. Rencana hosting halaman: GitHub Pages (sudah familiar, gratis).
- Siswa umumnya tidak punya email: login siswa memakai NIS + kata sandi, akun dibuat massal oleh guru.
- Keamanan data memakai Row Level Security (RLS): siswa hanya bisa membaca datanya sendiri.
- Kunci `service_role` Supabase **tidak boleh** masuk repo atau chat; yang boleh dipakai di halaman web hanya URL proyek dan kunci publik (anon/publishable).
- Proyek Supabase Free tertidur setelah 7 hari tidak dipakai (misalnya saat libur), dan bisa diaktifkan lagi dari dashboard.

Prinsip: **integrasikan aplikasi yang sudah ada**, jangan bangun ulang dari nol. File besar MPI (video/PPT) disimpan lewat tautan YouTube/Drive.

## Aplikasi yang sudah ada

Semua memakai GitHub Pages + Apps Script + Google Sheets, dengan Mode Guru berkunci. Kunci guru ada di Apps Script (`Kunci.gs`), **jangan pernah** dimasukkan ke repo.

| Repo | Isi |
|---|---|
| `SMKS-Sentosa/MPI-KKA` | MPI Berpikir Komputasional KKA kelas X, 9 level, PBL, KKTP ≥ 61, PWA offline |
| `SMKS-Sentosa/MPI-MATEMATIKA`, `SISTEM-PERTIDAKSAMAAAN-LINIER-DUA-VARIABEL` | MPI Matematika / SPtLDV kelas X Fase E |
| `SMKS-Sentosa/MPI-BAHASA-INDONESIA` | MPI Bahasa Indonesia |
| `SMKS-Sentosa/PROJECT-PPLG` | Ujian Sumatif HTML X PPLG: 32 indikator dinilai otomatis, nilai disembunyikan dari siswa (`tampilkanNilai: false`), Mode Guru `guru.html`, KKM 75 |
| `AdityaDavid112/REMEDIAL` | Remedial PSAS online: deteksi pindah tab (jumlah peringatan), rekap per kelas di Sheet "Rekap Remedial PSAS" (kolom: No, Nama, Waktu pengerjaan, Nilai asli, Status, Jumlah peringatan) |
| `AdityaDavid112/Ulangan-Harian-*` | Ulangan harian online |
| `SMKS-Sentosa/PRESENTASI-SMKS-SENTOSA`, folder `presentasi/` di repo ini | Presentasi sekolah (litnum, TKA, bahan ajar) |

Database MPI bersama (Apps Script) sudah mengenali MPI: Matematika, Bahasa Indonesia, KKA, PPLG, dan Ujian HTML.

## Penilaian (yang sudah dipakai)

- Struktur: 6 elemen, 18 TP per mapel. Nilai akhir TP = **Tes Tertulis 40% + Praktik/Produk 60%**, lalu ada kolom remedial.
- Rekap per semester: nilai rapor, jumlah TP tercapai, draf deskripsi rapor otomatis ("Menunjukkan penguasaan yang baik dalam … Perlu bantuan dalam …").
- Remedial: guru mengubah nilai remedial sendiri, sistem cukup mencatat nilai asli.
- Ada 36 modul ajar. Literasi sudah ada di semua modul, numerasi belum merata (rencana: tanda [L]/[N]).

## Artifact terkait (claude.ai)

Nilai Rapor per kelas (KKA X FAR/KEP, TI XI FAR/KEP, TI XII FAR/KEP), Rekap Nilai Sumatif Akhir XI/XII, Rekap Ujian HTML X PPLG, Kunci Jawaban Sumatif (KKA X, TI XI, TI XII), KKTP KKA X, Gambaran web remedial.

## Kebiasaan kerja

- **Bahas fitur dulu, jangan langsung membuat.** Setiap tahap: diskusikan rincian fitur dengan guru → tunggu perintah "buat" → baru menulis kode.
- Setelah mengubah Apps Script, guru harus: Simpan → jalankan fungsi bila perlu → **Terapkan → Kelola deployment → Edit → Versi baru → Terapkan**.
- Uji perubahan dengan tiruan server sebelum meminta guru memasang.
- Jangan tampilkan nilai atau kunci jawaban ke siswa kecuali diminta.

## Hemat usage (wajib diikuti)

- Jawaban singkat dan langsung. Tanpa pengulangan atau ringkasan panjang.
- Jangan baca ulang sesi lama atau file yang tidak perlu. Konteks proyek ada di file ini.
- Kerjakan satu tahap per sesi. Perbarui bagian **Progres** di bawah setiap akhir tahap.
- Uji secara terarah (bagian yang berubah saja). Jangan memakai subagent kecuali diminta.
- Beri tahu guru untuk **membuka sesi baru** saat: satu tahap selesai, berpindah ke fitur lain, atau percakapan sudah panjang. Sebelumnya, perbarui Progres dan push.

## Keputusan fitur Tahap 1 (SELESAI dibahas, belum dibuat)

- Repo ini **publik**: jangan pernah memasukkan nama/NIS/sandi siswa ke repo. Data siswa hanya masuk Supabase.
- Guru pengguna hanya satu (pemilik repo).
- Daftar siswa dari 7 file "Nilai Rapor" 2026/2027 smt 1 (dikirim guru di chat, bukan di repo): X FAR 20, X KEP 30, X PPLG 8, XI FAR 11, XI KEP 25 (2 tanpa NIS), XII FAR 27, XII KEP 15 = 136 siswa.
- 2 siswa X FAR juga anggota X PPLG (satu akun, dua kelas → perlu tabel anggota kelas).
- Login siswa: **ketik nama lengkap** (kolom otomatis huruf KAPITAL, tidak ada daftar nama terbuka) + sandi huruf-angka acak (dibuatkan per siswa, dibagikan lewat Excel/kertas).
- Mapel: X FAR/KEP = Koding dan Kecerdasan Artifisial; X PPLG = produktif (Pemrograman Berorientasi Objek, Perkembangan Dunia Kerja PPLG, Proses Bisnis PPLG); XI & XII = Teknologi Informatika.
- X PPLG: 3 mapel terpisah (nilai per mapel), **absensi digabung** (satu per pertemuan).
- Absensi: status H/S/I/A (Dispen dicatat sebagai Izin). 1 pertemuan = 1 absen. Nilai kehadiran = (H + ½(S+I)) ÷ jumlah pertemuan × 100.
- Absensi hanya diisi guru, tampilan **ceklis per siswa** tiap pertemuan: centang = hadir (ada "Centang semua"); yang tidak dicentang pilih S/I/A.
- Hari libur: jadwal mengajar per kelas; tombol "Tidak ada pembelajaran" + alasan (libur nasional, kegiatan sekolah, guru berhalangan, lainnya); libur semua kelas sekaligus (satu tanggal/rentang). Tanggal libur/kosong tidak dihitung pertemuan.
- Mulai kosong di semester 2 (data nilai/kehadiran smt 1 tidak diimpor).
- Di file: kehadiran = 20% nilai rapor (kelas selain PPLG: PSAS 50, UH 30, Kehadiran 20); Sakit/Izin/Dispen dihitung ½ hadir.

## Progres

**Rencana kerja:** bahas fitur semua tahap dulu → simpan keputusan di file ini → baru dibuat sekaligus di akhir setelah guru bilang "buat".

- [x] Gambaran umum dan keputusan teknologi (Supabase + GitHub Pages)
- [ ] Tahap 1 — DRAF kode sudah ada (dibuat sebelum fitur dibahas; perlu dibahas dulu, lalu disesuaikan): login guru/siswa, kelas & siswa (impor Excel), absensi, rekap bulanan, dashboard, cadangan Excel
  - Folder `pusat/`: `index.html`, `app.js` (SPA, rute `#hal?param`), `style.css`, `config.js` (URL + kunci publik), `supabase/schema.sql`, `PANDUAN.md`
  - Tabel: `kelas`, `profil` (peran guru/siswa, nis, kelas_id), `absensi` (unik siswa_id+tanggal, status H/S/I/A). RPC: `simpan_siswa`, `atur_sandi_siswa`, `hapus_siswa`; `jadikan_guru` hanya dari SQL Editor
  - Login siswa = email bayangan `nis@siswa.smkssentosa.local` (sama di `app.js` dan `email_siswa()`)
  - [ ] Guru memasang mengikuti `pusat/PANDUAN.md` lalu uji login asli
- [ ] Tahap 2: **rencana sistem & tampilan** (guru punya ide — dengarkan dulu, jangan langsung mengusulkan/membuat)
- [ ] Tahap berikutnya: penilaian & rekap, Nilai Saya
- [ ] Tahap 3: ujian, remedial otomatis, MPI
- [ ] Tahap 4: project, jurnal mengajar, deskripsi rapor

Materi ajar:
- [x] Draf CP-TP-ATP KKA X semester 2 (`materi/kka-x/cp-tp-atp-semester-2.md`), TP 10–18
- [x] Modul ajar KKA X semester 2 TP 10–18 (`materi/kka-x/modul-ajar/`, 9 file Word, format template sekolah). Penyusun: ADITYA DAVID HERMAWAN, S.Tr.I.Kom (NUPTK dikosongkan). 2 JP/minggu; TP 3 JP dibagi 2+1 / 1+2 JP. Semester 1 tidak perlu dibuat.
  - Semua di HP (tanpa komputer): Python di Pydroid 3/editor daring (templat isian), Google Sheets, Teachable Machine. Data fiktif konteks kesehatan/farmasi.
  - Dibuat ulang dengan `materi/kka-x/alat/susun_modul.py` (isi di `isi_modul_ap/ad/ppka.py`; cetakan gaya = modul X PPLG, lihat docstring).
  - [ ] Guru mengecek isi (terutama teks CP resmi dan fakta kesehatan), lalu mengisi tautan MPI
- [ ] **Revisi modul + MPI per pertemuan KKA X smt 2** (keputusan SELESAI dibahas, tunggu perintah "buat"):
  - 16 pertemuan × 2 JP + PSAT: TP10=2, TP11=2, TP12=2, TP13=1, TP14=2, TP15=2, TP16=2, TP17=1, TP18=2. Modul ajar diubah mengikuti ini.
  - Semua penyampaian materi lewat MPI, **1 MPI per pertemuan**: interaktif, banyak animasi, grafik/diagram yang bisa disentuh (HP).
  - Tiap pertemuan ada **tugas individu dan tugas kelompok**.
  - Siswa **pilih jurusan (KEP/FAR) di awal**, tersimpan di HP; kasus, data, dan tugas berbeda per jurusan (modul memuat dua versi kasus).
  - Identitas: ketik nama (otomatis KAPITAL) + pilih kelas (X KEP/X FAR).
  - Jawaban dikirim ke **Database MPI bersama (Apps Script)**; setelah kirim kuis/ulangan siswa melihat **skor + benar/salah per soal, tanpa kunci**.
  - Bentuk: **web baru terpisah** di repo publik baru yang dibuat guru (nama menunggu guru), GitHub Pages.
  - Perlu dari guru: nama repo baru + URL/format Apps Script Database MPI bersama.
