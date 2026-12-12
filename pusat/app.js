// Pusat Pengajaran SMKS Sentosa — Tahap 1 (login, kelas & siswa, absensi, dashboard)
import { createClient } from 'https://cdn.jsdelivr.net/npm/@supabase/supabase-js@2/+esm';

const K = window.KONFIG || {};
const DOMAIN_SISWA = '@siswa.smkssentosa.local';   // harus sama dengan fungsi email_siswa() di schema.sql
const XLSX_URL = 'https://cdn.sheetjs.com/xlsx-0.20.3/package/xlsx.mjs';
const $isi = document.getElementById('isi');
const STATUS = { H: 'Hadir', S: 'Sakit', I: 'Izin', A: 'Alpa' };
const BULAN = ['Januari','Februari','Maret','April','Mei','Juni','Juli','Agustus','September','Oktober','November','Desember'];

let sb = null, saya = null, belumSimpan = false;

// ---------- utilitas ----------
const esc = s => String(s ?? '').replace(/[&<>"']/g, c => ({ '&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;' }[c]));
const hariIni = () => { const d = new Date(); return new Date(d - d.getTimezoneOffset() * 6e4).toISOString().slice(0, 10); };
const bulanIni = () => hariIni().slice(0, 7);
const rentangBulan = ym => { const [y, m] = ym.split('-').map(Number); return [`${ym}-01`, `${ym}-${String(new Date(y, m, 0).getDate()).padStart(2, '0')}`]; };
const fmtTgl = t => { const [y, m, d] = t.split('-'); return `${+d} ${BULAN[m - 1].slice(0, 3)} ${y}`; };
const persen = (h, n) => n ? Math.round(h / n * 100) + '%' : '–';
const normNis = v => String(v ?? '').trim().replace(/\.0+$/, '');
const emailDariNis = nis => normNis(nis).replace(/[^A-Za-z0-9._-]/g, '').toLowerCase() + DOMAIN_SISWA;
function sandiAcak(n = 6) {
  const h = 'abcdefghjkmnpqrstuvwxyz23456789', a = crypto.getRandomValues(new Uint32Array(n));
  return [...a].map(x => h[x % h.length]).join('');
}
function pesan(t, lama = 2500) {
  const el = document.getElementById('pesan'); el.textContent = t; el.classList.add('tampil');
  clearTimeout(pesan.t); pesan.t = setTimeout(() => el.classList.remove('tampil'), lama);
}
function cek({ data, error }) { if (error) throw error; return data; }
async function ambilSemua(buat) {           // mengambil > 1000 baris secara bertahap
  const hasil = [];
  for (let i = 0; ; i += 1000) {
    const d = cek(await buat().range(i, i + 999));
    hasil.push(...d); if (d.length < 1000) return hasil;
  }
}
let _xlsx; const xlsx = async () => (_xlsx ||= await import(XLSX_URL));
async function unduhExcel(namaFile, lembar) {   // lembar: {NamaSheet: [[...baris]]}
  const X = await xlsx(), wb = X.utils.book_new();
  for (const [n, rows] of Object.entries(lembar)) X.utils.book_append_sheet(wb, X.utils.aoa_to_sheet(rows), n.slice(0, 31));
  X.writeFile(wb, namaFile);
}
const param = () => Object.fromEntries(new URLSearchParams(location.hash.split('?')[1] || ''));
const pilihanKelas = (daftar, pilih, kosong) =>
  (kosong ? `<option value="">${kosong}</option>` : '') +
  daftar.map(k => `<option value="${k.id}" ${String(k.id) === String(pilih) ? 'selected' : ''}>${esc(k.nama)}${k.mapel ? ' · ' + esc(k.mapel) : ''}</option>`).join('');
const kelasValid = (kelas, id) => kelas.some(k => String(k.id) === String(id)) ? id : kelas[0].id;
const ambilKelas = async () => cek(await sb.from('kelas').select('*').order('nama'));
const ambilSiswa = async kelasId => cek(await sb.from('profil').select('id,nama,nis,jk,kelas_id')
  .eq('peran', 'siswa').eq('kelas_id', kelasId).order('nama'));

// ---------- mulai ----------
async function mulai() {
  if (!K.SUPABASE_URL || K.SUPABASE_URL.includes('ISI-PROYEK')) {
    $isi.innerHTML = `<div class="kartu login"><h1>Belum disiapkan</h1><p>Isi <b>config.js</b> dengan URL proyek dan kunci publik Supabase. Lihat <b>PANDUAN.md</b>.</p></div>`;
    return;
  }
  sb = createClient(K.SUPABASE_URL, K.SUPABASE_KEY);
  sb.auth.onAuthStateChange(ev => { if (ev === 'SIGNED_OUT') { saya = null; tampilLogin(); } });
  document.getElementById('keluar').onclick = async () => { if (await bolehPindah()) await sb.auth.signOut(); };
  window.addEventListener('hashchange', rute);
  window.addEventListener('beforeunload', e => { if (belumSimpan) e.preventDefault(); });
  const { data: { session } } = await sb.auth.getSession();
  session ? await masuk(session.user) : tampilLogin();
}

function tampilLogin() {
  document.getElementById('atas').hidden = document.getElementById('menu').hidden = true;
  $isi.innerHTML = `<form class="kartu login" id="fLogin">
    <h1>Pusat Pengajaran</h1><p class="ket">${esc(K.NAMA_SEKOLAH || '')}</p>
    <label>NIS (siswa) atau email (guru)</label><input id="lId" autocomplete="username" required>
    <label>Kata sandi</label><input id="lSandi" type="password" autocomplete="current-password" required>
    <p><button class="lebar" id="lBtn">Masuk</button></p>
    <p class="ket">Lupa sandi? Siswa minta guru mengatur ulang.</p></form>`;
  document.getElementById('fLogin').onsubmit = async e => {
    e.preventDefault();
    const id = document.getElementById('lId').value.trim(), btn = document.getElementById('lBtn');
    btn.disabled = true; btn.textContent = 'Memeriksa…';
    const { data, error } = await sb.auth.signInWithPassword({
      email: id.includes('@') ? id : emailDariNis(id), password: document.getElementById('lSandi').value });
    if (error) { btn.disabled = false; btn.textContent = 'Masuk'; pesan('NIS/email atau kata sandi salah'); return; }
    location.hash = ''; await masuk(data.user);
  };
}

async function masuk(user) {
  const { data, error } = await sb.from('profil').select('*, kelas(nama,mapel)').eq('id', user.id).maybeSingle();
  if (error || !data) {
    $isi.innerHTML = `<div class="kartu login"><h1>Akun belum terdaftar</h1><p>Akun ini belum punya peran guru/siswa. Hubungi guru.</p><button id="kl">Keluar</button></div>`;
    document.getElementById('kl').onclick = () => sb.auth.signOut(); return;
  }
  saya = data;
  document.getElementById('atas').hidden = document.getElementById('menu').hidden = false;
  document.getElementById('namaPengguna').textContent = saya.nama + (saya.kelas ? ' · ' + saya.kelas.nama : '');
  rute();
}

const MENU = {
  guru: [['dashboard', '🏠', 'Beranda'], ['absensi', '✅', 'Absensi'], ['rekap', '📊', 'Rekap'], ['kelas', '👥', 'Kelas'], ['akun', '⚙️', 'Akun']],
  siswa: [['beranda', '🏠', 'Beranda'], ['kehadiran', '📅', 'Kehadiran'], ['akun', '⚙️', 'Akun']]
};
const HALAMAN = {
  guru: { dashboard: hDashboard, absensi: hAbsensi, rekap: hRekap, kelas: hKelas, akun: hAkun },
  siswa: { beranda: hBeranda, kehadiran: hKehadiran, akun: hAkun }
};
async function bolehPindah() {
  if (!belumSimpan || confirm('Absensi belum disimpan. Tinggalkan halaman?')) { belumSimpan = false; return true; }
  return false;
}
let halSebelum = location.hash;
async function rute() {
  if (!saya) return;
  if (belumSimpan && location.hash !== halSebelum) {
    if (!confirm('Absensi belum disimpan. Tinggalkan halaman?')) { history.replaceState(null, '', halSebelum); return; }
    belumSimpan = false;
  }
  halSebelum = location.hash;
  const menu = MENU[saya.peran], nama = location.hash.slice(1).split('?')[0];
  const hal = HALAMAN[saya.peran][nama] ? nama : menu[0][0];
  document.getElementById('menu').innerHTML = menu.map(([h, i, t]) =>
    `<a href="#${h}" class="${h === hal ? 'aktif' : ''}"><span>${i}</span>${t}</a>`).join('');
  $isi.innerHTML = '<p class="muat">Memuat…</p>';
  try { await HALAMAN[saya.peran][hal](); }
  catch (e) { console.error(e); $isi.innerHTML = `<div class="kartu"><b>Gagal memuat.</b><p class="ket">${esc(e.message)}</p><button onclick="location.reload()">Coba lagi</button></div>`; }
}

// ================= GURU =================
async function hDashboard() {
  const t = hariIni(), [d1, d2] = rentangBulan(bulanIni());
  const [kelas, siswa, absHari, absBulan] = await Promise.all([
    ambilKelas(),
    ambilSemua(() => sb.from('profil').select('id,nama,kelas_id').eq('peran', 'siswa')),
    ambilSemua(() => sb.from('absensi').select('kelas_id,status').eq('tanggal', t)),
    ambilSemua(() => sb.from('absensi').select('siswa_id,status').gte('tanggal', d1).lte('tanggal', d2))
  ]);
  const nH = absBulan.filter(a => a.status === 'H').length;
  const alpa = {}; absBulan.forEach(a => { if (a.status === 'A') alpa[a.siswa_id] = (alpa[a.siswa_id] || 0) + 1; });
  const namaSiswa = Object.fromEntries(siswa.map(s => [s.id, s]));
  const namaKelas = Object.fromEntries(kelas.map(k => [k.id, k.nama]));
  const perhatian = Object.entries(alpa).filter(([, n]) => n >= 3).sort((a, b) => b[1] - a[1]);
  $isi.innerHTML = `<h1>Selamat datang, ${esc(saya.nama)}</h1>
    <div class="grid">
      <div class="kartu"><div class="angka">${kelas.length}</div><div class="ket">Kelas</div></div>
      <div class="kartu"><div class="angka">${siswa.length}</div><div class="ket">Siswa</div></div>
      <div class="kartu"><div class="angka">${persen(nH, absBulan.length)}</div><div class="ket">Kehadiran ${BULAN[+d1.slice(5, 7) - 1]}</div></div>
    </div>
    <h2>Absensi hari ini · ${fmtTgl(t)}</h2>
    <div class="kartu">${kelas.length ? kelas.map(k => {
      const n = siswa.filter(s => s.kelas_id === k.id).length, a = absHari.filter(x => x.kelas_id === k.id);
      return `<div class="siswa"><div class="nm"><b>${esc(k.nama)}</b><small>${esc(k.mapel)} · ${n} siswa</small></div>
        ${a.length ? `<span class="lencana">H ${a.filter(x => x.status === 'H').length}/${a.length}</span>` : '<span class="lencana belum">Belum</span>'}
        <a class="tombol" href="#absensi?k=${k.id}">Isi</a></div>`;
    }).join('') : '<p class="ket">Belum ada kelas. Buka menu <b>Kelas</b> untuk menambah kelas dan mengimpor siswa.</p>'}</div>
    <h2>Perlu perhatian (alpa ≥ 3 kali bulan ini)</h2>
    <div class="kartu">${perhatian.length ? perhatian.map(([id, n]) => `<div class="siswa"><div class="nm"><b>${esc(namaSiswa[id]?.nama)}</b>
      <small>${esc(namaKelas[namaSiswa[id]?.kelas_id] || '')}</small></div><span class="b-A">${n}× A</span></div>`).join('') : '<p class="ket">Tidak ada.</p>'}</div>
    <h2>Cadangan data</h2>
    <div class="kartu"><p class="ket">Unduh semua data kelas, siswa, dan absensi ke Excel. Lakukan rutin (misalnya tiap akhir bulan) dan simpan di tempat aman — berisi data pribadi siswa.</p>
      <button id="cadangan">Unduh cadangan (Excel)</button></div>`;
  document.getElementById('cadangan').onclick = unduhCadangan;
}

async function unduhCadangan() {
  pesan('Menyiapkan cadangan…');
  const [kelas, siswa, abs] = await Promise.all([ambilKelas(),
    ambilSemua(() => sb.from('profil').select('id,nis,nama,jk,kelas_id').eq('peran', 'siswa').order('nama')),
    ambilSemua(() => sb.from('absensi').select('siswa_id,kelas_id,tanggal,status,keterangan').order('tanggal'))]);
  const kn = Object.fromEntries(kelas.map(k => [k.id, k.nama])), sn = Object.fromEntries(siswa.map(s => [s.id, s]));
  await unduhExcel(`cadangan-pusat-pengajaran-${hariIni()}.xlsx`, {
    Kelas: [['Kelas', 'Mapel'], ...kelas.map(k => [k.nama, k.mapel])],
    Siswa: [['NIS', 'Nama', 'JK', 'Kelas'], ...siswa.map(s => [s.nis, s.nama, s.jk || '', kn[s.kelas_id] || ''])],
    Absensi: [['Tanggal', 'NIS', 'Nama', 'Kelas', 'Status', 'Keterangan'],
      ...abs.map(a => [a.tanggal, sn[a.siswa_id]?.nis, sn[a.siswa_id]?.nama, kn[a.kelas_id], a.status, a.keterangan])]
  });
}

async function hAbsensi() {
  const p = param(), kelas = await ambilKelas();
  if (!kelas.length) { $isi.innerHTML = '<div class="kartu">Belum ada kelas. Tambahkan di menu <a href="#kelas">Kelas</a>.</div>'; return; }
  const kId = p.k || kelasValid(kelas, localStorage.getItem('kelasTerakhir')), tgl = p.t || hariIni();
  $isi.innerHTML = `<h1>Absensi</h1><div class="kartu baris">
      <div><label>Kelas</label><select id="aK">${pilihanKelas(kelas, kId)}</select></div>
      <div><label>Tanggal</label><input id="aT" type="date" value="${tgl}"></div></div>
    <div id="aDaftar"><p class="muat">Memuat…</p></div>`;
  const ganti = () => { location.hash = `absensi?k=${aK.value}&t=${aT.value}`; };
  const aK = document.getElementById('aK'), aT = document.getElementById('aT');
  aK.onchange = aT.onchange = ganti;
  localStorage.setItem('kelasTerakhir', kId);

  const [siswa, ada] = await Promise.all([ambilSiswa(kId),
    sb.from('absensi').select('siswa_id,status,keterangan').eq('kelas_id', kId).eq('tanggal', tgl).then(cek)]);
  const box = document.getElementById('aDaftar');
  if (!siswa.length) { box.innerHTML = '<div class="kartu">Kelas ini belum punya siswa.</div>'; return; }
  const peta = Object.fromEntries(ada.map(a => [a.siswa_id, a]));
  const data = siswa.map(s => ({ id: s.id, st: peta[s.id]?.status || 'H', kt: peta[s.id]?.keterangan || '' }));
  const sudahAda = ada.length > 0;
  box.innerHTML = `<div class="kartu">
      <div class="baris" style="margin-bottom:6px"><span class="ket">${sudahAda ? 'Sudah tersimpan — boleh diubah.' : 'Belum diisi. Semua otomatis <b>H</b>, ketuk S/I/A untuk yang tidak hadir.'}</span>
      <button class="abu" id="semuaH">Semua H</button></div>
      ${siswa.map((s, i) => `<div class="siswa" data-i="${i}"><div class="nm"><b>${i + 1}. ${esc(s.nama)}</b><small>${esc(s.nis)}</small>
        <input class="kt" placeholder="Keterangan (opsional)" value="${esc(data[i].kt)}" ${data[i].st === 'H' ? 'hidden' : ''}></div>
        <div class="st">${Object.keys(STATUS).map(x => `<button data-s="${x}" class="${data[i].st === x ? 'on' : ''}" aria-label="${STATUS[x]}">${x}</button>`).join('')}</div></div>`).join('')}
      ${sudahAda ? '<p><button class="tipis" id="hapusTgl" style="color:var(--A)">Hapus absensi tanggal ini</button></p>' : ''}
    </div>
    <div class="bawah"><span class="ringkas" id="ringkas"></span><button id="simpan">Simpan</button></div>`;
  const ringkas = () => {
    const c = { H: 0, S: 0, I: 0, A: 0 }; data.forEach(d => c[d.st]++);
    document.getElementById('ringkas').innerHTML = Object.keys(c).map(x => `<span class="b-${x}">${x} ${c[x]}</span>`).join(' · ') +
      (belumSimpan || !sudahAda ? ' <small class="ket">· belum disimpan</small>' : '');
  };
  const ubah = () => { belumSimpan = true; ringkas(); };
  box.querySelectorAll('.siswa').forEach(row => {
    const i = +row.dataset.i, kt = row.querySelector('.kt');
    row.querySelectorAll('.st button').forEach(b => b.onclick = () => {
      data[i].st = b.dataset.s;
      row.querySelectorAll('.st button').forEach(x => x.classList.toggle('on', x === b));
      kt.hidden = data[i].st === 'H'; ubah();
    });
    kt.oninput = () => { data[i].kt = kt.value; ubah(); };
  });
  document.getElementById('semuaH').onclick = () => {
    data.forEach(d => d.st = 'H');
    box.querySelectorAll('.st button').forEach(b => b.classList.toggle('on', b.dataset.s === 'H'));
    box.querySelectorAll('.kt').forEach(k => k.hidden = true); ubah();
  };
  document.getElementById('simpan').onclick = async e => {
    e.target.disabled = true;
    try {
      cek(await sb.from('absensi').upsert(data.map(d => ({ siswa_id: d.id, kelas_id: +kId, tanggal: tgl, status: d.st,
        keterangan: d.st === 'H' ? '' : d.kt.trim(), diubah: new Date().toISOString() })), { onConflict: 'siswa_id,tanggal' }));
      belumSimpan = false; pesan('Absensi tersimpan ✓'); rute();
    } catch (err) { pesan('Gagal menyimpan: ' + err.message, 5000); e.target.disabled = false; }
  };
  const hapus = document.getElementById('hapusTgl');
  if (hapus) hapus.onclick = async () => {
    if (!confirm(`Hapus semua absensi kelas ini tanggal ${fmtTgl(tgl)}?`)) return;
    cek(await sb.from('absensi').delete().eq('kelas_id', kId).eq('tanggal', tgl));
    belumSimpan = false; pesan('Dihapus'); rute();
  };
  ringkas();
}

async function hRekap() {
  const p = param(), kelas = await ambilKelas();
  if (!kelas.length) { $isi.innerHTML = '<div class="kartu">Belum ada kelas.</div>'; return; }
  const kId = p.k || kelasValid(kelas, localStorage.getItem('kelasTerakhir')), bln = p.b || bulanIni();
  const [d1, d2] = rentangBulan(bln), namaK = kelas.find(k => String(k.id) === String(kId))?.nama || '';
  const [siswa, abs] = await Promise.all([ambilSiswa(kId),
    ambilSemua(() => sb.from('absensi').select('siswa_id,tanggal,status').eq('kelas_id', kId).gte('tanggal', d1).lte('tanggal', d2))]);
  const tanggal = [...new Set(abs.map(a => a.tanggal))].sort();
  const peta = {}; abs.forEach(a => (peta[a.siswa_id] ||= {})[a.tanggal] = a.status);
  const baris = siswa.map((s, i) => {
    const c = { H: 0, S: 0, I: 0, A: 0 }; tanggal.forEach(t => peta[s.id]?.[t] && c[peta[s.id][t]]++);
    return { no: i + 1, s, c, tot: c.H + c.S + c.I + c.A };
  });
  $isi.innerHTML = `<h1>Rekap Absensi</h1><div class="kartu baris">
      <div><label>Kelas</label><select id="rK">${pilihanKelas(kelas, kId)}</select></div>
      <div><label>Bulan</label><input id="rB" type="month" value="${bln}"></div>
      <button id="rX">Unduh Excel</button></div>
    <p class="ket">${tanggal.length} pertemuan · geser tabel ke samping untuk melihat tanggal.</p>
    <div class="tabel"><table><thead><tr><th>No</th><th>Nama</th>${tanggal.map(t => `<th class="c">${+t.slice(8)}</th>`).join('')}
      <th class="c">H</th><th class="c">S</th><th class="c">I</th><th class="c">A</th><th class="c">%H</th></tr></thead><tbody>
      ${baris.map(b => `<tr><td>${b.no}</td><td>${esc(b.s.nama)}</td>${tanggal.map(t => { const x = peta[b.s.id]?.[t] || ''; return `<td class="c b-${x}">${x || '·'}</td>`; }).join('')}
        <td class="c">${b.c.H}</td><td class="c">${b.c.S}</td><td class="c">${b.c.I}</td><td class="c">${b.c.A}</td><td class="c">${persen(b.c.H, b.tot)}</td></tr>`).join('')
      || `<tr><td colspan="${7 + tanggal.length}" class="ket">Tidak ada siswa.</td></tr>`}</tbody></table></div>`;
  const ganti = () => { localStorage.setItem('kelasTerakhir', rK.value); location.hash = `rekap?k=${rK.value}&b=${rB.value}`; };
  const rK = document.getElementById('rK'), rB = document.getElementById('rB');
  rK.onchange = rB.onchange = ganti;
  document.getElementById('rX').onclick = () => {
    const [y, m] = bln.split('-');
    unduhExcel(`absensi-${namaK.replace(/\s+/g, '_')}-${bln}.xlsx`, { [`Absensi ${namaK}`]: [
      [`Rekap Absensi ${namaK} — ${BULAN[m - 1]} ${y}`], [],
      ['No', 'NIS', 'Nama', ...tanggal.map(t => fmtTgl(t)), 'H', 'S', 'I', 'A', '% Hadir'],
      ...baris.map(b => [b.no, b.s.nis, b.s.nama, ...tanggal.map(t => peta[b.s.id]?.[t] || ''), b.c.H, b.c.S, b.c.I, b.c.A,
        b.tot ? Math.round(b.c.H / b.tot * 100) : ''])] });
  };
}

async function hKelas() {
  const p = param();
  if (p.k) return hKelasDetail(p.k);
  const [kelas, siswa] = await Promise.all([ambilKelas(),
    ambilSemua(() => sb.from('profil').select('kelas_id').eq('peran', 'siswa'))]);
  $isi.innerHTML = `<h1>Kelas & Siswa</h1>
    <div class="kartu">${kelas.map(k => `<a class="siswa" style="color:inherit;text-decoration:none" href="#kelas?k=${k.id}">
      <div class="nm"><b>${esc(k.nama)}</b><small>${esc(k.mapel || 'mapel belum diisi')}</small></div>
      <span class="lencana">${siswa.filter(s => s.kelas_id === k.id).length} siswa</span> ›</a>`).join('') || '<p class="ket">Belum ada kelas.</p>'}</div>
    <details class="kartu"><summary>+ Tambah kelas</summary>
      <div class="baris"><div><label>Nama kelas</label><input id="kN" placeholder="X KEP"></div>
      <div><label>Mapel</label><input id="kM" placeholder="KKA"></div><button id="kT">Tambah</button></div></details>
    ${formImpor(kelas)}`;
  document.getElementById('kT').onclick = async () => {
    const nama = kN.value.trim().toUpperCase().replace(/\s+/g, ' '), mapel = kM.value.trim();
    if (!nama) return pesan('Isi nama kelas');
    const { error } = await sb.from('kelas').insert({ nama, mapel });
    if (error) return pesan(error.code === '23505' ? 'Kelas sudah ada' : error.message, 4000);
    pesan('Kelas ditambahkan'); rute();
  };
  const kN = document.getElementById('kN'), kM = document.getElementById('kM');
  pasangImpor();
}

function formImpor(kelas, kunciKelas) {
  return `<details class="kartu" ${kunciKelas ? '' : 'open'}><summary>📥 Impor siswa dari Excel</summary>
    <p class="ket">Kolom yang dibaca: <b>NIS</b>, <b>Nama</b>, <b>JK</b> (L/P, boleh kosong), <b>Kelas</b> (boleh kosong jika memilih kelas di bawah).
      Baris pertama berisi judul kolom. NIS yang sudah ada hanya diperbarui datanya.</p>
    <button class="abu" id="iTemplat">Unduh templat Excel</button>
    <label>Masukkan ke kelas</label><select id="iK">${pilihanKelas(kelas, kunciKelas, 'Ikuti kolom "Kelas" di file')}</select>
    <label>File Excel (.xlsx / .xls / .csv)</label><input type="file" id="iF" accept=".xlsx,.xls,.csv">
    <div id="iHasil"></div></details>`;
}

function bacaBaris(rows) {
  const ix = rows.slice(0, 10).findIndex(r => r.some(c => /nama/i.test(String(c))));
  if (ix < 0) throw new Error('Tidak menemukan kolom "Nama" di 10 baris pertama.');
  const h = rows[ix].map(c => String(c).trim().toLowerCase());
  const cari = (...re) => { for (const r of re) { const i = h.findIndex(x => r.test(x)); if (i >= 0) return i; } return -1; };
  const c = { nis: cari(/^nis$/, /^nis\b/, /nis/), nama: cari(/^nama( siswa| lengkap)?$/, /nama/),
    jk: cari(/^(jk|l\/p|lp)$/, /jenis kelamin|gender|kelamin/), kelas: cari(/^kelas$/, /kelas|rombel/) };
  if (c.nis < 0) throw new Error('Tidak menemukan kolom "NIS".');
  return rows.slice(ix + 1).map(r => {
    const jk = String(r[c.jk] ?? '').trim().toUpperCase();
    return { nis: normNis(r[c.nis]), nama: String(r[c.nama] ?? '').trim().replace(/\s+/g, ' '),
      jk: /^(L|LAKI)/.test(jk) ? 'L' : /^(P|PEREMPUAN|W)/.test(jk) ? 'P' : '',
      kelas: c.kelas >= 0 ? String(r[c.kelas] ?? '').trim() : '' };
  }).filter(r => r.nis || r.nama);
}

function pasangImpor() {
  document.getElementById('iTemplat').onclick = () => unduhExcel('templat-impor-siswa.xlsx',
    { Siswa: [['NIS', 'Nama', 'JK', 'Kelas'], ['12345', 'Contoh Nama Siswa', 'P', 'X KEP']] });
  document.getElementById('iF').onchange = async e => {
    const f = e.target.files[0], out = document.getElementById('iHasil'); if (!f) return;
    let data;
    try {
      const X = await xlsx(), wb = X.read(await f.arrayBuffer());
      data = bacaBaris(X.utils.sheet_to_json(wb.Sheets[wb.SheetNames[0]], { header: 1, defval: '', raw: false }));
    } catch (err) { out.innerHTML = `<p class="peringatan">${esc(err.message)}</p>`; return; }
    const sel = document.getElementById('iK'), kelasPilih = sel.value ? sel.selectedOptions[0].text.split(' · ')[0] : '';
    data.forEach(d => { if (kelasPilih) d.kelas = kelasPilih; });
    const rusak = data.filter(d => !d.nis || !d.nama || !d.kelas);
    out.innerHTML = `<p><b>${data.length}</b> baris terbaca${rusak.length ? `, <span class="b-A">${rusak.length} tidak lengkap (NIS/nama/kelas kosong) dan akan dilewati</span>` : ''}.</p>
      <div class="tabel"><table><tr><th>NIS</th><th>Nama</th><th>JK</th><th>Kelas</th></tr>
      ${data.slice(0, 8).map(d => `<tr><td>${esc(d.nis)}</td><td>${esc(d.nama)}</td><td>${d.jk}</td><td>${esc(d.kelas)}</td></tr>`).join('')}
      ${data.length > 8 ? `<tr><td colspan="4" class="ket">… dan ${data.length - 8} lainnya</td></tr>` : ''}</table></div>
      <p><button id="iGo">Simpan & buat akun</button></p>`;
    document.getElementById('iGo').onclick = async ev => {
      ev.target.disabled = true; ev.target.textContent = 'Menyimpan…';
      const valid = data.filter(d => d.nis && d.nama && d.kelas);
      valid.forEach(d => d.sandi = sandiAcak());
      const lama = new Set((await ambilSemua(() => sb.from('profil').select('nis').not('nis', 'is', null))).map(x => x.nis));
      let baru = 0, ubah = 0, gagal = [];
      try {
        for (let i = 0; i < valid.length; i += 40) {
          const r = cek(await sb.rpc('simpan_siswa', { p_data: valid.slice(i, i + 40) }));
          baru += r.baru; ubah += r.diperbarui; gagal.push(...r.gagal);
          ev.target.textContent = `Menyimpan… ${Math.min(i + 40, valid.length)}/${valid.length}`;
        }
      } catch (err) { out.innerHTML += `<p class="peringatan">Berhenti karena galat: ${esc(err.message)}</p>`; }
      const nisGagal = new Set(gagal.map(g => g.nis));
      const akunBaru = valid.filter(d => !lama.has(d.nis) && !nisGagal.has(d.nis));
      out.innerHTML = `<div class="peringatan"><b>Selesai.</b> Akun baru: ${baru} · diperbarui: ${ubah} · gagal: ${gagal.length}
        ${gagal.map(g => `<br>• ${esc(g.nis)} ${esc(g.nama)}: ${esc(g.alasan)}`).join('')}</div>
        ${akunBaru.length ? `<p><b>Penting:</b> unduh daftar sandi awal sekarang. Sandi tidak bisa dilihat lagi (bisa diatur ulang per siswa).</p>
        <button id="iSandi">Unduh daftar akun & sandi (Excel)</button>` : ''}
        <p><button class="abu" onclick="location.reload()">Muat ulang halaman</button></p>`;
      const b = document.getElementById('iSandi');
      if (b) b.onclick = () => unduhExcel(`akun-siswa-baru-${hariIni()}.xlsx`, {
        Akun: [['NIS (untuk login)', 'Nama', 'Kelas', 'Sandi awal'], ...akunBaru.map(d => [d.nis, d.nama, d.kelas.toUpperCase(), d.sandi])] });
    };
  };
}

async function hKelasDetail(kId) {
  const [kelas, siswa] = await Promise.all([ambilKelas(), ambilSiswa(kId)]);
  const k = kelas.find(x => String(x.id) === String(kId));
  if (!k) { location.hash = 'kelas'; return; }
  $isi.innerHTML = `<p><a href="#kelas">‹ Semua kelas</a></p>
    <h1>${esc(k.nama)} <small class="ket">${esc(k.mapel)}</small></h1>
    <div class="kartu"><p class="ket">${siswa.length} siswa · ketuk nama untuk mengubah, atur ulang sandi, pindah kelas, atau hapus.</p>
      ${siswa.map((s, i) => `<div class="siswa" data-id="${s.id}"><div class="nm"><b>${i + 1}. ${esc(s.nama)}</b>
        <small>NIS ${esc(s.nis)} ${s.jk ? '· ' + s.jk : ''}</small><div class="atur"></div></div></div>`).join('') || '<p class="ket">Belum ada siswa.</p>'}
      <p class="baris"><button class="abu" id="dX">Unduh daftar siswa</button></p></div>
    <details class="kartu"><summary>+ Tambah satu siswa</summary>
      <div class="baris"><div><label>NIS</label><input id="tN" inputmode="numeric"></div>
      <div><label>Nama</label><input id="tNm"></div>
      <div><label>JK</label><select id="tJ"><option value="">–</option><option>L</option><option>P</option></select></div>
      <button id="tB">Tambah</button></div><div id="tHasil"></div></details>
    ${formImpor(kelas, kId)}
    <details class="kartu"><summary>⚙️ Pengaturan kelas</summary>
      <div class="baris"><div><label>Nama kelas</label><input id="eN" value="${esc(k.nama)}"></div>
      <div><label>Mapel</label><input id="eM" value="${esc(k.mapel)}"></div><button id="eS">Simpan</button></div>
      <p><button class="merah" id="eH">Hapus kelas</button> <small class="ket">Hanya bisa jika kelas kosong.</small></p></details>`;
  pasangImpor();
  document.getElementById('dX').onclick = () => unduhExcel(`siswa-${k.nama.replace(/\s+/g, '_')}.xlsx`,
    { [k.nama]: [['No', 'NIS', 'Nama', 'JK'], ...siswa.map((s, i) => [i + 1, s.nis, s.nama, s.jk || ''])] });
  document.getElementById('tB').onclick = async () => {
    const nis = normNis(document.getElementById('tN').value), nama = document.getElementById('tNm').value.trim();
    if (!nis || !nama) return pesan('Isi NIS dan nama');
    const sandi = sandiAcak();
    try {
      const r = cek(await sb.rpc('simpan_siswa', { p_data: [{ nis, nama, jk: document.getElementById('tJ').value, kelas: k.nama, sandi }] }));
      document.getElementById('tHasil').innerHTML = r.gagal.length ? `<p class="peringatan">${esc(r.gagal[0].alasan)}</p>`
        : r.baru ? `<p class="peringatan">Akun dibuat. Login: NIS <b>${esc(nis)}</b>, sandi awal <b>${sandi}</b> (catat sekarang). <button class="abu" onclick="location.reload()">Selesai</button></p>`
        : `<p class="peringatan">NIS sudah ada — data siswa diperbarui dan dipindah ke kelas ini. <button class="abu" onclick="location.reload()">Selesai</button></p>`;
    } catch (e) { pesan(e.message, 4000); }
  };
  document.getElementById('eS').onclick = async () => {
    const { error } = await sb.from('kelas').update({ nama: eN.value.trim().toUpperCase().replace(/\s+/g, ' '), mapel: eM.value.trim() }).eq('id', kId);
    error ? pesan(error.message, 4000) : (pesan('Tersimpan'), rute());
  };
  const eN = document.getElementById('eN'), eM = document.getElementById('eM');
  document.getElementById('eH').onclick = async () => {
    if (siswa.length) return pesan('Pindahkan/hapus siswanya dulu');
    if (!confirm(`Hapus kelas ${k.nama} beserta riwayat absensinya?`)) return;
    const { error } = await sb.from('kelas').delete().eq('id', kId);
    error ? pesan(error.message, 4000) : (location.hash = 'kelas');
  };
  $isi.querySelectorAll('.siswa[data-id]').forEach(row => row.querySelector('b').onclick = () => {
    const box = row.querySelector('.atur'); if (box.innerHTML) { box.innerHTML = ''; return; }
    const s = siswa.find(x => x.id === row.dataset.id);
    box.innerHTML = `<div class="baris"><div><label>Nama</label><input class="uN" value="${esc(s.nama)}"></div>
      <div><label>JK</label><select class="uJ"><option value="">–</option><option ${s.jk === 'L' ? 'selected' : ''}>L</option><option ${s.jk === 'P' ? 'selected' : ''}>P</option></select></div>
      <div><label>Kelas</label><select class="uK">${pilihanKelas(kelas, s.kelas_id)}</select></div></div>
      <p class="baris"><button class="uS">Simpan</button><button class="abu uR">Atur ulang sandi</button><button class="merah uH">Hapus</button></p><div class="uHasil"></div>`;
    box.querySelector('.uS').onclick = async () => {
      const { error } = await sb.from('profil').update({ nama: box.querySelector('.uN').value.trim(),
        jk: box.querySelector('.uJ').value || null, kelas_id: +box.querySelector('.uK').value }).eq('id', s.id);
      error ? pesan(error.message, 4000) : (pesan('Tersimpan'), rute());
    };
    box.querySelector('.uR').onclick = async () => {
      if (!confirm(`Atur ulang sandi ${s.nama}?`)) return;
      const sandi = sandiAcak();
      const { error } = await sb.rpc('atur_sandi_siswa', { p_siswa: s.id, p_sandi: sandi });
      box.querySelector('.uHasil').innerHTML = error ? `<p class="peringatan">${esc(error.message)}</p>`
        : `<p class="peringatan">Sandi baru <b>${esc(s.nama)}</b>: <b>${sandi}</b> (NIS ${esc(s.nis)}). Catat dan berikan ke siswa.</p>`;
    };
    box.querySelector('.uH').onclick = async () => {
      if (!confirm(`Hapus akun ${s.nama} beserta seluruh absensinya? Tidak bisa dibatalkan.`)) return;
      const { error } = await sb.rpc('hapus_siswa', { p_siswa: s.id });
      error ? pesan(error.message, 4000) : (pesan('Siswa dihapus'), rute());
    };
  });
}

// ================= SISWA =================
async function hBeranda() {
  const abs = await ambilSemua(() => sb.from('absensi').select('tanggal,status').eq('siswa_id', saya.id));
  const c = { H: 0, S: 0, I: 0, A: 0 }; abs.forEach(a => c[a.status]++);
  $isi.innerHTML = `<h1>Halo, ${esc(saya.nama)} 👋</h1>
    <div class="kartu"><div class="ket">Kelas</div><b>${esc(saya.kelas?.nama || '-')}</b>
      ${saya.kelas?.mapel ? `<div class="ket" style="margin-top:6px">Mapel</div><b>${esc(saya.kelas.mapel)}</b>` : ''}</div>
    <h2>Kehadiran saya</h2>
    <div class="grid">${Object.keys(c).map(x => `<div class="kartu"><div class="angka b-${x}">${c[x]}</div><div class="ket">${STATUS[x]}</div></div>`).join('')}</div>
    <div class="kartu">Persentase hadir: <b>${persen(c.H, abs.length)}</b> dari ${abs.length} pertemuan. <a href="#kehadiran">Lihat rincian ›</a></div>
    <p class="ket">Menu nilai, tugas, ujian, dan MPI akan menyusul.</p>`;
}

async function hKehadiran() {
  const bln = param().b || bulanIni(), [d1, d2] = rentangBulan(bln);
  const abs = cek(await sb.from('absensi').select('tanggal,status,keterangan').eq('siswa_id', saya.id)
    .gte('tanggal', d1).lte('tanggal', d2).order('tanggal'));
  $isi.innerHTML = `<h1>Kehadiran Saya</h1>
    <div class="kartu"><label>Bulan</label><input id="kB" type="month" value="${bln}"></div>
    <div class="kartu">${abs.map(a => `<div class="siswa"><div class="nm"><b>${fmtTgl(a.tanggal)}</b>${a.keterangan ? `<small>${esc(a.keterangan)}</small>` : ''}</div>
      <span class="b-${a.status}">${STATUS[a.status]}</span></div>`).join('') || '<p class="ket">Belum ada catatan di bulan ini.</p>'}</div>`;
  document.getElementById('kB').onchange = e => { location.hash = `kehadiran?b=${e.target.value}`; };
}

// ================= AKUN (guru & siswa) =================
async function hAkun() {
  $isi.innerHTML = `<h1>Akun</h1>
    <div class="kartu"><div class="ket">Nama</div><b>${esc(saya.nama)}</b>
      <div class="ket" style="margin-top:6px">${saya.peran === 'siswa' ? 'NIS' : 'Peran'}</div><b>${esc(saya.peran === 'siswa' ? saya.nis : 'Guru')}</b></div>
    <form class="kartu" id="fSandi"><h2 style="margin-top:0">Ganti kata sandi</h2>
      <label>Sandi baru (min. 6 karakter)</label><input type="password" id="s1" minlength="6" autocomplete="new-password" required>
      <label>Ulangi sandi baru</label><input type="password" id="s2" minlength="6" autocomplete="new-password" required>
      <p><button>Simpan sandi</button></p></form>`;
  document.getElementById('fSandi').onsubmit = async e => {
    e.preventDefault();
    const a = document.getElementById('s1').value, b = document.getElementById('s2').value;
    if (a !== b) return pesan('Sandi tidak sama');
    const { error } = await sb.auth.updateUser({ password: a });
    error ? pesan('Gagal: ' + error.message, 4000) : (pesan('Sandi diganti ✓'), e.target.reset());
  };
}

mulai();
