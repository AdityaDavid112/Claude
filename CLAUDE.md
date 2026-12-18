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

**Status:** tahap gambaran umum selesai. **Teknologi (diubah): Google Apps Script + Google Sheets** untuk data dan login (Supabase dibatalkan); foto tugas di Google Drive guru. Rencana hosting halaman: GitHub Pages (sudah familiar, gratis).
- Siswa umumnya tidak punya email: login siswa memakai nama lengkap + sandi buatan sendiri (lihat Keputusan Tahap 1).
- Keamanan: semua data hanya lewat Apps Script dengan token login; Sheet tidak dibagikan publik; sandi disimpan ter-hash (bukan teks asli); siswa hanya bisa membaca datanya sendiri (dicek di Apps Script).
- Kunci rahasia (kunci guru, garam hash) hanya di Apps Script (Script Properties / `Kunci.gs`), **tidak boleh** masuk repo atau chat.
- Apps Script lebih lambat (±1–3 detik per permintaan) tapi tidak tertidur saat libur; cukup untuk ±36 siswa bersamaan.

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

## Palet warna resmi (DIPUTUSKAN guru 2026-12-18: "Petrol & Emas")

Berlaku untuk seluruh web (guru & siswa). Prinsip: satu warna utama, abu netral, aksen hemat, warna status beda jelas dari utama.
- Utama `#0F5F5C` (petrol/hijau-biru tua), utama terang `#14807A`, aksen emas `#C9971C` (hiasan/garis aksen, bukan teks kecil).
- Latar `#F6F9F8`, kartu putih `#FFFFFF`, teks `#0F1C1B`, teks redup `#55656A`, garis `#DDE7E5`.
- Status: Hadir/Tuntas `#16A34A`, Izin/Info `#1E88C8`, Sakit/Peringatan `#E07B24`, Alpa/Belum tuntas `#C2412D`.
- Tulisan putih di tombol utama lolos WCAG AA. Logo tampil asli (transparan, tanpa kotak putih). Huruf: Plus Jakarta Sans.
- Contoh: `rancangan/login/palet-rekomendasi.html`.

## Aturan kualitas visual (WAJIB, dari guru 2026-12-18)

- **SVG buatan tangan bukan solusi bawaan.** Pakai sistem campuran: **GLB/GLTF** (objek detail, lingkungan, adegan belajar imersif) · **Three.js / React Three Fiber** (visualisasi & simulasi 3D interaktif) · **ilustrasi raster berkualitas tinggi** (visual statis yang rumit) · **SVG hanya** untuk diagram, alur, ikon, grafik vektor pendidikan · **Rive/Lottie** untuk animasi antarmuka · **Chart.js / Apache ECharts** untuk data.
- Dilarang: ilustrasi rumit dari lingkaran/kotak/poligon dasar; bentuk geometris generik sebagai pengganti benda pendidikan nyata (termasuk primitif three.js seperti kotak/silinder); 3D palsu dari lapisan SVG + gradasi; kartu dasbor generik berulang sebagai bahasa desain utama.
- Setiap visual utama punya tujuan pendidikan yang jelas dan sesuai topik materi; pakai tekstur, material, cahaya, kedalaman, bayangan, geometri detail.
- **Alur aset dulu:** (1) tentukan subjek & tujuan pendidikan → (2) pilih jenis: model 3D / raster / diagram SVG / animasi → (3) cari aset yang ada atau buat aset khusus dengan alur pembuatan visual yang sesuai → (4) cek kualitas, lisensi, resolusi, kecocokan → (5) optimalkan sebelum dipasang. **Jangan diam-diam mengganti aset yang tidak ada dengan SVG primitif.**
- **Berdasarkan referensi:** analisis gambar referensi dulu; tiru komposisi, proporsi, cahaya, kualitas material, kedalaman, hierarki visual (bukan sekadar warna). Bahasa visual konsisten di seluruh aplikasi.
- **Kinerja:** optimalkan GLB & tekstur, pakai ulang aset, muat malas (lazy-load) komponen berat, gambar diam sebagai cadangan di HP lemah/tidak mendukung, hindari animasi & render WebGL berlebihan.
- **Cek mutu sebelum disetujui:** tampak dirancang profesional? cukup detail? mewakili materi dengan tepat? setara kualitas referensi? beda dari template generik? jalan di laptop & HP? Bila kurang: perbaiki aset atau cara pembuatannya, **jangan menambah bentuk SVG dasar**.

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

- Repo ini **publik**: jangan pernah memasukkan nama/NIS/sandi siswa ke repo. Data siswa hanya masuk Google Sheets guru.
- Guru pengguna hanya satu (pemilik repo).
- Daftar siswa dari 7 file "Nilai Rapor" 2026/2027 smt 1 (dikirim guru di chat, bukan di repo): X FAR 20, X KEP 30, X PPLG 8, XI FAR 11, XI KEP 25 (2 tanpa NIS), XII FAR 27, XII KEP 15 = 136 siswa.
- 2 siswa X FAR juga anggota X PPLG (satu akun, dua kelas → perlu tabel anggota kelas).
- Login siswa: **ketik nama lengkap** (kolom otomatis huruf KAPITAL, tidak ada daftar nama terbuka) + **sandi buatan siswa sendiri**: login pertama cukup ketik nama → buat sandi (min. 6 karakter, diketik 2×), tanpa kode aktivasi (pilihan guru; risiko akun diambil teman → disarankan login pertama serentak di kelas). Guru bisa **Atur ulang** (akun kembali belum aktif) dan melihat siapa yang belum aktif. Nama kembar diberi angka (mis. "ANDI SAPUTRA 2").
- **Setelah login:** siswa pertama kali → Buat karakter (sekali) → **Beranda sesuai tingkat** (X/XI/XII), bukan kumpulan MPI. Kartu "Hari ini" = MPI yang sedang dibuka guru. Menu Belajar hanya MPI mapel kelasnya (selesai ✔ / dibuka / terkunci abu-abu); X PPLG 3 mapel; siswa dua kelas melihat semua mapelnya tanpa memilih kelas. MPI kelas lain ditolak server. Tetap masuk di HP sampai "Keluar". Guru → Beranda guru; menu MPI guru = kumpulan semua MPI + buka/tutup per kelas.
- Mapel: X FAR/KEP = Koding dan Kecerdasan Artifisial; X PPLG = produktif (Pemrograman Berorientasi Objek, Perkembangan Dunia Kerja PPLG, Proses Bisnis PPLG); XI & XII = Teknologi Informatika.
- X PPLG: 3 mapel terpisah (nilai per mapel), **absensi digabung** (satu per pertemuan).
- Absensi: status H/S/I/A (Dispen dicatat sebagai Izin). 1 pertemuan = 1 absen. Nilai kehadiran = (H + ½(S+I)) ÷ jumlah pertemuan × 100.
- Absensi hanya diisi guru, tampilan **ceklis per siswa** tiap pertemuan: centang = hadir (ada "Centang semua"); yang tidak dicentang pilih S/I/A.
- Hari libur: jadwal mengajar per kelas; tombol "Tidak ada pembelajaran" + alasan (libur nasional, kegiatan sekolah, guru berhalangan, lainnya); libur semua kelas sekaligus (satu tanggal/rentang). Tanggal libur/kosong tidak dihitung pertemuan.
- Mulai kosong di semester 2 (data nilai/kehadiran smt 1 tidak diimpor).
- Di file: kehadiran = 20% nilai rapor (kelas selain PPLG: PSAS 50, UH 30, Kehadiran 20); Sakit/Izin/Dispen dihitung ½ hadir.

## Progres

**KEPUTUSAN 2026-12-18 (guru): TIDAK ADA AVATAR DAN HADIAH.** Batal semua: avatar/Buat karakter, misteri box, item (540 + HD), Koleksi, menu Hadiah guru, box dari MPI/absensi/nilai, latar pilihan, pet. Alasan: terlalu rumit dan boros kredit. Catatan di bawah tentang avatar/hadiah/latar/detail hanya arsip. **Beranda: satu tema untuk semua kelas** (tema Pulau/Kota/Angkasa batal); variasi tampilan ada di **MPI**, sesuai bab & materi. Sedang dibahas: tampilan halaman login (contoh v1–v5 di scratchpad sesi 2026-12-18; v4 SVG & v5 primitif three.js TIDAK memenuhi aturan kualitas visual; ilustrasi login harus aset raster/GLB berkualitas, latar bergerak lembut disukai guru, logo transparan tanpa kotak putih, gaya 3D bersih modern + unsur pendidikan). **v6 (cara gratis):** render 3D CC0 dari **3dicons** (github realvjy/3Dicons, lisensi CC0; gambar 400px di host `3dicons.sgp1.cdn.digitaloceanspaces.com`, sudah diizinkan di lingkungan; URL per ikon ada di `content/3dicons-meta/<nama>.md`, gaya clay/color/gradient/premium), diubah ke WebP (~124 KB total) + melayang CSS + latar bergerak. **Guru lebih suka gaya referensinya sendiri (file web_interaktif.html, layar "Selamat Datang")** → **v7**: kartu putih di tengah (garis aksen atas hijau→emas, logo transparan 84px, label kecil "PUSAT PEMBELAJARAN", judul besar, deskripsi, isian berlabel + cincin fokus, tombol gradasi hijau, catatan kecil, tautan guru), latar terang hijau-emas bergerak (titik & garis diagonal bergeser, cincin besar berputar, bola cahaya, garis & titik melayang; mati bila kurangi gerak). File: `rancangan/login/index.html` (`?dua` = layar buat sandi), **sudah memakai palet Petrol & Emas**. **DISETUJUI & SUDAH DIPASANG** di PUSAT-PEMBELAJARAN (2026-12-18, commit 9918d13): `halMasuk()` di app.js (judul/deskripsi per langkah lewat `KEPALA`, tautan ganti peran `[data-m]`, kotak profil + garis kekuatan sandi), CSS `.masuk` di style.css (selalu terang), logo `aset/logo-sentosa.png`, theme-color `#0F5F5C`. Uji e2e lulus. **Avatar/hadiah SUDAH DIHAPUS dari web** (2026-12-18, commit c918189): app.js tanpa #karakter/#koleksi/#g-hadiah (menu siswa Beranda·Belajar·Akun, guru Beranda·Akun), beranda = kartu sambutan petrol + logo (tanpa latar putih), akun = inisial; folder `item/` & `tema.js` dihapus dari repo; MPI: pendamping avatar diganti ikon umpan balik, modal misteri box dihapus; `:root --acc` = `#0F5F5C`. e2e diperbarui & lulus. **Sisa di server (Kode.gs)**: aksi & lembar hadiah/Box masih ada dan `mpiSelesai` masih membuat baris Box (tak terlihat siswa) → bersihkan saat Apps Script diubah berikutnya (guru perlu Terapkan versi baru).

**Rencana kerja:** bahas fitur semua tahap dulu → simpan keputusan di file ini → baru dibuat sekaligus di akhir setelah guru bilang "buat".

- [x] Gambaran umum dan keputusan teknologi (awalnya Supabase, diganti Apps Script + Sheets; halaman di GitHub Pages)
- [ ] **Tahap 1 — versi uji LOGIN SELESAI dibuat (Apps Script), menunggu guru memasang & mencoba:**
  - **Web yang dipakai sekarang ada di repo `SMKS-Sentosa/PUSAT-PEMBELAJARAN` (publik, cabang `main`, Pages: https://smks-sentosa.github.io/PUSAT-PEMBELAJARAN/).** Susunan: web di akar, `item/`, `mpi/`, `apps-script/`, `uji/`. Ubahan berikutnya dikerjakan di repo itu; `pusat/` dan `rancangan/` di repo ini hanya arsip/rancangan. Apps Script guru = proyek berdiri sendiri (bukan Ekstensi): `pasang()` membuat Sheet "Pusat Pengajaran - Data" (id di Script Property `SHEET_ID`). URL /exec sudah di `config.js`.
  - **Fitur Hadiah SELESAI dibuat (PUSAT-PEMBELAJARAN, Kode.gs VERSI 2):** lembar `Box` (id, siswa, kat, tingkat, alasan, sumber guru|mpi:<id>, dibuat, dibuka, item `k-p-01:0`), kolom baru `Kelas.hadiahMpi` (`kat:tingkat`, default acak:P) dan `Siswa.pakai` (JSON kostum/aksesoris≤3/pet). Lembar/kolom baru dibuat otomatis (`siapkanData`, Script Property `VERSI_DATA`). Aksi: siswa `hadiah`, `bukaBox` (acak dari item belum dimiliki; habis → box disimpan), `simpanPakai`; guru `daftarHadiah`, `beriBox` (kategori/acak, tingkat, alasan ≤80, banyak siswa), `aturHadiahMpi`. MPI selesai pertama kali = 1 box sesuai pengaturan kelas. Web: siswa menu **Koleksi** (`#koleksi`: buka box, item saya per kategori, pakai/lepas, Simpan), beranda menampilkan item + pet + jumlah box baru; guru menu **Hadiah** (`#g-hadiah?kelas=`: pilih kelas, kategori, tingkat, alasan cepat, centang siswa, riwayat) + pengaturan box MPI di tab MPI kelas. Jumlah item di server: `ITEM_JUMLAH` (naikkan saat item baru). Box dari absensi/nilai menyusul bersama fitur itu.
  - **Latar beranda X (Pulau Pemula) diperbarui** di `tema.js` (`bangunPulau`): awan kumulus bergradasi, sinar matahari, pulau berbukit + palem kecil, ombak berperspektif, kapal, palem bergoyang, kerang, riak pasir, rumput, tekstur langit, bayangan tepi (semua tema); warna ikut waktu lewat `T[waktu]` (cl, pl, ray, sh); CSS animasi latar disuntik `pasangCSS()` (mati bila HP minta gerak dikurangi). `Tema.pasang(root,tema,lain,waktuPaksa)` untuk uji. XI & XII belum diperbarui.
  - `pusat/apps-script/Kode.gs` (server; lembar Kelas, Siswa, Sesi, Buka, Kemajuan; fungsi editor `pasang`, `lupaSandiGuru`; rahasia di Script Properties; sandi di-hash heksadesimal; batas 5× salah/5 menit; sesi 180 hari). Kelas & mapel awal ada di `KELAS_AWAL`.
  - Web: `pusat/index.html`, `app.js` (rute: siswa `#beranda #belajar #karakter #akun`, guru `#g #g-kelas?id=&tab=siswa|mpi #g-akun`), `api.js` (POST text/plain), `config.js` (`API_URL` = URL /exec, bukan rahasia), `tema.js` (pemandangan X/XI/XII dari rancangan beranda), `style.css`.
  - Guru login: sandi guru; pertama kali pakai **kode pasang** dari Log `pasang()`. Guru: kartu kelas → Siswa (tambah dengan tempel nama + pratinjau kembar/ikut 2 kelas, ⋯ Atur ulang/Hapus) dan MPI (saklar buka/tutup per kelas, jumlah selesai).
  - MPI dibuka dari web dengan `mpi.html?id=..&dari=pusat`: selesai → `mpiSelesai` tersimpan; tanpa `dari` tetap mode contoh.
  - Uji: `node pusat/uji/tiruan.js` (tiruan Apps Script+Sheets) dan `node pusat/uji/e2e.js` (alur lengkap, lulus). Absensi, nilai, hadiah, tugas, ujian belum dibuat.
  - [ ] Guru memasang mengikuti `pusat/PANDUAN.md` (Sheet → Apps Script → pasang → Terapkan → URL ke config.js → GitHub Pages) lalu uji login asli
- [x] Tahap 2: **rencana sistem & tampilan** — SELESAI dibahas (belum dibuat)
  - Ide 1 — **Avatar 3D siswa** (disetujui): siswa membuat avatar sendiri, tampil di beranda siswa; dapat item (tampilan, latar/bingkai, lencana, gelar) dari kehadiran, tugas tepat waktu, nilai ≥ KKTP, remedial tuntas, nilai naik, MPI, project; guru bisa memberi item manual.
  - Aturan: **tanpa item buruk** (nilai kurang = belum dapat item), tanpa papan peringkat nilai, tingkat item Perunggu/Perak/Emas (lihat misteri box), tema jurusan (KEP/FAR, PPLG), item musiman. Avatar boleh dilihat teman sekelas.
  - Gaya awal: 2D chibi bergaris tebal (3D three.js dibatalkan); kemudian diganti versi bervolume di `rancangan/tema/beranda-siswa.html`. Item berupa lapisan SVG: rambut, baju, penutup kepala, ekspresi. Purwarupa: `rancangan/avatar-2d/` (`avatar.js`, `index.html`, gambar `contoh.png`). Contoh item: Jas Lab (FAR), Seragam Perawat (KEP), Hoodie Programmer (PPLG), Kostum Kucing, Astronot. Tanpa hijab. Referensi guru adalah maskot merek: jangan meniru bentuknya.
  - Buat avatar (gratis): pilih rambut, baju, ekspresi, warna kulit, aksesoris, pet.
  - Hadiah = **misteri box**: 3 kategori (Kostum, Pet, Aksesoris) × 3 tingkat (Perunggu, Perak, Emas). Box Emas Kostum → kostum acak dari daftar kostum Emas, dst. **Tanpa persentase**: tingkat box = tingkat item. Siswa membuka box sendiri.
  - Kategori box dipilih guru saat memberi hadiah. Patokan tingkat box (nilai → Emas/Perak/Perunggu) dibahas nanti.
  - Box hanya memberi item yang **belum dimiliki**. Avatar dan pet **bergerak** (animasi ringan).
  - Tema per tingkat (disetujui dicoba): X = **Pulau Pemula**, XI = **Kota Keahlian**, XII = **Stasiun Angkasa**. Beranda siswa = **tampilan aplikasi rapi** (bukan peta game): panel atas bertema berisi avatar besar + pet + misteri box, langit ikut jam; lalu kemajuan pertemuan, "Hari ini", menu Belajar, pesan guru, navigasi bawah. Gaya: avatar & pet **bervolume** (SVG tanpa garis tepi, gradasi, bayangan, kilau; cahaya ikut waktu/tema) agar menyatu dengan latar; tampilan keseluruhan modern dan dewasa (pemandangan bergradasi/bercahaya, kartu bersih, ikon garis tipis, huruf Plus Jakarta Sans), tidak kekanak-kanakan. Hindari tampilan template AI. Halaman guru: rapi dan sederhana.
  - Contoh beranda ketiga tema (tombol X/XI/XII): `rancangan/tema/beranda-siswa.html` (artifact claude.ai "Beranda siswa per tingkat", slug 12ecc022-7952-40f4-81e1-9c4df3c55aa6). Warna utama: X biru laut, XI oranye senja, XII ungu. XI = kota senja (gedung, lampu jalan, jendela menyala malam); XII = angkasa (nebula, planet, roket, bumi, dek stasiun).
  - Urutan bahasan sisa Tahap 2: (1) tampilan guru ✔, (2) cara guru memberi box ✔, (3) patokan tingkat box ✔, (4) halaman isi siswa ✔, (5) daftar item awal ✔, (6) ide lain guru ✔ (tidak ada).
  - **Memberi box** (disetujui): dari menu Hadiah atau langsung dari hasil nilai ("Beri box ke siswa yang tuntas"); ke 1 siswa, beberapa, atau satu kelas; isian: kategori, tingkat, alasan singkat yang dilihat siswa.
  - **Patokan box** (disetujui): nilai 90–100 Emas, 80–89 Perak, KKTP–79 Perunggu, < KKTP belum dapat; remedial tuntas → Perunggu. Sistem mengusulkan tingkat, guru memeriksa lalu kirim. **Setiap pertemuan hadir = 1 box**; kategori & tingkatnya ditentukan guru (saat menyimpan absensi).
  - **Halaman isi siswa** (disetujui): Tugas (Perlu dikerjakan / Sudah dikumpulkan / Sudah dinilai; bentuk pengumpulan dipilih guru per tugas: **foto** atau **ketik langsung**; foto diperkecil otomatis). Ujian (Akan datang / Berlangsung / Selesai; Mulai aktif sesuai waktu; aturan pindah tab; hasil tersembunyi sampai dibuka guru). Nilai Saya (**angka nilai** asesmen yang sudah dibuka guru + Tuntas/Belum + info remedial; tanpa peringkat). Kehadiran (kalender warna H/S/I/A, persentase, jumlah box dari hadir). Contoh gambar belum diminta.
  - **Item** (disetujui): jumlah **sama per tingkat**: 20 bentuk × 3 varian warna = 60 item per tingkat per kategori (540 total) + item baru tiap semester. Visual Emas > Perak > Perunggu (efek cahaya/partikel hanya Emas). Box yang semua itemnya sudah dimiliki **disimpan** sampai ada item baru. Draf daftar: `rancangan/item/daftar-item.md`. **540 item SELESAI digambar** di `rancangan/item/`: `dasar.js` (pustaka `ITEM`: `avatar({kostum:[id,v],aks:[[id,v]]})`, `pet(id,v)`, `pasangCSS()`), `kostum.js`, `aksesoris.js`, `pet.js`, katalog `index.html` (coba pakai + contoh buka box; artifact "Katalog Item Avatar", slug 9e9f0db2-71e4-4b93-be11-c9e114216382). Id `k|a|p-p|s|e-NN`; varian 0–2 = putaran warna (Emas: Rubi/Safir/Zamrud); efek tingkat otomatis. **Buat karakter (gratis)** ada di `dasar.js` (`ITEM.DASAR`; `avatar({dasar:{baju,warnaBaju,bawah,rambut,warnaRambut,ekspresi,kulit}})`): 6 baju × 10 warna, 6 bawahan (celana/rok), 12 gaya rambut × 8 warna, 8 ekspresi, 6 warna kulit; topi (`topi:1`) menyembunyikan volume rambut atas. Ukuran/posisi 180 bentuk dicek otomatis (dalam bingkai, menempel di tempatnya, pet menapak) + dicek visual dengan berbagai rambut/kulit. Catatan teknis: kelas `fx-*` jangan dipasang pada elemen yang punya atribut `transform` (pakai `<g>` pembungkus).
  - **Tampilan guru** (disetujui): menu bawah HP = Beranda, Absensi, Nilai, Hadiah, Lainnya (Kelas & Siswa, Jurnal, MPI, Ujian, Remedial, Rekap & Ekspor, Pengaturan; Project digabung ke Tugas); di laptop jadi menu samping + 2 kolom. Beranda guru: jadwal hari ini (Isi absensi / Tidak ada pembelajaran), Perlu tindakan (tugas belum dinilai, perlu remedial, alpa ≥3), ringkasan per kelas (hadir %, rata-rata, tuntas), tulis pesan untuk kelas. Contoh: `rancangan/tema/beranda-guru.html` (artifact "Beranda guru", slug 7b52eea4-8dd4-4a6f-bf95-c857a5f2ee38).
- [ ] **Modul ajar & MPI baru (sedang):** guru membuat **MPI baru**; modul hanya acuan materi MPI; **1 pertemuan = 1 MPI** (jumlah MPI = jumlah pertemuan). Draf semester 2 selesai di `rancangan/modul/semester-2/` (README + 6 file: KKA X, PBO, Dunia Kerja, Proses Bisnis X PPLG, TI XI, TI XII; 16 pertemuan × 2 JP masing-masing = 96 MPI). Format RPP Pembelajaran Mendalam (Identifikasi, Desain, Pengalaman Belajar memahami-mengaplikasi-merefleksi, Asesmen); CP BSKAP 046/H/KR/2025. **Sekolah tidak punya komputer: semua praktik lewat HP** (Sheets, Forms, Canva, Teachable Machine, Pydroid 3/Programiz). **KKTP semua mapel = 75** (`kktp.md`: interval + kriteria per TP; KKTP 61 di MPI-KKA lama tidak dipakai lagi). Asumsi: ±16 pertemuan (belum pasti), KKA X bab Analisis Data didahulukan, PBO pakai **Python**, TI XI = Analisis Data + Python, TI XII = Jaringan/Keamanan + Dampak Sosial + Praktik Lintas Bidang (inti P1–12). Sumatif di pertemuan terakhir tiap bab. Aktivitas sudah disederhanakan (prinsip di README: semua di kelas, tanpa wajib cetak, 1 HP per pasangan/kelompok, data disiapkan guru, narasumber luar opsional, ada rencana cadangan). Redaksi CP KKA & Informatika belum dicocokkan dengan dokumen resmi (situs kurikulum.kemdikbud.go.id tidak bisa dibuka dari server). Berikutnya: guru memeriksa draf → rancang tampilan/isi MPI.
  - **Rancangan MPI (disetujui):** MPI ada di dalam web pusat (menu Belajar), satu cetakan tampilan + file isi per pertemuan; kemajuan tersimpan di Sheets lewat Apps Script. **1 MPI memandu seluruh pertemuan 2 JP** (Awal → Memahami → Cek pemahaman → Mengaplikasi → Refleksi → Penutup, sesuai RPP). Avatar siswa ikut tampil sebagai pendamping (bereaksi saat menjawab). **Online saja** (tanpa PWA). MPI **dibuka guru** per kelas per pertemuan. Cek pemahaman: siswa langsung lihat benar/salah + pembahasan (formatif). **MPI selesai = dapat box** (kategori & tingkat ditentukan guru). Ada **mode tayang** untuk proyektor (dari HP guru). Ilustrasi SVG buatan sendiri, harus bagus dan tidak template. **Materi banyak + pembahasan (contoh nyata, kotak "Tahukah kamu"), isian sedikit**: siswa cukup mengetuk/memilih, tulisan dikerjakan di buku lalu difoto; refleksi lisan; tiket keluar diketuk. Struktur: Awal 10′, Memahami ±9 layar 25′, Cek 5 soal 5′, Mengaplikasi 30′, Refleksi 10′, Penutup 10′. Contoh: `rancangan/mpi/contoh-kka-p1.html` (artifact "Contoh MPI KKA Pertemuan 1", slug d796375e-9359-4aaf-8fa3-8f05a7311fc8).
  - **96 MPI SELESAI dibuat** (6 mapel × 16 pertemuan) di `rancangan/mpi/`: `mpi.html?id=<mapel>/pNN` (pemutar), `index.html` (daftar), `daftar.js` (dibuat ulang dengan `node rancangan/mpi/buat-daftar.js` setiap menambah isi), `mesin/` (ikon.js, ilus.js ilustrasi SVG, mesin.js, gaya.css), `isi/<mapel>/pNN.js` (satu file per pertemuan, memanggil `MPI({...})`). Folder mapel: kka-x, pplg-x-pbo, pplg-x-dunia-kerja, pplg-x-proses-bisnis, ti-xi, ti-xii. Teks panjang di ilustrasi hp/banding otomatis 2 baris.
  - **Tugas** hanya di sebagian MPI (individu / kelompok): KKA p13 / p02 p06 p09 p15; PBO p04 p06 p11 p14 / p15 p16; Dunia Kerja p07 p08 p12 / p05 p14 p16; Proses Bisnis p12 p14 / p05 p10 p16; TI XI p09 p11 / p05 p07 p15 p16; TI XII p15 p16 / p03 p10 p12. Bentuk kumpul: foto, ketik, atau tautan.
  - Berikutnya: guru memeriksa isi MPI (artifact "MPI Semester 2", slug f280e70c-b54b-439d-a554-4ab6561a23ac).
- [x] **Penilaian & rekap — SELESAI dibahas (belum dibuat):**
  - Nilai rapor = komponen **Sumatif (PSAS) + Ulangan Harian (= sumatif tiap bab di MPI) + Tugas + Kehadiran**; **bobot diatur guru** di Pengaturan, **satu bobot untuk semua mapel** (termasuk 3 mapel X PPLG, dihitung terpisah per mapel). Nilai sumatif bab = tes tertulis 40% + praktik 60%.
  - Cek pemahaman MPI (formatif) **tidak** masuk rapor (hanya umpan balik/box).
  - Remedial: guru isi nilai bebas, sistem simpan nilai asli; nilai remedial yang dipakai di rapor.
  - Tugas kelompok: satu nilai untuk semua anggota (bisa diubah per anggota). Kelompok: guru buat/acak **atau** dibuka agar siswa bergabung sendiri; guru bisa memindahkan anggota.
  - Tugas tidak dikumpulkan sampai tenggat: **kosong**, ditandai "Belum mengumpulkan" + masuk Perlu tindakan; saat rekap guru pilih beri 0 atau susulan.
  - Draf deskripsi rapor dari **nilai per bab** (tertinggi → "Menunjukkan penguasaan yang baik dalam …", terendah → "Perlu bantuan dalam …"), bisa diedit guru.
  - Ekspor: **Excel siap e-Rapor** saja (No, NIS, Nama, Nilai akhir, Deskripsi capaian).
  - Nilai akhir dibulatkan **selalu ke atas** (74,1 → 75).
  - Nilai Saya: sudah diputuskan di Tahap 2 (angka nilai yang dibuka guru + Tuntas/Belum + info remedial, tanpa peringkat).
- [x] ~~**Latar pilihan & detail avatar**~~ **DIBATALKAN** (lihat keputusan 2026-12-18; arsip):
  - Siswa **memilih latar beranda sendiri**. Daftar 20 latar: yang sudah ada (Pantai/Pulau Pemula, Kota senja, Angkasa) + Sawah terasering, Hutan pinus berkabut, Taman bunga sakura, Bawah laut, Kamar belajar, Lab farmasi, Ruang perawat, Studio game & koding + Sekolah, Lapangan bola, Rumah sakit, Menara Eiffel (Paris), Mesir (piramida), Jepang, China, Amerika, Kerajaan (istana fantasi, jangan meniru istana merek/film). Semua latar ikut jam (pagi/siang/sore/malam; ruang dalam lewat jendela).
  - Usulan (guru belum menjawab, pakai bawaan ini kecuali diubah): latar sesuai tingkat **gratis**, latar lain dari misteri box **kategori baru "Latar"** (dibagi ke tingkat Perunggu/Perak/Emas); pilih latar di menu Koleksi.
  - **Detail lebih tinggi — tahap 1/3 (contoh) SELESAI & DISETUJUI guru (revisi 9, 2026-12-18); berikutnya tahap 2/3 di sesi baru:** di PUSAT-PEMBELAJARAN `item/`: `dasar.js` dapat opsi `{hd:1}` (`ITEM.avatar({...,hd:1})`, `ITEM.pet(id,v,{hd:1})`; item memakai `it.hd` bila ada, selain itu `it.f`; tanpa `hd` keluaran 636 gambar lama terbukti identik). `detail.js` (`ITEM.HD`): karakter dasar HD (rambut berhelai otomatis untuk 12 gaya + kilap + anak rambut + bayangan poni di dahi, mata berlapis iris/pupil/kilau, pipi, hidung, 8 ekspresi, baju berlipat & berjahitan, tangan berjempol, celana/rok berjahitan, sepatu bertali) + contoh item: Jas Lab (kostum Perak), Syal (aksesoris Perunggu), Kucing Kampung (P), Rubah (S), Naga Kecil (E). Pratinjau lama vs baru: `item/contoh-detail.html` (artifact "Contoh Detail Avatar — Lama vs Baru", slug 624a97ee-5504-4c8d-a3d9-6bb8913df963). Catatan teknis: jalur yang dicerminkan (`cermin`/`PD`) wajib koordinat mutlak (perintah huruf kecil l/h/v/q ikut tercermin salah).
  - **Revisi 2 (kritik guru: bentuk terpisah, bulu jelek, tekstur seperti stiker):** Karakter 1 & Kucing Kampung dibuat ulang di `detail.js` bagian "VERSI 2". Aturan gambar baru: cahaya satu arah (`kulitG`/`kain`/`ru`/`lu` = gradasi userSpaceOnUse, jangan gradasi per bentuk); bulu = garis luar bergumpal (`berbulu()` + `alurBulu()`), bukan coretan acak; motif (belang, helai, alur) berawal di luar/tepi bentuk lalu dipotong clip bentuk itu; lipatan kain = `kerut()` berawal dari jahitan/tepi; tangan digambar di bawah lengan baju (keluar dari manset); rambut Belah Samping = jumput (`rambutSamping`) dengan alur, kilap per jumput, anak rambut menempel di ujung jumput. Tidak ada lagi bentuk melayang. **Revisi 4–5 (berlaku):** pet sudah bagus menurut guru. Mata **kembali ke gaya lama** (elips gelap + 2 kilau putih; detail mata berlapis ditolak guru). Lengan: versi "tangan setinggi tengah badan" (lengan dipendekkan) DITOLAK guru (proporsi jelek). Yang berlaku (revisi 5): **lengan jatuh lurus, tangan tepat di bawah bahu** — `lenganChibi()` memutar ∓12° dari bahu (68,158)/(132,158), geser 5 ke luar, skala 0,88, untuk lengan kulit + `L.lengan` + tangan (tangan 1,15×); **revisi 6:** lengan WAJIB di belakang badan (kelompok lengan digambar SEBELUM `L.badan`); lengan HD memakai `LENGAN_HD`/`LENGAN_PD_HD` (kurva lengan lama persis, dipotong de Casteljau t=.2; hanya celah kecil di ujung atas diisi sampai bahu. JANGAN ubah bentuk/ketebalan/posisi lengan: guru hanya mau celah ditutup); guru MEMANG ingin tekstur/baju seperti stiker yang menempel pada bentuk (jangan dibuat kain melilit badan); tangan digambar di atas lengan baju, tepi atasnya mengikuti ujung manset (penanda `<!--manset-->`). Catatan: item berlapis `tangan` (jam tangan, gelang, benda yang dipegang) belum ikut posisi tangan baru → sesuaikan saat tahap 2.
  - **Tahap 2/3 SEDANG — kelompok 1 dari 12 SELESAI, menunggu penilaian guru** (2026-12-18). Pembagian (10 item/sesi): 1 Kostum P 1–10 ✔, 2 Kostum P 11–20, 3–4 Kostum S, 5–6 Kostum E, 7–8 Aksesoris P, 9–10 Aksesoris S, 11–12 Aksesoris E. Yang dibuat (PUSAT-PEMBELAJARAN `item/`): **kit HD** di `detail.js` (`HD.kit(k)`, dipasang `avatar()` hanya saat `hd`): `k.badan/lengan/celana/sepatu(+bot)/kerah/kancing/saku/resleting/rompi/tudung` versi HD (kain satu arah, kerut, jahitan, tempelan bertepi gaya stiker; lengan pakai `LENGAN_HD`/`LENGAN_PD_HD`/`LENGAN_LB_HD`), `k.r(kulit)` = `kulitG`, alat `k.hd.*` (kain, bahan, kerut, tempel, jahit, clip, stc…); semua 120 item otomatis ikut. `badan(c,{isi})` = sisipan sebelum bayangan. HD per item ditulis di **akhir `kostum.js`/`aksesoris.js`** lewat `HD('Nama',(k,c)=>({...}))`. **Benda di tangan**: `ikutTangan()` di `HD.susun` menggeser lapisan `tangan` per sisi (`GESER_TANGAN=[5,-3]`, kiri +x, kanan −x) dan mengganti bulatan kulit r 8–9 dengan tangan menggenggam (`genggam`); Earphone dipindah ke lapisan `depan`. Keluaran tanpa `hd` identik (hash 576 gambar sama). Pratinjau: artifact "Contoh Detail Avatar — Lama vs Baru" (https://claude.ai/artifact/D8yLwvgjfDoLv2jP8nqPvS, versi 10).
  - Tahap 3/3: pet; terakhir jadikan `hd` bawaan di web (beranda, Koleksi, katalog).
  - Urutan kerja usulan: (1) contoh detail ✔ (disetujui), (2) sistem pilih latar + kategori Latar di server, (3) gambar 17 latar baru bertahap (4–6 per sesi).
- [ ] **Berikutnya dibahas:** Tahap 3 — ujian (termasuk PSAS & sumatif bab), remedial otomatis
- [ ] Tahap 3: ujian, remedial otomatis, MPI
- [x] **Tahap 4 — SELESAI dibahas (belum dibuat):**
  - **Project** tidak punya menu sendiri: sama dengan Tugas (termasuk tugas kelompok di MPI); nilainya masuk komponen **Tugas**.
  - **Jurnal mengajar** dibuat **otomatis** dari absensi + MPI (tanggal, kelas, pertemuan ke-, materi/TP, jumlah H/S/I/A); catatan guru opsional; unduh **PDF per bulan** siap cetak dengan kolom tanda tangan guru & kepala sekolah.
  - Deskripsi rapor sudah diputuskan di bagian Penilaian & rekap.
