# Panduan Pasang — Pusat Pengajaran (Apps Script + Google Sheets)

Bagian Apps Script lebih mudah dikerjakan di laptop. Kalau memakai HP, buka Chrome dan aktifkan mode **Situs desktop**.
Waktu yang dibutuhkan ±15 menit, cukup sekali.

## 1. Buat tempat data (Google Sheet)
1. Buka **sheets.new** dengan akun Google Bapak/Ibu.
2. Beri nama, misalnya `Pusat Pengajaran – Data`.
3. **Jangan bagikan** Sheet ini ke siapa pun, karena isinya data siswa.

## 2. Tempel kode server
1. Di Sheet itu, buka menu **Ekstensi → Apps Script**.
2. Hapus semua isi `Kode.gs` (atau `Code.gs`).
3. Buka file `pusat/apps-script/Kode.gs` di GitHub, tekan **Copy raw file**, lalu tempel ke Apps Script.
4. Tekan **Simpan** (ikon disket).

## 3. Jalankan `pasang` (sekali saja)
1. Di atas editor, pilih fungsi **`pasang`**, lalu tekan **Jalankan**.
2. Google akan meminta izin. Pilih **Tinjau izin** → pilih akun → **Advanced/Lanjutan** → **Buka … (tidak aman)** → **Izinkan**.
   Peringatan ini wajar untuk skrip buatan sendiri.
3. Di **Log eksekusi** muncul `KODE PASANG GURU: XXXXXXXX`. Catat kodenya.
4. Kembali ke Sheet. Di bawah muncul lembar baru: Kelas, Siswa, Sesi, Buka, Kemajuan.

## 4. Terapkan sebagai aplikasi web
1. Tekan **Terapkan → Deployment baru**, lalu tekan ikon roda gigi dan pilih **Aplikasi web**.
2. Isi **Jalankan sebagai: Saya** dan **Yang memiliki akses: Siapa saja**.
3. Tekan **Terapkan**, lalu salin **URL aplikasi web** (berakhiran `/exec`).

URL ini **bukan rahasia** dan boleh dikirim ke Claude di chat. Tanpa sandi, orang lain tetap tidak bisa membuka data.

## 5. Hubungkan web ke server
Pilih salah satu:
- **Kirim URL `/exec` ke Claude di chat**, nanti Claude yang memasukkannya. Atau
- Buka `pusat/config.js` di GitHub → ikon pensil → isi `API_URL: 'https://script.google.com/macros/s/…/exec'` → **Commit changes**.

## 6. Buka web (GitHub Pages)
Halaman web ada di repo ini, di cabang yang sedang dikerjakan.
1. Buka repo → **Settings → Pages**.
2. Pilih Source **Deploy from a branch**, lalu pilih cabang yang berisi folder `pusat/`, folder `/ (root)`, lalu **Save**.
   Kalau Pages sudah dipakai cabang `main` untuk presentasi, minta Claude menggabungkan cabang ke `main` lewat pull request.
3. Alamat web: `https://adityadavid112.github.io/Claude/pusat/` (siap 1–2 menit setelah disimpan).

## 7. Uji coba
1. Buka alamat web → pilih **Guru** → **Pertama kali? Buat sandi guru** → isi kode pasang dan buat sandi (minimal 8 karakter).
2. Tekan kartu kelas → **Tambah siswa** → tempel nama (satu per baris, bisa dari kolom Excel) → **Periksa** → **Simpan**.
3. Pilih tab **MPI** → nyalakan saklar Pertemuan 1.
4. **Keluar**, lalu pilih **Siswa** → ketik nama siswa → buat sandi → pilih karakter → beranda → **Belajar** → buka MPI.

## Perawatan
- **Setelah Kode.gs diubah:** Simpan → **Terapkan → Kelola deployment → Edit (pensil) → Versi: Versi baru → Terapkan**. URL tetap sama.
- **Siswa lupa sandi:** di web guru, buka kelas → ⋯ di samping nama siswa → **Atur ulang sandi**. Siswa lalu masuk dan membuat sandi baru.
- **Akun diambil teman** (karena login pertama tanpa kode): lakukan **Atur ulang** untuk siswa itu, lalu minta siswa yang benar segera masuk.
- **Guru lupa sandi:** di Apps Script jalankan fungsi **`lupaSandiGuru`**. Kode baru muncul di Log, lalu buat sandi lagi lewat "Pertama kali".
- **Cadangan data:** di Sheet, pilih **File → Buat salinan** secara berkala, misalnya tiap akhir bulan.

## Untuk pengembang: uji tanpa Google
```
node pusat/uji/tiruan.js 8123      # tiruan server; kode pasang tercetak di konsol
node pusat/uji/e2e.js              # uji alur lengkap dengan Playwright (guru → siswa → MPI)
```
