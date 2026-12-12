"""Penyusun Modul Ajar KKA X (format template SMKS Sentosa Cilawu).

Memakai satu modul ajar yang sudah jadi (format sekolah) sebagai cetakan gaya:
kop, judul, heading, tabel, daftar, dan tanda tangan disalin dari cetakan itu,
lalu isinya diganti dari data modul (lihat isi_modul_*.py).

Pakai:  python3 susun_modul.py CETAKAN.docx FOLDER_KELUARAN [nomor TP ...]
CETAKAN = modul X PPLG yang sudah jadi, misalnya:
  git show origin/ccr-2890fdf1-wu4vri:modul-ajar/PPLG-Kelas-X/MA_02_K3LH_TP2.6.docx > cetakan.docx
"""
import copy
import sys
from pathlib import Path

import docx
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Pt
from docx.table import Table
from docx.text.paragraph import Paragraph

PROFIL = [
    "Keimanan & Ketakwaan kepada Tuhan YME", "Kewargaan", "Penalaran Kritis", "Kreativitas",
    "Kolaborasi", "Kemandirian", "Kesehatan", "Komunikasi",
]


class Modul:
    def __init__(self, cetakan):
        self.d = docx.Document(cetakan)
        body = self.d.element.body
        el = list(body)
        P = lambda i: el[i]
        # cetakan elemen (indeks sesuai susunan modul cetakan)
        self.p_h1, self.p_h2, self.p_bullet = P(5), P(8), P(9)
        self.p_note, self.p_hijau_besar, self.p_hijau = P(21), P(22), P(23)
        self.p_tebal12, self.p_biasa = P(54), P(111)
        self.t_info, self.t_profil, self.t_desain = P(6), P(17), P(19)
        self.t_keg, self.t_kv, self.t_asesmen = P(24), P(44), P(46)
        self.t_mpi, self.t_lkpd, self.t_4, self.t_5 = P(51), P(55), P(66), P(101)
        self.t_glos, self.t_ttd = P(104), P(119)
        self.judul = Paragraph(P(3), self.d)
        self.sect = P(len(el) - 1)
        for e in el[5:-1]:
            body.remove(e)
        self.body = body
        self._num = self.d.part.numbering_part.element
        self._next_num = 100

    # ---------- dasar ----------
    def _add(self, e):
        self.sect.addprevious(e)
        return e

    @staticmethod
    def _isi_par(p_el, teks):
        p = copy.deepcopy(p_el)
        runs = p.findall(qn("w:r"))
        for r in runs[1:]:
            p.remove(r)
        if runs:
            r = runs[0]
            for t in r.findall(qn("w:t")):
                r.remove(t)
        else:
            r = OxmlElement("w:r")
            p.append(r)
        t = OxmlElement("w:t")
        t.text = teks
        t.set(qn("xml:space"), "preserve")
        r.append(t)
        return p

    def _par(self, proto, teks):
        return self._add(self._isi_par(proto, teks))

    def _num_baru(self):
        """Daftar bernomor baru (mulai dari 1)."""
        self._next_num += 1
        n = OxmlElement("w:num")
        n.set(qn("w:numId"), str(self._next_num))
        a = OxmlElement("w:abstractNumId")
        a.set(qn("w:val"), "3")
        n.append(a)
        o = OxmlElement("w:lvlOverride")
        o.set(qn("w:ilvl"), "0")
        s = OxmlElement("w:startOverride")
        s.set(qn("w:val"), "1")
        o.append(s)
        n.append(o)
        self._num.append(n)
        return str(self._next_num)

    @staticmethod
    def _set_num(p, num_id):
        p.find(".//" + qn("w:numId")).set(qn("w:val"), num_id)

    # ---------- paragraf ----------
    def h1(self, t): self._par(self.p_h1, t)
    def h2(self, t): self._par(self.p_h2, t)
    def hijau(self, t): self._par(self.p_hijau, t)
    def hijau_besar(self, t): self._par(self.p_hijau_besar, t)
    def catatan(self, t): self._par(self.p_note, t)
    def tebal(self, t): self._par(self.p_tebal12, t)
    def biasa(self, t): self._par(self.p_biasa, t)

    def poin(self, daftar):
        for t in daftar:
            p = self._par(self.p_bullet, t)
            self._set_num(p, "2")

    def nomor(self, daftar):
        nid = self._num_baru()
        for t in daftar:
            self._set_num(self._par(self.p_bullet, t), nid)

    def kode(self, teks):
        for baris in teks.strip("\n").split("\n"):
            p = Paragraph(self._par(self.p_biasa, baris.replace(" ", " ")), self.d)
            p.paragraph_format.space_after = Pt(0)
            p.paragraph_format.left_indent = Pt(18)
            for r in p.runs:
                r.font.name = "Courier New"
                r._r.get_or_add_rPr().get_or_add_rFonts().set(qn("w:hAnsi"), "Courier New")
                r.font.size = Pt(10)
        self._par(self.p_biasa, "")

    # ---------- tabel ----------
    def _sel(self, tc, isi, bullet_proto=None):
        """Isi sel: teks biasa, atau list -> daftar berpoin."""
        ps = tc.findall(qn("w:p"))
        proto = ps[0]
        for p in ps:
            tc.remove(p)
        if isinstance(isi, list):
            for t in isi:
                p = self._isi_par(bullet_proto if bullet_proto is not None else proto, t)
                if p.find(".//" + qn("w:numId")) is not None:
                    self._set_num(p, "2")
                tc.append(p)
        else:
            tc.append(self._isi_par(proto, isi))

    def _tabel(self, proto, baris, kepala=True, bullet_from=None):
        t = copy.deepcopy(proto)
        trs = t.findall(qn("w:tr"))
        mulai = 1 if kepala else 0
        contoh = trs[mulai]
        for tr in trs[mulai:]:
            t.remove(tr)
        for b in baris:
            tr = copy.deepcopy(contoh)
            for tc, isi in zip(tr.findall(qn("w:tc")), b):
                self._sel(tc, isi, bullet_from)
            t.append(tr)
        return t

    def _kepala(self, t, kepala):
        tr = t.findall(qn("w:tr"))[0]
        for tc, isi in zip(tr.findall(qn("w:tc")), kepala):
            self._sel(tc, isi)

    def tabel(self, kepala, baris):
        n = len(kepala)
        proto = {2: self.t_glos, 3: self.t_asesmen, 4: self.t_4, 5: self.t_5}[n]
        t = self._tabel(proto, baris)
        self._kepala(t, kepala)
        self._add(t)
        self._par(self.p_biasa, "")

    def kv(self, baris):
        self._add(self._tabel(self.t_kv, baris, kepala=False))

    def info(self, nilai):
        t = copy.deepcopy(self.t_info)
        for tr, (label, isi) in zip(t.findall(qn("w:tr")), nilai):
            tcs = tr.findall(qn("w:tc"))
            self._sel(tcs[0], label)
            self._sel(tcs[1], isi)
        self._add(t)

    def profil(self, dipilih):
        t = copy.deepcopy(self.t_profil)
        tcs = t.findall(".//" + qn("w:tc"))
        for tc, nama in zip(tcs, PROFIL):
            self._sel(tc, ("☒  " if nama in dipilih else "☐  ") + nama)
        self._add(t)

    def desain(self, baris):
        t = copy.deepcopy(self.t_desain)
        trs = t.findall(qn("w:tr"))
        polos, daftar = trs[0], trs[2]
        bullet = daftar.findall(qn("w:tc"))[1].find(qn("w:p"))
        for tr in trs:
            t.remove(tr)
        for label, isi in baris:
            tr = copy.deepcopy(daftar if isinstance(isi, list) else polos)
            tcs = tr.findall(qn("w:tc"))
            self._sel(tcs[0], label)
            self._sel(tcs[1], isi, bullet)
            t.append(tr)
        self._add(t)

    def kegiatan(self, baris):
        self._add(self._tabel(self.t_keg, baris))

    def asesmen(self, baris):
        self._add(self._tabel(self.t_asesmen, baris))

    def mpi(self, baris):
        self._add(self._tabel(self.t_mpi, baris))

    def lkpd_identitas(self, tujuan):
        self._add(self._tabel(self.t_lkpd, [
            ["Nama / No. Absen", ""], ["Kelas / Kelompok", "X KEP / X FAR · ......"], ["Tujuan", tujuan]],
            kepala=False))

    def ttd(self, penyusun, nomor="NUPTK: ..................."):
        t = copy.deepcopy(self.t_ttd)
        for tt in t.iter(qn("w:t")):
            if "FAJAR" in (tt.text or ""):
                tt.text = penyusun
            elif "NUPTK" in (tt.text or "") or "NIP" in (tt.text or ""):
                tt.text = nomor
            elif "2026" in (tt.text or ""):
                tt.text = tt.text.replace("2026", "2027")
        self._add(t)

    def kaki(self, teks):
        for s in self.d.sections:
            for p in s.footer.paragraphs:
                for r in p.runs:
                    if "Modul Ajar" in r.text:
                        r.text = teks

    def simpan(self, path):
        self.d.save(path)


# ---------------------------------------------------------------------
PENYUSUN = "ADITYA DAVID HERMAWAN, S.Tr.I.Kom"
CEKLIS = [
    "TP sesuai CP dan dapat diukur",
    "Kegiatan mencakup memahami, mengaplikasi, merefleksi",
    "Ada diferensiasi untuk kebutuhan siswa yang beragam",
    "Asesmen awal, proses, dan akhir sudah ada",
    "Isi hasil bantuan AI sudah dicek kebenarannya oleh guru",
    "Tidak memuat data pribadi siswa",
    "Tautan MPI sudah diisi dan dapat dibuka",
]
MENIT = {2: (10, 70, 10), 1: (5, 35, 5)}


def susun(cetakan, m, keluar):
    d = Modul(cetakan)
    d.judul.runs[0].text = m["topik"]
    for r in d.judul.runs[1:]:
        r.text = ""
    d.h1("A. INFORMASI UMUM")
    d.info([
        ("Nama Penyusun", PENYUSUN),
        ("Satuan Pendidikan", "SMKS Sentosa Cilawu Garut"),
        ("Program Keahlian", "Keperawatan (X KEP) dan Farmasi (X FAR)"),
        ("Mata Pelajaran", "Koding dan Kecerdasan Artifisial (KKA)"),
        ("Kelompok Mapel", "Umum"),
        ("Fase / Kelas / Semester", "E / X / Genap"),
        ("Elemen", m["elemen"]),
        ("Topik / Materi Pokok", m["topik"]),
        ("Alokasi Waktu", m["alokasi"]),
        ("Tahun Pelajaran", "2026/2027"),
    ])
    d.h1("B. IDENTIFIKASI")
    d.h2("1. Kesiapan Peserta Didik")
    d.poin(m["kesiapan"])
    d.h2("2. Karakteristik Materi")
    d.poin(m["karakteristik"])
    d.h2("3. Dimensi Profil Lulusan yang Dikembangkan")
    d.profil(m["profil"])
    d.h1("C. DESAIN PEMBELAJARAN")
    d.desain([
        ("Capaian Pembelajaran (CP)", m["cp"]),
        ("Tujuan Pembelajaran (TP)", m["tp"]),
        ("Indikator Ketercapaian TP", m["indikator"]),
        ("Posisi dalam Alur TP (ATP)", m["atp"]),
        ("Lintas Disiplin Ilmu", m["lintas"]),
        ("Praktik Pedagogis (Model/Metode)", m["pedagogis"]),
        ("Kemitraan Pembelajaran", m["kemitraan"]),
        ("Lingkungan Pembelajaran", m["lingkungan"]),
        ("Pemanfaatan Digital & MPI", m["digital"]),
        ("Sarana & Prasarana", m["sarana"]),
        ("Pertanyaan Pemantik", m["pemantik"]),
        ("Pemahaman Bermakna", m["bermakna"]),
    ])
    d.h1("D. PENGALAMAN BELAJAR")
    d.catatan("Prinsip pembelajaran mendalam: berkesadaran (mindful), bermakna (meaningful), "
              "menggembirakan (joyful). Pengalaman belajar: memahami, mengaplikasi, merefleksi.")
    for i, p in enumerate(m["pertemuan"], 1):
        a, b, c = MENIT[p["jp"]]
        d.hijau_besar(f"Pertemuan ke-{i} ({p['jp']} JP): {p['judul']}")
        d.hijau(f"Kegiatan Awal (± {a} menit)")
        d.kegiatan(p["awal"])
        d.hijau(f"Kegiatan Inti (± {b} menit)")
        d.kegiatan(p["inti"])
        d.hijau(f"Kegiatan Penutup (± {c} menit)")
        d.kegiatan(p["penutup"])
    d.hijau("Diferensiasi")
    d.kv([["Siswa yang membutuhkan dukungan", m["dif_dukung"]],
          ["Siswa yang sudah mahir", m["dif_mahir"]]])
    d.h1("E. ASESMEN")
    d.asesmen(m["asesmen"])
    d.h2("Tindak Lanjut")
    d.kv([["Remedial", m["remedial"]], ["Pengayaan", m["pengayaan"]]])
    d.h1("F. RENCANA MEDIA PEMBELAJARAN INTERAKTIF (MPI)")
    d.catatan("Tautan diisi setelah MPI dibuat, lalu disimpan ke Bank MPI Sekolah "
              f"(KKA → Kelas X → {m['elemen']}).")
    d.mpi([r + ["https://..."] for r in m["mpi"]])
    d.h1("G. LAMPIRAN")
    d.h2("Lampiran 1: Lembar Kerja Peserta Didik (LKPD)")
    lk = m["lkpd"]
    d.tebal(f"LKPD: {lk['judul']}")
    d.lkpd_identitas(lk["tujuan"])
    d.hijau("Petunjuk")
    d.poin(lk["petunjuk"])
    for blok in lk["isi"]:
        tulis_blok(d, blok)
    d.h2("Lampiran 2: Bahan Bacaan Guru & Peserta Didik")
    for blok in m["bacaan"]:
        tulis_blok(d, blok)
    d.h2("Lampiran 3: Instrumen Asesmen")
    d.hijau("a. Asesmen Diagnostik (awal pertemuan 1)")
    d.nomor(m["diagnostik"])
    d.hijau("b. Soal Asesmen Tertulis (bobot 40%)")
    d.nomor(m["soal"])
    d.hijau("Kunci jawaban singkat (untuk guru, jangan dibagikan ke siswa)")
    d.nomor(m["kunci"])
    d.hijau(f"c. Rubrik Penilaian {m['rubrik_judul']} (bobot 60%)")
    d.tabel(["Aspek", "4 (Sangat Baik)", "3 (Baik)", "2 (Cukup)", "1 (Perlu Bimbingan)"], m["rubrik"])
    d.catatan("Nilai praktik = (jumlah skor ÷ skor maksimal) × 100. Nilai akhir TP = Tes Tertulis 40% + "
              "Praktik/Produk 60%. TP dinyatakan tercapai jika nilai akhir ≥ 61 (KKTP).")
    d.h2("Lampiran 4: Glosarium")
    d.tabel(["Istilah", "Arti"], m["glosarium"])
    d.h2("Lampiran 5: Daftar Pustaka / Sumber Belajar")
    d.nomor(m["pustaka"] + ["Dokumen CP, TP, dan ATP KKA Kelas X SMKS Sentosa Cilawu Garut Tahun Ajaran 2026/2027."])
    d.h1("H. CEKLIS REVIEW (diisi guru & mentor)")
    for c in CEKLIS:
        d.biasa("☐  " + c)
    d.biasa("")
    d.ttd(PENYUSUN)
    d.kaki(f"Modul Ajar KKA TP {m['no']} · X KEP/FAR · SMKS Sentosa Cilawu Garut · Halaman ")
    d.simpan(keluar)


def tulis_blok(d, blok):
    """blok: ('judul', teks) | ('poin', [..]) | ('nomor', [..]) | ('kode', teks)
    | ('tabel', kepala, baris) | ('teks', teks) | ('catatan', teks)"""
    jenis = blok[0]
    if jenis == "judul":
        d.hijau(blok[1])
    elif jenis == "poin":
        d.poin(blok[1])
    elif jenis == "nomor":
        d.nomor(blok[1])
    elif jenis == "kode":
        d.kode(blok[1])
    elif jenis == "tabel":
        d.tabel(blok[1], blok[2])
    elif jenis == "teks":
        d.biasa(blok[1])
    elif jenis == "catatan":
        d.catatan(blok[1])
    else:
        raise ValueError(jenis)


if __name__ == "__main__":
    import importlib
    cetakan, keluar = sys.argv[1], Path(sys.argv[2])
    keluar.mkdir(parents=True, exist_ok=True)
    sys.path.insert(0, str(Path(__file__).parent))
    pilih = sys.argv[3:]  # opsional: nomor TP tertentu
    for nama in ["isi_modul_ap", "isi_modul_ad", "isi_modul_ppka"]:
        try:
            mod = importlib.import_module(nama)
        except ModuleNotFoundError:
            continue
        for m in mod.MODUL:
            if pilih and str(m["no"]) not in pilih:
                continue
            f = keluar / f"MA_KKA_X_TP{m['no']}_{m['berkas']}.docx"
            susun(cetakan, m, f)
            print("dibuat", f)
