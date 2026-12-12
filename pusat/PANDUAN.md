# Panduan Pasang — Pusat Pengajaran (Tahap 1)

Semua langkah bisa dari HP (pakai browser Chrome, mode "Situs desktop" bila tombol terlalu kecil).

## 1. Buat proyek Supabase (sekali saja)
1. Buka **supabase.com** → masuk dengan akun Google/GitHub → **New project**.
2. Nama: `pusat-pengajaran`, Region: **Southeast Asia (Singapore)**, buat kata sandi database (simpan baik-baik) → **Create**.

## 2. Pasang database
1. Menu kiri **SQL Editor** → **New query**.
2. Buka file `pusat/supabase/schema.sql` di GitHub → tombol **Copy raw file** → tempel ke SQL Editor → **Run**.
3. Harus muncul "Success". (Boleh dijalankan ulang kapan saja, data tidak hilang.)

## 3. Matikan pendaftaran bebas
**Authentication → Sign In / Providers** (atau *Settings*) → matikan **Allow new users to sign up** → Save.
Akun siswa dibuat guru dari web; orang luar tidak bisa mendaftar.

## 4. Buat akun guru
1. **Authentication → Users → Add user → Create new user**: isi email & sandi Bapak/Ibu, centang **Auto Confirm User**.
2. Kembali ke **SQL Editor**, jalankan (ganti email dan nama):
   ```sql
   select public.jadikan_guru('email-anda@gmail.com', 'Nama Bapak/Ibu');
   ```
   Hasil harus `OK: ... sekarang guru`.

## 5. Hubungkan web ke Supabase
1. Supabase: **Project Settings → API** (atau *Data API*): salin **Project URL** dan kunci **anon public** / **publishable**.
   ⚠️ Jangan pernah menyalin kunci **service_role / secret**.
2. GitHub: buka `pusat/config.js` → ikon pensil (Edit) → isi `SUPABASE_URL` dan `SUPABASE_KEY` → **Commit changes**.

## 6. Aktifkan GitHub Pages
Repo → **Settings → Pages** → Source: *Deploy from a branch* → pilih branch utama, folder `/ (root)` → Save.
Alamat web: `https://adityadavid112.github.io/Claude/pusat/` (muncul 1–2 menit setelah commit).

## 7. Mulai pakai
1. Masuk dengan email guru → menu **Kelas** → **Unduh templat Excel** (kolom NIS, Nama, JK, Kelas) → isi → impor.
2. Setelah impor, **langsung unduh "Daftar akun & sandi"**. Sandi awal tidak bisa dilihat lagi (bisa diatur ulang per siswa).
3. Siswa masuk dengan **NIS + sandi**, lalu boleh mengganti sandi di menu **Akun**.
4. Absensi: menu **Absensi** → pilih kelas & tanggal → semua otomatis H, ketuk S/I/A → **Simpan**.

## Catatan
- Proyek Supabase Free **tertidur setelah 7 hari tidak dipakai** (mis. libur). Bangunkan: dashboard Supabase → proyek → **Restore/Resume**.
- **Cadangan:** Beranda guru → **Unduh cadangan (Excel)**, rutin tiap akhir bulan. Simpan di tempat aman (data pribadi siswa).
- Siswa lupa sandi: **Kelas** → pilih kelas → ketuk nama siswa → **Atur ulang sandi**.
- Siswa naik kelas/pindah: ketuk nama → ganti **Kelas** → Simpan. Atau impor ulang Excel dengan kolom Kelas baru (NIS lama hanya diperbarui).
