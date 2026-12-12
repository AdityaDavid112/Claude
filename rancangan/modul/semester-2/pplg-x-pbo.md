# Modul Ajar & RPP — Pemrograman Berorientasi Objek (PBO)

## Identitas

| | |
|---|---|
| Satuan pendidikan | SMKS Sentosa |
| Kelas / Fase | X PPLG / Fase E |
| Mata pelajaran | Dasar-dasar PPLG, elemen Pemrograman Berorientasi Objek |
| Semester | 2 (Genap) 2026/2027 |
| Alokasi waktu | 16 pertemuan × 2 JP (90 menit) |
| Bahasa pemrograman | **Python** |
| Alat (tanpa komputer) | **Pydroid 3** (Android, gratis, bisa luring) atau **Programiz** (peramban, untuk iPhone) |
| KKTP | 75 |

**Mengapa Python?** Ada tiga alasan:
1. Termasuk bahasa yang paling mudah dibaca dan paling banyak dipakai di dunia (data, KA, web, otomasi).
2. Kodenya pendek dan sedikit simbol (tanpa `{ }` dan `;`), sehingga paling nyaman diketik di HP.
3. Mendukung semua konsep OOP di CP: class, objek, method, package, enkapsulasi, pewarisan, polimorfisme, interface, dan pengatur akses.

## 1. Identifikasi

**Peserta didik**
- Kelas kecil (8 siswa) dan tidak ada komputer: semua praktik memakai HP.
- Di semester 1 mereka sudah belajar algoritma, flowchart, dan pemrograman terstruktur (tipe data, percabangan, perulangan, array/list).
- Kebutuhan:
  - kode pendek per latihan (mudah diketik di HP)
  - contoh yang dekat dengan kehidupan (kasir, data siswa, gim teks)
  - tantangan bertingkat

**Materi:** class dan objek, atribut, method, constructor (`__init__`), pengatur akses (publik, `_protected`, `__private`), enkapsulasi (getter/setter dan `@property`), modul dan package, atribut class dan `@staticmethod`, pewarisan, overriding, polimorfisme, abstract class, interface (ABC).

**DPL:** Penalaran Kritis, Kreativitas, Kemandirian, Kolaborasi.

## 2. Desain Pembelajaran

**CP (Fase E, elemen Pemrograman Berorientasi Objek):** pada akhir fase E, peserta didik mampu melakukan pemrograman berorientasi objek menggunakan class, objek, method, dan package, membedakan berbagai macam access modifier, serta memahami enkapsulasi, interface, pewarisan, dan polymorphism pada pengembangan perangkat lunak sederhana.

**Tujuan Pembelajaran**

| Kode | TP | Pertemuan |
|---|---|---|
| PBO.1 | Membandingkan pemrograman terstruktur dan berorientasi objek | 1 |
| PBO.2 | Membuat class dan objek beserta atributnya | 2 |
| PBO.3 | Membuat dan memanggil method | 3 |
| PBO.4 | Menggunakan constructor `__init__` | 4 |
| PBO.5 | Membedakan tingkat akses: publik, protected (`_`), private (`__`) | 5 |
| PBO.6 | Menerapkan enkapsulasi dengan getter, setter, dan `@property` | 6 |
| PBO.7 | Mengelompokkan kode dengan modul, package, dan import | 7 |
| PBO.8 | Membedakan atribut class dan atribut objek, serta `@staticmethod` | 8 |
| PBO.9 | Menerapkan pewarisan dan `super()` | 9 |
| PBO.10 | Menerapkan overriding method | 10 |
| PBO.11 | Menerapkan polimorfisme | 11 |
| PBO.12 | Menggunakan abstract class (modul `abc`) | 12 |
| PBO.13 | Menggunakan interface dan banyak pewarisan | 13 |
| PBO.14 | Mengelola banyak objek dengan list | 14 |
| PBO.15–16 | Merancang dan membuat aplikasi sederhana berbasis OOP | 15–16 |

**Praktik pedagogis:** penjelasan singkat dengan *live coding* dari HP guru (ditayangkan bila ada proyektor/TV), *pair programming* (satu mengetik, satu memeriksa, bergantian tiap 15 menit), dan PjBL proyek mini.

**Lingkungan:** ruang kelas, HP siswa. Siswa yang tidak membawa HP berpasangan dengan teman.

**Digital:** web pusat (MPI, pengumpulan kode berupa teks atau tangkapan layar), Pydroid 3 / Programiz.

**Kemitraan (opsional):** bila ada alumni yang bekerja di bidang perangkat lunak, bisa diundang berbagi pengalaman.

> **Tips mengetik kode di HP:**
> - Aktifkan baris simbol di keyboard Pydroid 3.
> - Gunakan indentasi 4 spasi.
> - Simpan file tiap selesai latihan.
> - Kode contoh di MPI dibuat pendek dan bisa disalin.

---

## 3. Pengalaman Belajar per Pertemuan

> Awal dan Penutup mengikuti [kegiatan rutin](README.md#kegiatan-rutin-berlaku-di-semua-rpp). Inti = 70 menit.

#### Pertemuan 1 — Dari Terstruktur ke Berorientasi Objek
**TP:** PBO.1

**Pemantik:** "Di gim, ada 100 karakter musuh. Apakah kita menulis 100 kali variabel nyawa, posisi, dan kecepatan?"

**Materi (acuan MPI)**
- Pemrograman terstruktur berfokus pada urutan langkah dan fungsi. OOP berfokus pada **objek** yang memiliki **data (atribut)** dan **perilaku (method)**.
- Analogi:
  - **class** = cetakan kue
  - **objek** = kuenya
- Empat pilar OOP: enkapsulasi, pewarisan, polimorfisme, abstraksi.
- Kelebihan OOP: kode rapi, bisa dipakai ulang, mudah dikembangkan.
- Di Python, semua adalah objek. Contoh: `"halo".upper()` memanggil method milik objek teks.

**Memahami (20')** — Siswa mengamati benda di kelas (HP, kursi), lalu menuliskan atribut dan perilakunya.

**Mengaplikasi (40')** — Siswa membuka Pydroid 3 atau Programiz, lalu menjalankan `print("Halo Dunia")`. Setelah itu mereka membuat tabel atribut dan method untuk 3 objek: Pemain, Produk, Siswa.

**Merefleksi (10')** — "Apa bedanya cara berpikir terstruktur dan objek?"

**Asesmen:** kuis MPI dan tabel objek.

#### Pertemuan 2 — Class, Objek, dan Atribut
**TP:** PBO.2

**Pemantik:** "Apa yang sama dari semua siswa, dan apa yang berbeda?"

**Materi (acuan MPI)**
- Membuat class: `class Siswa:` lalu `pass`.
- Membuat objek: `s1 = Siswa()`, lalu mengisi atribut: `s1.nama = "Rani"`.
- Setiap objek punya nilai atribut sendiri.
- Penamaan:
  - class memakai PascalCase (`DataPasien`)
  - atribut dan variabel memakai snake_case (`nama_obat`)
- Diagram class sederhana: nama class | atribut | method.

**Memahami (20')** — *Live coding* class `Produk` (nama, harga, stok).

**Mengaplikasi (40')** — Berpasangan, siswa membuat class `Pemain` (nama, nyawa, skor), membuat 3 objek, lalu mencetak isinya. Tantangan: menggambar diagram class-nya di kertas.

**Merefleksi (10')** — "Mengapa atribut objek s1 tidak ikut berubah saat s2 diubah?"

**Asesmen:** kode dan keluaran program.

#### Pertemuan 3 — Method
**TP:** PBO.3

**Pemantik:** "Pemain bisa melompat, menyerang, dan bertambah skor. Bagaimana menuliskannya?"

**Materi (acuan MPI)**
- Method = fungsi di dalam class. Parameter pertamanya selalu `self` (objek itu sendiri).
  ```python
  def tambah_skor(self, n):
      self.skor += n
  ```
- Method dengan nilai balik: `return self.harga * jumlah`.
- Memanggil method: `p1.tambah_skor(10)`.

**Memahami (20')** — *Live coding* method `jual(jumlah)` pada `Produk` yang mengurangi stok.

**Mengaplikasi (40')** — Siswa menambahkan 3 method ke `Pemain` (`serang`, `terluka`, `info`), lalu menguji skenario permainan singkat.

**Merefleksi (10')** — "Apa fungsi `self`? Apa yang terjadi jika lupa menulisnya?"

**Asesmen:** kode dan kuis MPI (menebak keluaran).

#### Pertemuan 4 — Constructor `__init__`
**TP:** PBO.4

**Pemantik:** "Mengisi atribut satu per satu itu melelahkan. Adakah cara yang lebih cepat?"

**Materi (acuan MPI)**
- Constructor `__init__` dijalankan otomatis saat objek dibuat:
  ```python
  class Produk:
      def __init__(self, nama, harga, stok=0):
          self.nama = nama
          self.harga = harga
          self.stok = stok
  ```
- Nilai bawaan parameter (`stok=0`) berfungsi seperti beberapa constructor sekaligus.
- Method `__str__` untuk tampilan objek saat dicetak.

**Memahami (20')** — Siswa membandingkan kode tanpa dan dengan `__init__`.

**Mengaplikasi (40')** — Siswa membuat class `Buku` dengan `__init__` dan `__str__`, membuat 5 objek, lalu mencetaknya.

**Merefleksi (10')** — "Apa keuntungan `__init__`?"

**Asesmen:** kode program.

#### Pertemuan 5 — Tingkat Akses (Access Modifier)
**TP:** PBO.5

**Pemantik:** "Bolehkah semua orang mengubah saldo rekeningmu secara langsung?"

**Materi (acuan MPI)**
- Python memakai **aturan penamaan** untuk tingkat akses:
  - `saldo`: **publik**, boleh diakses dari mana saja
  - `_saldo`: **protected**, tanda "untuk dalam class dan turunannya saja"
  - `__saldo`: **private**, nama disamarkan (*name mangling*) sehingga tidak bisa diakses langsung dari luar
- Perbandingan dengan Java (`public`, `protected`, `private`, default) sebagai wawasan.
- Alasan atribut penting dibuat private: menjaga data tetap benar.

**Memahami (20')** — Demo: mengakses `rek.__saldo` dari luar class, lalu membaca pesan galat `AttributeError`.

**Mengaplikasi (40')** — Kuis "galat atau tidak?" (8 potongan kode), lalu siswa memperbaiki class `Rekening`.

**Merefleksi (10')** — "Mengapa pembatasan akses membuat program lebih aman?"

**Asesmen:** kuis MPI dan kode perbaikan.

#### Pertemuan 6 — Enkapsulasi: Getter, Setter, `@property`
**TP:** PBO.6

**Pemantik:** "Bagaimana mencegah stok bernilai minus?"

**Materi (acuan MPI)**
- Enkapsulasi = data disembunyikan (private) dan aksesnya dikontrol lewat method.
- Getter dan setter dengan validasi:
  ```python
  def set_stok(self, s):
      if s >= 0:
          self.__stok = s
  ```
- Cara Python yang ringkas: `@property` dan `@stok.setter`.
- Atribut *read-only*: hanya memiliki property tanpa setter.

**Memahami (20')** — *Live coding* class `Rekening` (setor, tarik dengan validasi saldo).

**Mengaplikasi (40')** — Siswa mengubah `Produk` dan `Pemain` menjadi berenkapsulasi dengan validasi (harga > 0, nyawa 0–100).

**Merefleksi (10')** — "Validasi apa lagi yang dibutuhkan aplikasi nyata?"

**Asesmen:** kode, ditambah **sumatif lingkup materi 1** (PBO.1–PBO.6): tes tertulis 10 soal dan tugas praktik "Class Rekening Bank".

#### Pertemuan 7 — Modul, Package, dan Import
**TP:** PBO.7

**Pemantik:** "Proyek besar punya ratusan class. Bagaimana merapikannya?"

**Materi (acuan MPI)**
- **Modul** = satu file `.py`, misalnya `produk.py`.
- **Package** = folder berisi modul dan file `__init__.py`, misalnya `toko/model/`.
- Cara import: `from toko.produk import Produk` dan `import math`.
- Modul bawaan Python: `math`, `random`, `datetime`.
- Cara membuat folder dan file di Pydroid 3 (menu *Save as* → buat folder).

**Memahami (20')** — Demo membuat folder `toko`, file `produk.py`, dan `main.py` di Pydroid 3.

**Mengaplikasi (40')** — Siswa memakai modul bawaan `random` dan `math` dalam program `Produk`, misalnya diskon acak. Pengguna Pydroid 3 mencoba memisahkan class ke file `produk.py` lalu mengimpornya. Pengguna Programiz cukup mempelajari contohnya di MPI, karena Programiz hanya mendukung satu file.

**Merefleksi (10')** — "Apa keuntungan memisahkan kode ke beberapa file?"

**Asesmen:** program yang berjalan.

#### Pertemuan 8 — Atribut Class dan `@staticmethod`
**TP:** PBO.8

**Pemantik:** "Bagaimana menghitung berapa objek Pemain yang sudah dibuat?"

**Materi (acuan MPI)**
- **Atribut class** dimiliki bersama semua objek. Contoh: `jumlah_pemain = 0` ditulis langsung di dalam class.
- **Atribut objek** dimiliki tiap objek dan dibuat di `__init__` dengan `self.`.
- `@staticmethod` untuk method yang tidak butuh `self`. Contoh: `hitung_pajak(harga)`.
- Konstanta ditulis dengan huruf besar: `PAJAK = 0.11`.

**Memahami (20')** — Demo penghitung objek.

**Mengaplikasi (40')** — Siswa membuat class `Transaksi` dengan nomor otomatis (atribut class) dan method statis untuk menghitung pajak.

**Merefleksi (10')** — "Kapan memakai atribut class dan kapan atribut objek?"

**Asesmen:** kode dan kuis MPI.

#### Pertemuan 9 — Pewarisan (Inheritance)
**TP:** PBO.9

**Pemantik:** "Kucing dan Anjing sama-sama Hewan. Haruskah kita menulis ulang atribut yang sama?"

**Materi (acuan MPI)**
- Class induk dan class anak: `class Kucing(Hewan):`.
- Class anak mewarisi atribut dan method induk, lalu bisa menambah miliknya sendiri.
- `super().__init__(...)` memanggil constructor induk.
- Hubungan "*is-a*" (adalah sebuah).

**Memahami (20')** — Diagram pewarisan `Karyawan` → `Programmer`, `Desainer`.

**Mengaplikasi (40')** — Siswa membuat `Kendaraan` → `Mobil`, `Motor` dengan atribut khusus masing-masing dan memakai `super()`.

**Merefleksi (10')** — "Contoh hubungan is-a lain di sekitar kita?"

**Asesmen:** kode dan diagram.

#### Pertemuan 10 — Overriding Method
**TP:** PBO.10

**Pemantik:** "Semua hewan bersuara, tetapi suaranya berbeda."

**Materi (acuan MPI)**
- *Overriding* = class anak menulis ulang method induk dengan nama yang sama.
- `super().suara()` untuk memanggil versi milik induk.
- Fungsi `isinstance()` dan `issubclass()`.

**Memahami (20')** — Demo `suara()` pada Hewan, Kucing, dan Anjing.

**Mengaplikasi (40')** — Siswa membuat method `hitung_gaji()` yang di-override pada class anak Karyawan (tunjangan berbeda).

**Merefleksi (10')** — "Kapan perlu memanggil versi induk dengan `super()`?"

**Asesmen:** kode dan kuis MPI.

#### Pertemuan 11 — Polimorfisme
**TP:** PBO.11

**Pemantik:** "Satu tombol 'serang', tetapi tiap karakter menyerang dengan caranya sendiri."

**Materi (acuan MPI)**
- Polimorfisme = satu nama method, banyak bentuk perilaku.
- Banyak objek berbeda diproses dalam satu perulangan:
  ```python
  for k in daftar_karakter:
      k.serang()
  ```
- *Duck typing*: Python cukup melihat apakah objek punya method tersebut.

**Memahami (20')** — Demo list hewan yang dipanggil dengan `suara()`.

**Mengaplikasi (40')** — Gim teks mini: list karakter (Ksatria, Penyihir, Pemanah), masing-masing dengan `serang()` yang berbeda.

**Merefleksi (10')** — "Bagaimana polimorfisme memudahkan menambah karakter baru?"

**Asesmen:** kode dan **sumatif lingkup materi 2** (PBO.7–PBO.11): tes 10 soal dan praktik "Gim Teks Karakter".

#### Pertemuan 12 — Abstract Class
**TP:** PBO.12

**Pemantik:** "Pernahkah kamu melihat 'Hewan' yang bukan hewan tertentu?"

**Materi (acuan MPI)**
- *Abstraksi* = menampilkan yang penting dan menyembunyikan detail.
- Abstract class di Python memakai modul `abc`:
  ```python
  from abc import ABC, abstractmethod
  class Bentuk(ABC):
      @abstractmethod
      def luas(self): pass
  ```
- Abstract class tidak bisa dibuat objeknya, dan class anak wajib membuat method abstraknya.

**Memahami (20')** — Demo `Bentuk` → `Persegi`, `Lingkaran`.

**Mengaplikasi (40')** — Siswa membuat abstract class `Pembayaran` → `Tunai`, `QRIS`, `Transfer`, masing-masing dengan `proses()`.

**Merefleksi (10')** — "Kapan sebuah class sebaiknya dibuat abstract?"

**Asesmen:** kode program.

#### Pertemuan 13 — Interface
**TP:** PBO.13

**Pemantik:** "Bebek bisa terbang dan berenang, pesawat bisa terbang, kapal bisa berenang. Bagaimana memodelkannya?"

**Materi (acuan MPI)**
- **Interface** = kontrak berisi daftar method yang wajib dibuat. Di Python, interface dibuat dengan abstract class yang **hanya berisi method abstrak**. Contoh: `class BisaTerbang(ABC)` dengan method abstrak `terbang`.
- Satu class bisa memakai banyak interface: `class Bebek(BisaTerbang, BisaBerenang):`.
- Perbandingan abstract class (boleh ada isi) dan interface (hanya kontrak).

**Memahami (20')** — Siswa mempelajari tabel perbandingan dan contoh kode di MPI.

**Mengaplikasi (40')** — Siswa membuat interface `Diskon` dan `Pajak`, lalu mengimplementasikannya pada class produk tertentu.

**Merefleksi (10')** — "Mengapa interface disebut kontrak?"

**Asesmen:** kode dan kuis MPI.

#### Pertemuan 14 — Mengelola Banyak Objek dengan List
**TP:** PBO.14

**Pemantik:** "Bagaimana menyimpan 50 produk di toko?"

**Materi (acuan MPI)**
- List objek: `daftar = []`, lalu `daftar.append(Produk(...))`.
- Menampilkan isi, mencari berdasarkan nama, menghapus, menghitung total, dan mencari nilai terbesar.
- Mengurutkan objek: `sorted(daftar, key=lambda p: p.harga)`.
- Menu konsol dengan `while True` dan `input()`.

**Memahami (20')** — *Live coding* daftar belanja.

**Mengaplikasi (40')** — Siswa membuat menu: tambah produk, tampilkan semua, cari, dan total nilai stok.

**Merefleksi (10')** — "Bagian mana dari program yang paling sulit diketik di HP? Bagaimana menyederhanakannya?"

**Asesmen:** program menu.

#### Pertemuan 15 — Proyek Mini: Merancang Aplikasi OOP
**TP:** PBO.15

**Pemantik:** "Aplikasi apa yang dibutuhkan kantin, UKS, atau perpustakaan sekolah?"

**Materi (acuan MPI)**
- Langkah merancang:
  1. Tentukan kebutuhan.
  2. Tentukan class beserta atribut dan method.
  3. Tentukan relasi (pewarisan atau interface).
  4. Buat diagram class di kertas.
- Contoh proyek: kasir kantin, peminjaman buku, data obat UKS, gim teks petualangan.
- Kriteria proyek: minimal 3 class, ada enkapsulasi, pewarisan atau interface, list objek, dan menu.

**Memahami (15')** — Siswa mempelajari contoh rancangan proyek di MPI.

**Mengaplikasi (45')** — Berpasangan, siswa memilih proyek, menggambar diagram class, lalu mulai mengode di Pydroid 3.

**Merefleksi (10')** — Siswa mengisi daftar periksa kemajuan proyek.

**Asesmen:** rancangan diagram class.

#### Pertemuan 16 — Proyek Mini: Penyelesaian dan Presentasi
**TP:** PBO.16

**Materi (acuan MPI):** tips *debugging* (membaca pesan galat dan nomor baris, mencetak nilai), merapikan kode (nama yang jelas, komentar), dan cara mendemokan aplikasi dari HP.

**Mengaplikasi (50')** — Siswa menyelesaikan kode, lalu demo 3 menit per pasangan. Teman lain memberi umpan balik.

**Merefleksi (20')** — Siswa merefleksikan pembelajaran PBO satu semester.

**Asesmen:** **sumatif lingkup materi 3** (PBO.12–PBO.16), berupa produk proyek dan presentasi, ditambah tes 10 soal di menu Ujian.

---

## 4. Asesmen

- **Awal:** kuis diagnostik 5 soal (review pemrograman terstruktur) di pertemuan 1.
- **Proses:** kuis MPI, kode harian, dan observasi *pair programming*.
- **Akhir:** 3 sumatif lingkup materi (tes 40% + praktik 60%), termasuk proyek mini.

**Rubrik proyek (1–4)**

| Kriteria | 4 | 3 | 2 | 1 |
|---|---|---|---|---|
| Program berjalan | Tanpa galat, semua fitur | Galat kecil | Sebagian fitur | Tidak berjalan |
| Penerapan OOP | Class, enkapsulasi, pewarisan/interface, polimorfisme tepat | 3 dari 4 | 2 dari 4 | 1 |
| Kerapian kode | Nama jelas, terstruktur, berkomentar | Cukup rapi | Kurang rapi | Sulit dibaca |
| Presentasi | Jelas, bisa menjelaskan kode | Cukup | Kurang | Tidak bisa |

**Tindak lanjut**
- Nilai < KKTP 75: remedial berupa perbaikan kode pada TP yang belum tercapai.
- Pengayaan: gim sederhana dengan modul `random` atau `turtle` (didukung Pydroid 3).

## 5. Daftar Pustaka

- Keputusan Kepala BSKAP No. 046/H/KR/2025 (CP); CP Dasar-dasar Pengembangan Perangkat Lunak dan Gim Fase E.
- Kemendikbudristek. (2022). *Buku Siswa/Guru Dasar-dasar Pengembangan Perangkat Lunak dan Gim Kelas X*.
- Python Software Foundation. *The Python Tutorial: Classes*. docs.python.org/3/tutorial/classes.html.
