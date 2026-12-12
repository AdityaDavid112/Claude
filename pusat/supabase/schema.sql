-- =====================================================================
-- Web Pusat Pengajaran SMKS Sentosa — Tahap 1
-- Tabel: kelas, profil (guru & siswa), absensi + keamanan RLS
-- Cara pakai: Supabase → SQL Editor → New query → tempel SELURUH isi file
-- ini → Run. Aman dijalankan ulang (tidak menghapus data).
-- =====================================================================

-- ---------- TABEL ----------
create table if not exists public.kelas (
  id     bigint generated always as identity primary key,
  nama   text not null unique,            -- contoh: X KEP
  mapel  text not null default '',        -- contoh: KKA
  dibuat timestamptz not null default now()
);

create table if not exists public.profil (
  id       uuid primary key references auth.users(id) on delete cascade,
  peran    text not null check (peran in ('guru','siswa')),
  nama     text not null,
  nis      text unique,
  jk       text check (jk in ('L','P')),
  kelas_id bigint references public.kelas(id) on delete set null,
  dibuat   timestamptz not null default now()
);
create index if not exists profil_kelas_idx on public.profil(kelas_id);

create table if not exists public.absensi (
  id         bigint generated always as identity primary key,
  siswa_id   uuid not null references public.profil(id) on delete cascade,
  kelas_id   bigint not null references public.kelas(id) on delete cascade,
  tanggal    date not null,
  status     text not null check (status in ('H','S','I','A')),
  keterangan text not null default '',
  diubah     timestamptz not null default now(),
  unique (siswa_id, tanggal)
);
create index if not exists absensi_kelas_tgl_idx on public.absensi(kelas_id, tanggal);

-- ---------- FUNGSI BANTU ----------
create or replace function public.is_guru()
returns boolean language sql stable security definer set search_path = public as $$
  select exists (select 1 from public.profil where id = auth.uid() and peran = 'guru');
$$;

-- Alamat email "bayangan" untuk login siswa dengan NIS
create or replace function public.email_siswa(p_nis text)
returns text language sql immutable as $$
  select lower(regexp_replace(trim(p_nis), '[^A-Za-z0-9._-]', '', 'g')) || '@siswa.smkssentosa.local';
$$;

-- ---------- RLS (Row Level Security) ----------
alter table public.kelas   enable row level security;
alter table public.profil  enable row level security;
alter table public.absensi enable row level security;

drop policy if exists kelas_baca  on public.kelas;
drop policy if exists kelas_guru  on public.kelas;
drop policy if exists profil_baca on public.profil;
drop policy if exists profil_guru on public.profil;
drop policy if exists absensi_baca on public.absensi;
drop policy if exists absensi_guru on public.absensi;

create policy kelas_baca on public.kelas for select to authenticated using (true);
create policy kelas_guru on public.kelas for all to authenticated
  using (public.is_guru()) with check (public.is_guru());

-- Siswa hanya membaca profilnya sendiri; guru semua
create policy profil_baca on public.profil for select to authenticated
  using (id = auth.uid() or public.is_guru());
create policy profil_guru on public.profil for all to authenticated
  using (public.is_guru()) with check (public.is_guru());

-- Siswa hanya membaca absensinya sendiri; guru semua
create policy absensi_baca on public.absensi for select to authenticated
  using (siswa_id = auth.uid() or public.is_guru());
create policy absensi_guru on public.absensi for all to authenticated
  using (public.is_guru()) with check (public.is_guru());

-- Pengunjung tanpa login tidak boleh apa-apa
revoke all on public.kelas, public.profil, public.absensi from anon;
grant select, insert, update, delete on public.kelas, public.profil, public.absensi to authenticated;

-- ---------- AKUN SISWA (dibuat massal oleh guru) ----------
-- p_data: [{"nis":"123","nama":"Ani","jk":"P","kelas":"X KEP","sandi":"abc123"}, ...]
-- NIS baru  → akun dibuat (sandi wajib, min. 6 karakter)
-- NIS lama  → nama/jk/kelas diperbarui, sandi tidak diubah
create or replace function public.simpan_siswa(p_data jsonb)
returns jsonb language plpgsql security definer set search_path = public as $$
declare
  r jsonb; v_nis text; v_nama text; v_jk text; v_kelas text; v_sandi text;
  v_kelas_id bigint; v_id uuid; v_email text;
  n_baru int := 0; n_ubah int := 0; gagal jsonb := '[]'::jsonb;
begin
  if not public.is_guru() then raise exception 'Hanya guru yang boleh menyimpan siswa'; end if;

  for r in select * from jsonb_array_elements(p_data) loop
    v_nis   := trim(coalesce(r->>'nis',''));
    v_nama  := trim(coalesce(r->>'nama',''));
    v_jk    := nullif(upper(left(trim(coalesce(r->>'jk','')),1)),'');
    v_kelas := upper(regexp_replace(trim(coalesce(r->>'kelas','')), '\s+', ' ', 'g'));
    v_sandi := coalesce(r->>'sandi','');
    if v_jk is not null and v_jk not in ('L','P') then v_jk := null; end if;

    if v_nis = '' or v_nama = '' then
      gagal := gagal || jsonb_build_object('nis', v_nis, 'nama', v_nama, 'alasan', 'NIS/nama kosong');
      continue;
    end if;

    v_kelas_id := null;
    if v_kelas <> '' then
      select id into v_kelas_id from public.kelas where upper(nama) = v_kelas;
      if v_kelas_id is null then
        insert into public.kelas(nama) values (v_kelas) returning id into v_kelas_id;
      end if;
    end if;

    select id into v_id from public.profil where nis = v_nis;
    if v_id is not null then
      update public.profil
         set nama = v_nama, jk = coalesce(v_jk, jk), kelas_id = coalesce(v_kelas_id, kelas_id)
       where id = v_id and peran = 'siswa';
      n_ubah := n_ubah + 1;
      continue;
    end if;

    if length(v_sandi) < 6 then
      gagal := gagal || jsonb_build_object('nis', v_nis, 'nama', v_nama, 'alasan', 'Sandi kurang dari 6 karakter');
      continue;
    end if;

    v_email := public.email_siswa(v_nis);
    if exists (select 1 from auth.users where email = v_email) then
      gagal := gagal || jsonb_build_object('nis', v_nis, 'nama', v_nama, 'alasan', 'Akun dengan NIS ini sudah ada');
      continue;
    end if;

    v_id := gen_random_uuid();
    insert into auth.users (
      instance_id, id, aud, role, email, encrypted_password, email_confirmed_at,
      raw_app_meta_data, raw_user_meta_data, created_at, updated_at,
      confirmation_token, recovery_token, email_change_token_new, email_change,
      email_change_token_current, phone_change_token, reauthentication_token)
    values (
      '00000000-0000-0000-0000-000000000000', v_id, 'authenticated', 'authenticated', v_email,
      extensions.crypt(v_sandi, extensions.gen_salt('bf', 10)), now(),
      '{"provider":"email","providers":["email"]}'::jsonb,
      jsonb_build_object('nama', v_nama, 'nis', v_nis), now(), now(),
      '', '', '', '', '', '', '');

    insert into auth.identities (provider_id, user_id, identity_data, provider, last_sign_in_at, created_at, updated_at)
    values (v_id::text, v_id,
            jsonb_build_object('sub', v_id::text, 'email', v_email, 'email_verified', true),
            'email', now(), now(), now());

    insert into public.profil(id, peran, nama, nis, jk, kelas_id)
    values (v_id, 'siswa', v_nama, v_nis, v_jk, v_kelas_id);
    n_baru := n_baru + 1;
  end loop;

  return jsonb_build_object('baru', n_baru, 'diperbarui', n_ubah, 'gagal', gagal);
end $$;

-- Guru mengganti sandi siswa (misal siswa lupa)
create or replace function public.atur_sandi_siswa(p_siswa uuid, p_sandi text)
returns void language plpgsql security definer set search_path = public as $$
begin
  if not public.is_guru() then raise exception 'Hanya guru'; end if;
  if length(coalesce(p_sandi,'')) < 6 then raise exception 'Sandi minimal 6 karakter'; end if;
  if not exists (select 1 from public.profil where id = p_siswa and peran = 'siswa') then
    raise exception 'Siswa tidak ditemukan';
  end if;
  update auth.users set encrypted_password = extensions.crypt(p_sandi, extensions.gen_salt('bf', 10)),
         updated_at = now() where id = p_siswa;
end $$;

-- Guru menghapus akun siswa (beserta absensinya)
create or replace function public.hapus_siswa(p_siswa uuid)
returns void language plpgsql security definer set search_path = public as $$
begin
  if not public.is_guru() then raise exception 'Hanya guru'; end if;
  if not exists (select 1 from public.profil where id = p_siswa and peran = 'siswa') then
    raise exception 'Siswa tidak ditemukan';
  end if;
  delete from auth.users where id = p_siswa;
end $$;

-- Menjadikan akun (yang dibuat di Authentication → Users) sebagai GURU.
-- Hanya bisa dijalankan dari SQL Editor, tidak dari halaman web.
create or replace function public.jadikan_guru(p_email text, p_nama text)
returns text language plpgsql security definer set search_path = public as $$
declare v_id uuid;
begin
  select id into v_id from auth.users where lower(email) = lower(trim(p_email));
  if v_id is null then return 'GAGAL: email belum ada di Authentication → Users'; end if;
  insert into public.profil(id, peran, nama) values (v_id, 'guru', p_nama)
  on conflict (id) do update set peran = 'guru', nama = excluded.nama;
  return 'OK: ' || p_nama || ' sekarang guru';
end $$;

revoke execute on function public.jadikan_guru(text, text) from public, anon, authenticated;
revoke execute on function public.simpan_siswa(jsonb), public.atur_sandi_siswa(uuid, text),
  public.hapus_siswa(uuid) from public, anon;
grant execute on function public.simpan_siswa(jsonb), public.atur_sandi_siswa(uuid, text),
  public.hapus_siswa(uuid), public.is_guru() to authenticated;
