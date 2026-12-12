# Modul Ajar & RPP — Pemrograman Berorientasi Objek (PBO)

## Identitas

| | |
|---|---|
| Satuan pendidikan | SMKS Sentosa |
| Kelas / Fase | X PPLG / Fase E |
| Mata pelajaran | Dasar-dasar PPLG — elemen Pemrograman Berorientasi Objek |
| Semester | 2 (Genap) 2026/2027 |
| Alokasi waktu | 16 pertemuan × 2 JP (90 menit) |
| Bahasa pemrograman | **Java** (cocok untuk class, package, dan access modifier sesuai CP). Alat: VS Code + JDK, atau kompiler daring (misalnya OneCompiler) bila memakai HP |
| KKTP | 75 |

## 1. Identifikasi

**Peserta didik**
- Kelas kecil (8 siswa). Di semester 1 mereka sudah belajar algoritma, flowchart, dan pemrograman terstruktur (tipe data, percabangan, perulangan, array).
- Kebutuhan: banyak praktik langsung, contoh yang dekat dengan kehidupan (aplikasi kasir, data siswa, gim sederhana), dan tantangan bertingkat.

**Materi:** konsep class dan objek, atribut, method, constructor, enkapsulasi, access modifier, package, static, pewarisan, polimorfisme, abstract class, interface.

**DPL:** Penalaran Kritis, Kreativitas, Kemandirian, Kolaborasi.

## 2. Desain Pembelajaran

**CP (Fase E, elemen Pemrograman Berorientasi Objek):** pada akhir fase E, peserta didik mampu melakukan pemrograman berorientasi objek menggunakan class, objek, method, dan package, membedakan berbagai macam access modifier, serta memahami enkapsulasi, interface, pewarisan, dan polymorphism pada pengembangan perangkat lunak sederhana.

**Tujuan Pembelajaran**

| Kode | TP | Pertemuan |
|---|---|---|
| PBO.1 | Membandingkan pemrograman terstruktur dan berorientasi objek | 1 |
| PBO.2 | Membuat class dan objek beserta atributnya | 2 |
| PBO.3 | Membuat dan memanggil method (dengan parameter dan nilai balik) | 3 |
| PBO.4 | Menggunakan constructor untuk membuat objek | 4 |
| PBO.5 | Membedakan access modifier (public, private, protected, default) | 5 |
| PBO.6 | Menerapkan enkapsulasi dengan getter dan setter | 6 |
| PBO.7 | Mengelompokkan class dengan package dan import | 7 |
| PBO.8 | Membedakan anggota static dan anggota objek | 8 |
| PBO.9 | Menerapkan pewarisan (extends, super) | 9 |
| PBO.10 | Menerapkan overriding method | 10 |
| PBO.11 | Menerapkan polimorfisme | 11 |
| PBO.12 | Menggunakan abstract class | 12 |
| PBO.13 | Menggunakan interface | 13 |
| PBO.14 | Mengelola banyak objek dengan array/ArrayList | 14 |
| PBO.15–16 | Merancang dan membuat aplikasi sederhana berbasis OOP | 15–16 |

**Praktik pedagogis:** *direct instruction* singkat dengan *live coding*, *pair programming*, dan PjBL (proyek mini di akhir semester).

**Lingkungan:** laboratorium komputer, pasangan *driver–navigator* yang bergantian tiap 15 menit.

**Digital:** web pusat (MPI, pengumpulan kode berupa tangkapan layar atau teks), VS Code/JDK, kompiler daring, dan GitHub (opsional, sebagai pengayaan).

**Kemitraan:** alumni atau praktisi pengembang perangkat lunak sebagai narasumber daring (pertemuan 15, opsional).

---

## 3. Pengalaman Belajar per Pertemuan

> Awal dan Penutup mengikuti [kegiatan rutin](README.md#kegiatan-rutin-berlaku-di-semua-rpp). Inti = 70 menit.

#### Pertemuan 1 — Dari Terstruktur ke Berorientasi Objek
**TP:** PBO.1

**Pemantik:** "Di gim, ada 100 karakter musuh. Apakah kita menulis 100 kali variabel nyawa, posisi, dan kecepatan?"

**Materi (acuan MPI)**
- Pemrograman terstruktur berfokus pada urutan langkah dan fungsi.
- OOP berfokus pada **objek** yang memiliki **data (atribut)** dan **perilaku (method)**.
- Analogi:
  - **class** = cetakan kue
  - **objek** = kuenya
- Empat pilar OOP: enkapsulasi, pewarisan, polimorfisme, abstraksi.
- Kelebihan OOP: kode rapi, bisa dipakai ulang, mudah dikembangkan.
- Struktur program Java: `public class Main { public static void main(String[] args) { ... } }`.

**Memahami (20')** — Siswa mengamati benda di kelas (HP, kursi) lalu menuliskan atribut dan perilakunya.

**Mengaplikasi (40')** — Siswa menyiapkan JDK + VS Code atau kompiler daring, lalu menjalankan "Halo Dunia". Setelah itu mereka membuat tabel atribut dan method untuk 3 objek gim atau aplikasi: Pemain, Produk, Siswa.

**Merefleksi (10')** — "Apa bedanya cara berpikir terstruktur dan objek?"

**Asesmen:** kuis MPI dan tabel objek.

#### Pertemuan 2 — Class, Objek, dan Atribut
**TP:** PBO.2

**Pemantik:** "Apa yang sama dari semua siswa, dan apa yang berbeda?"

**Materi (acuan MPI)**
- Deklarasi class: `class Siswa { String nama; int umur; }`.
- Membuat objek: `Siswa s1 = new Siswa();` lalu `s1.nama = "Rani";`.
- Atribut = variabel milik objek. Setiap objek punya nilai sendiri.
- Penamaan:
  - class diawali huruf besar (PascalCase)
  - atribut memakai camelCase
- Diagram class sederhana (UML): nama class | atribut | method.

**Memahami (20')** — *Live coding* class `Produk` (nama, harga, stok).

**Mengaplikasi (40')** — *Pair programming*: membuat class `Pemain` (nama, nyawa, skor), membuat 3 objek, lalu mencetak isinya. Tantangan: menggambar diagram UML-nya.

**Merefleksi (10')** — "Apa yang terjadi jika atribut tidak diisi?" (Jawaban: nilai bawaan seperti 0 atau null.)

**Asesmen:** kode dan keluaran program.

#### Pertemuan 3 — Method
**TP:** PBO.3

**Pemantik:** "Pemain bisa melompat, menyerang, dan bertambah skor. Bagaimana menuliskannya?"

**Materi (acuan MPI)**
- Method = perilaku objek: `void tambahSkor(int n) { skor += n; }`.
- Method dengan nilai balik: `int hitungTotal() { return harga * jumlah; }`.
- **Parameter** dan **argumen**.
- Memanggil method: `p1.tambahSkor(10);`.
- Kata kunci `this` untuk merujuk objek sendiri.

**Memahami (20')** — *Live coding* method `jual(int jumlah)` pada `Produk`, yang mengurangi stok.

**Mengaplikasi (40')** — Siswa menambahkan 3 method ke `Pemain` (serang, terluka, tampilkanInfo), lalu menguji skenario permainan singkat.

**Merefleksi (10')** — "Kapan method perlu `return`?"

**Asesmen:** kode dan kuis MPI (menebak keluaran program).

#### Pertemuan 4 — Constructor
**TP:** PBO.4

**Pemantik:** "Mengisi atribut satu per satu itu melelahkan. Adakah cara yang lebih cepat?"

**Materi (acuan MPI)**
- Constructor = method khusus yang dijalankan saat `new`. Namanya sama dengan class dan tidak punya tipe kembalian.
- Constructor default dan constructor berparameter: `Produk(String nama, int harga) { this.nama = nama; this.harga = harga; }`.
- *Overloading* constructor: lebih dari satu constructor dengan parameter berbeda.

**Memahami (20')** — Siswa membandingkan kode tanpa constructor dan dengan constructor.

**Mengaplikasi (40')** — Siswa membuat class `Buku` dengan 2 constructor, membuat 5 objek, lalu mencetak daftarnya.

**Merefleksi (10')** — "Apa keuntungan constructor dibanding mengisi atribut satu per satu?"

**Asesmen:** kode program.

#### Pertemuan 5 — Access Modifier
**TP:** PBO.5

**Pemantik:** "Bolehkah semua orang mengubah saldo rekeningmu secara langsung?"

**Materi (acuan MPI)**
- `public`: bisa diakses dari mana saja.
- `private`: hanya dari dalam class itu sendiri.
- `protected`: dari package yang sama dan dari subclass.
- *default* (tanpa kata kunci): hanya dari package yang sama.
- Tabel jangkauan akses dan alasan atribut sebaiknya `private`.

**Memahami (20')** — Demo: mengubah atribut `saldo` menjadi private lalu mengaksesnya dari luar class. Siswa membaca pesan galat yang muncul.

**Mengaplikasi (40')** — Kuis "galat atau tidak?" (8 potongan kode), dilanjutkan dengan memperbaiki class `Rekening`.

**Merefleksi (10')** — "Mengapa pembatasan akses justru membuat program lebih aman?"

**Asesmen:** kuis MPI dan kode perbaikan.

#### Pertemuan 6 — Enkapsulasi: Getter dan Setter
**TP:** PBO.6

**Pemantik:** "Bagaimana mencegah stok bernilai minus?"

**Materi (acuan MPI)**
- Enkapsulasi = menyembunyikan data (private) dan menyediakan akses yang terkontrol.
- Getter: `public int getStok() { return stok; }`.
- Setter dengan validasi: `public void setStok(int s) { if (s >= 0) stok = s; }`.
- Atribut *read-only*: hanya memiliki getter.

**Memahami (20')** — *Live coding* class `Rekening` (setor, tarik dengan validasi saldo).

**Mengaplikasi (40')** — Siswa mengubah class `Produk` dan `Pemain` menjadi berenkapsulasi dengan validasi (harga > 0, nyawa 0–100).

**Merefleksi (10')** — "Validasi apa lagi yang diperlukan di aplikasi nyata?"

**Asesmen:** kode, ditambah **sumatif lingkup materi 1** (PBO.1–PBO.6): tes tertulis 10 soal dan tugas praktik "Class Rekening Bank", dikerjakan 30 menit di akhir pertemuan atau dikumpulkan.

#### Pertemuan 7 — Package dan Import
**TP:** PBO.7

**Pemantik:** "Proyek besar punya ratusan class. Bagaimana merapikannya?"

**Materi (acuan MPI)**
- Package = folder pengelompokan class: `package toko.model;`.
- `import toko.model.Produk;` dan contoh pustaka bawaan Java: `java.util.Scanner`, `java.util.ArrayList`.
- Konvensi nama package: huruf kecil.
- Struktur proyek: `model`, `util`, `app`.

**Memahami (20')** — Demo struktur folder proyek di VS Code.

**Mengaplikasi (40')** — Siswa memindahkan class-class sebelumnya ke package `model`, membuat `app/Main.java`, lalu memakai `Scanner` untuk input pengguna.

**Merefleksi (10')** — "Apa hubungan package dengan access modifier default?"

**Asesmen:** struktur proyek (tangkapan layar) dan program yang berjalan.

#### Pertemuan 8 — Static dan Anggota Objek
**TP:** PBO.8

**Pemantik:** "Bagaimana menghitung berapa objek Pemain yang sudah dibuat?"

**Materi (acuan MPI)**
- Atribut/method **static** milik class, dipakai bersama semua objek: `static int jumlahPemain;`.
- Anggota objek (*instance*) dimiliki tiap objek masing-masing.
- Contoh pemakaian: `Math.sqrt()`, konstanta `static final double PAJAK = 0.11;`.

**Memahami (20')** — Demo penghitung objek.

**Mengaplikasi (40')** — Siswa membuat class `Transaksi` dengan nomor otomatis (static counter) dan konstanta pajak.

**Merefleksi (10')** — "Kapan sebaiknya memakai static, dan kapan sebaiknya tidak?"

**Asesmen:** kode dan kuis MPI.

#### Pertemuan 9 — Pewarisan (Inheritance)
**TP:** PBO.9

**Pemantik:** "Kucing dan Anjing sama-sama Hewan. Haruskah kita menulis ulang atribut yang sama?"

**Materi (acuan MPI)**
- Superclass (induk) dan subclass (anak): `class Kucing extends Hewan`.
- Subclass mewarisi atribut dan method induk, lalu bisa menambah miliknya sendiri.
- `super(...)` memanggil constructor induk.
- Hubungan "*is-a*". Java hanya mendukung satu induk langsung.

**Memahami (20')** — Diagram pewarisan `Karyawan` → `Programmer`, `Desainer`.

**Mengaplikasi (40')** — Siswa membuat `Kendaraan` → `Mobil`, `Motor` dengan atribut khusus masing-masing dan memakai `super`.

**Merefleksi (10')** — "Contoh hubungan is-a lain di sekitar kita?"

**Asesmen:** kode dan diagram.

#### Pertemuan 10 — Overriding Method
**TP:** PBO.10

**Pemantik:** "Semua hewan bersuara, tetapi suaranya berbeda."

**Materi (acuan MPI)**
- *Overriding* = subclass menulis ulang method induk dengan nama dan parameter yang sama.
- Anotasi `@Override`.
- `super.method()` untuk memanggil versi milik induk.
- Perbedaan *overloading* dan *overriding*.

**Memahami (20')** — Demo `suara()` pada Hewan, Kucing, dan Anjing.

**Mengaplikasi (40')** — Siswa membuat method `hitungGaji()` yang di-override pada subclass Karyawan (tunjangan berbeda).

**Merefleksi (10')** — "Apa yang terjadi jika @Override salah tulis nama method?"

**Asesmen:** kode dan kuis MPI.

#### Pertemuan 11 — Polimorfisme
**TP:** PBO.11

**Pemantik:** "Satu tombol 'serang', tetapi tiap karakter menyerang dengan caranya sendiri."

**Materi (acuan MPI)**
- Polimorfisme = satu antarmuka, banyak bentuk.
- Variabel bertipe induk dapat menampung objek anak: `Hewan h = new Kucing();`.
- Method yang dijalankan sesuai objek aslinya (*dynamic binding*).
- Memproses banyak objek berbeda dalam satu perulangan.

**Memahami (20')** — Demo array `Hewan[]` yang berisi berbagai hewan, dipanggil dengan `suara()`.

**Mengaplikasi (40')** — Gim teks mini: array `Karakter[]` (Ksatria, Penyihir, Pemanah), masing-masing dengan `serang()` yang berbeda.

**Merefleksi (10')** — "Bagaimana polimorfisme memudahkan menambah karakter baru?"

**Asesmen:** kode dan **sumatif lingkup materi 2** (PBO.7–PBO.11): tes 10 soal dan praktik "Gim Teks Karakter".

#### Pertemuan 12 — Abstract Class
**TP:** PBO.12

**Pemantik:** "Pernahkah kamu melihat 'Hewan' yang bukan hewan tertentu?"

**Materi (acuan MPI)**
- *Abstraksi* = menampilkan yang penting dan menyembunyikan detail.
- `abstract class Bentuk { abstract double luas(); }` tidak bisa dibuat objeknya.
- Subclass wajib mengimplementasikan method abstract.

**Memahami (20')** — Demo `Bentuk` → `Persegi`, `Lingkaran`.

**Mengaplikasi (40')** — Siswa membuat abstract class `Pembayaran` → `Tunai`, `QRIS`, `Transfer`, masing-masing dengan `proses()`.

**Merefleksi (10')** — "Kapan sebuah class sebaiknya dibuat abstract?"

**Asesmen:** kode program.

#### Pertemuan 13 — Interface
**TP:** PBO.13

**Pemantik:** "Bebek bisa terbang dan berenang, pesawat bisa terbang, kapal bisa berenang. Bagaimana memodelkannya?"

**Materi (acuan MPI)**
- Interface = kontrak berisi method yang wajib dibuat: `interface BisaTerbang { void terbang(); }`.
- `class Bebek implements BisaTerbang, BisaBerenang`: satu class bisa memakai banyak interface.
- Perbandingan abstract class dan interface.

**Memahami (20')** — Siswa mempelajari tabel perbandingan dan contoh kode di MPI.

**Mengaplikasi (40')** — Siswa membuat interface `Diskon` dan `Pajak`, lalu mengimplementasikannya pada class Produk tertentu.

**Merefleksi (10')** — "Mengapa interface disebut kontrak?"

**Asesmen:** kode dan kuis MPI.

#### Pertemuan 14 — Mengelola Banyak Objek (Array dan ArrayList)
**TP:** PBO.14

**Pemantik:** "Bagaimana menyimpan 50 produk di toko?"

**Materi (acuan MPI)**
- Array objek: `Produk[] daftar = new Produk[50];`.
- `ArrayList<Produk>`: `add`, `get`, `remove`, `size`, dan perulangan *for-each*.
- Mencari, menghitung total, dan mencari nilai terbesar dari daftar objek.

**Memahami (20')** — *Live coding* daftar belanja dengan ArrayList.

**Mengaplikasi (40')** — Siswa membuat menu konsol: tambah produk, tampilkan semua, cari, dan hitung total nilai stok.

**Merefleksi (10')** — "Kapan memakai array dan kapan memakai ArrayList?"

**Asesmen:** program menu.

#### Pertemuan 15 — Proyek Mini: Merancang Aplikasi OOP
**TP:** PBO.15

**Pemantik:** "Aplikasi apa yang dibutuhkan kantin, UKS, atau perpustakaan sekolah?"

**Materi (acuan MPI)**
- Langkah merancang:
  1. Tentukan kebutuhan.
  2. Tentukan class beserta atribut dan method.
  3. Tentukan relasi (pewarisan/interface).
  4. Buat diagram class.
- Contoh proyek: kasir kantin, peminjaman buku, data obat UKS, gim teks petualangan.
- Kriteria proyek: minimal 3 class, ada enkapsulasi, pewarisan atau interface, ArrayList, dan menu.

**Memahami (15')** — Siswa mempelajari contoh rancangan proyek di MPI.

**Mengaplikasi (45')** — Berpasangan, siswa memilih proyek, membuat diagram class, lalu mulai membuat kode.

**Merefleksi (10')** — Siswa mengisi daftar periksa kemajuan proyek.

**Asesmen:** rancangan diagram class.

#### Pertemuan 16 — Proyek Mini: Penyelesaian dan Presentasi
**TP:** PBO.16

**Materi (acuan MPI):** tips *debugging* (membaca pesan galat, mencetak nilai), merapikan kode (nama yang jelas, komentar), dan cara mendemokan aplikasi.

**Mengaplikasi (50')** — Siswa menyelesaikan kode, lalu demo 3 menit per pasangan. Teman lain memberi umpan balik.

**Merefleksi (20')** — Siswa merefleksikan pembelajaran PBO satu semester.

**Asesmen:** **sumatif lingkup materi 3** (PBO.12–PBO.16), berupa produk proyek dan presentasi (rubrik di bawah), ditambah tes 10 soal di menu Ujian.

---

## 4. Asesmen

- **Awal:** kuis diagnostik 5 soal (review pemrograman terstruktur) di pertemuan 1.
- **Proses:** kuis MPI, kode harian, dan observasi *pair programming*.
- **Akhir:** 3 sumatif lingkup materi (tes 40% + praktik 60%) dan proyek mini.

**Rubrik proyek (1–4)**

| Kriteria | 4 | 3 | 2 | 1 |
|---|---|---|---|---|
| Program berjalan | Tanpa galat, semua fitur | Galat kecil | Sebagian fitur | Tidak berjalan |
| Penerapan OOP | Class, enkapsulasi, pewarisan/interface, polimorfisme tepat | 3 dari 4 | 2 dari 4 | 1 |
| Kerapian kode | Nama jelas, terstruktur, berkomentar | Cukup rapi | Kurang rapi | Sulit dibaca |
| Presentasi | Jelas, bisa menjelaskan kode | Cukup | Kurang | Tidak bisa |

**Tindak lanjut**
- Nilai < KKTP 75: remedial berupa perbaikan kode pada TP yang belum tercapai.
- Pengayaan: GUI sederhana (Swing) atau mengunggah proyek ke GitHub.

## 5. Daftar Pustaka

- Keputusan Kepala BSKAP No. 046/H/KR/2025 (CP); CP Dasar-dasar Pengembangan Perangkat Lunak dan Gim Fase E.
- Kemendikbudristek. (2022). *Buku Siswa/Guru Dasar-dasar Pengembangan Perangkat Lunak dan Gim Kelas X*.
- Oracle. *The Java Tutorials: Object-Oriented Programming Concepts*. docs.oracle.com/javase/tutorial.
