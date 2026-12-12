// Avatar 2D (SVG) bergaya chibi. Setiap bagian adalah lapisan terpisah = item yang bisa dipasang.
const OL = '#5b3a24';                       // warna garis tepi
const S = `stroke="${OL}" stroke-width="4" stroke-linejoin="round" stroke-linecap="round"`;

export const RAMBUT = {
  L: { // laki-laki: pendek, poni runcing
    depan: c => `<path d="M40 104 Q34 44 100 40 Q166 44 160 104 L152 98 L148 82 L138 92 L130 74 L118 88 L106 70 L94 86 L82 72 L72 90 L62 80 L56 98 Z" fill="${c}" ${S}/>`,
    belakang: () => '',
  },
  P: { // perempuan: panjang sebahu, poni lengkung, pita
    depan: c => `<path d="M40 106 Q34 44 100 40 Q166 44 160 106 Q152 96 148 82 Q138 94 124 88 Q112 72 100 84 Q88 72 76 88 Q62 94 54 82 Q50 96 40 106 Z" fill="${c}" ${S}/>
      <path d="M128 46 L150 34 L152 58 Z M128 46 L112 30 L106 52 Z" fill="#ff8fab" ${S}/><circle cx="128" cy="46" r="7" fill="#ff8fab" ${S}/>`,
    belakang: c => `<path d="M42 96 Q36 40 100 38 Q164 40 158 96 L164 170 Q150 182 136 168 L134 136 L66 136 L64 168 Q50 182 36 170 Z" fill="${c}" ${S}/>`,
  },
};

export const EKSPRESI = {
  senang: `<path d="M68 110 Q78 100 88 110 M112 110 Q122 100 132 110" fill="none" ${S}/>`,
  bulat: `<ellipse cx="78" cy="108" rx="8" ry="10" fill="${OL}"/><ellipse cx="122" cy="108" rx="8" ry="10" fill="${OL}"/>
          <circle cx="81" cy="104" r="3" fill="#fff"/><circle cx="125" cy="104" r="3" fill="#fff"/>`,
  kedip: `<ellipse cx="78" cy="108" rx="8" ry="10" fill="${OL}"/><circle cx="81" cy="104" r="3" fill="#fff"/>
          <path d="M112 110 Q122 100 132 110" fill="none" ${S}/>`,
};

// Pakaian: warna badan/lengan/celana + detail di atas badan
export const BAJU = {
  kaos: { badan: '#ffd166', lengan: '#ffd166', celana: '#5b7fb5', sepatu: '#c97b4a',
    detail: () => `<path d="M76 170 H124 M78 186 H122" stroke="#fff6dc" stroke-width="7" stroke-linecap="round"/>` },
  kaosPink: { badan: '#ffb3c7', lengan: '#ffb3c7', celana: '#7aa6d6', sepatu: '#ff8fab', rok: true,
    detail: () => `<path d="M76 170 H124 M78 186 H122" stroke="#fff0f4" stroke-width="7" stroke-linecap="round"/>` },
  jasLab: { badan: '#ffffff', lengan: '#ffffff', celana: '#4f6d8f', sepatu: '#6b4a35',
    detail: () => `<path d="M88 152 L100 176 L112 152 Z" fill="#8ecae6" ${S}/><path d="M100 176 V206" ${S} fill="none"/>
      <rect x="108" y="180" width="18" height="14" rx="2" fill="#fff" ${S}/><path d="M112 180 V172" stroke="#3a86ff" stroke-width="4" stroke-linecap="round"/>
      <rect x="74" y="178" width="18" height="10" rx="2" fill="#4cc9a0" ${S}/>` },
  perawat: { badan: '#5ec8c0', lengan: '#5ec8c0', celana: '#5ec8c0', sepatu: '#ffffff',
    detail: () => `<path d="M86 152 L100 170 L114 152" fill="none" ${S}/>
      <path d="M80 154 Q72 186 92 192 M120 154 Q128 186 108 192" fill="none" stroke="#3b3b4f" stroke-width="4" stroke-linecap="round"/>
      <circle cx="100" cy="194" r="7" fill="#c0c7d1" ${S}/>` },
  hoodie: { badan: '#34406b', lengan: '#34406b', celana: '#2b2b38', sepatu: '#e9ecef',
    detail: () => `<path d="M80 152 Q100 166 120 152" fill="none" ${S}/>
      <text x="100" y="190" font-family="monospace" font-weight="bold" font-size="18" fill="#7ee0c3" text-anchor="middle">&lt;/&gt;</text>` },
  kucing: { badan: '#ffad5c', lengan: '#ffad5c', celana: '#ffad5c', sepatu: '#ffad5c',
    detail: () => `<ellipse cx="100" cy="182" rx="20" ry="18" fill="#fff3e0" ${S}/>
      <path d="M140 196 Q168 196 162 170" fill="none" stroke="${OL}" stroke-width="12" stroke-linecap="round"/>
      <path d="M140 196 Q168 196 162 170" fill="none" stroke="#ffad5c" stroke-width="5" stroke-linecap="round"/>` },
  astronot: { badan: '#f4f6fb', lengan: '#f4f6fb', celana: '#f4f6fb', sepatu: '#9aa5b8',
    detail: () => `<rect x="84" y="166" width="32" height="24" rx="4" fill="#dfe4ee" ${S}/>
      <circle cx="93" cy="178" r="4" fill="#ef476f"/><circle cx="107" cy="178" r="4" fill="#ffd166"/>
      <path d="M66 200 H134" stroke="#ff9f1c" stroke-width="6"/>` },
};

// Penutup kepala (digambar paling atas). sembunyikanRambut: rambut depan tidak digambar.
export const KEPALA = {
  none: { gambar: () => '' },
  topiPerawat: { gambar: () => `<path d="M72 50 L80 24 H120 L128 50 Q100 58 72 50 Z" fill="#fff" ${S}/>
      <path d="M100 30 V46 M92 38 H108" stroke="#5ec8c0" stroke-width="5" stroke-linecap="round"/>` },
  headphone: { gambar: () => `<path d="M38 104 Q36 26 100 26 Q164 26 162 104" fill="none" stroke="${OL}" stroke-width="10"/>
      <path d="M38 104 Q36 26 100 26 Q164 26 162 104" fill="none" stroke="#7ee0c3" stroke-width="4"/>
      <rect x="26" y="88" width="20" height="36" rx="9" fill="#34406b" ${S}/><rect x="154" y="88" width="20" height="36" rx="9" fill="#34406b" ${S}/>` },
  kacamataLab: { gambar: () => `<circle cx="78" cy="108" r="15" fill="#bde0fe" fill-opacity="0.45" ${S}/><circle cx="122" cy="108" r="15" fill="#bde0fe" fill-opacity="0.45" ${S}/>
      <path d="M93 108 H107" ${S}/>` },
  tudungKucing: { sembunyikanRambut: true, gambar: () => `
      <path d="M44 70 L40 18 L84 44 Z M156 70 L160 18 L116 44 Z" fill="#ffad5c" ${S}/>
      <path d="M50 56 L48 32 L70 46 Z M150 56 L152 32 L130 46 Z" fill="#ffc9d6"/>
      <path fill-rule="evenodd" d="M100 30 C178 30 182 160 100 162 C18 160 22 30 100 30 Z M100 66 C146 66 150 150 100 150 C50 150 54 66 100 66 Z" fill="#ffad5c" ${S}/>
      <path d="M86 36 L90 48 M100 34 V48 M114 36 L110 48" stroke="#e07b2a" stroke-width="4" stroke-linecap="round"/>` },
  helm: { sembunyikanRambut: false, gambar: () => `
      <circle cx="100" cy="102" r="74" fill="#bde0fe" fill-opacity="0.12" stroke="${OL}" stroke-width="4"/>
      <circle cx="100" cy="102" r="74" fill="none" stroke="#f4f6fb" stroke-width="6" stroke-opacity="0.8"/>
      <path d="M52 66 Q70 40 100 36" fill="none" stroke="#fff" stroke-width="7" stroke-linecap="round" stroke-opacity="0.9"/>
      <rect x="84" y="22" width="32" height="12" rx="5" fill="#dfe4ee" ${S}/>` },
};

export function avatar({ g = 'L', kulit = '#ffe9d6', rambut = '#6b4226', baju = 'kaos', kepala = 'none', ekspresi = 'bulat' }) {
  const b = BAJU[baju], k = KEPALA[kepala], R = RAMBUT[g];
  const kaki = b.rok
    ? `<path d="M64 200 L136 200 L144 222 Q100 230 56 222 Z" fill="${b.celana}" ${S}/>
       <rect x="78" y="220" width="16" height="16" fill="${kulit}" ${S}/><rect x="106" y="220" width="16" height="16" fill="${kulit}" ${S}/>`
    : `<rect x="74" y="200" width="22" height="34" rx="6" fill="${b.celana}" ${S}/><rect x="104" y="200" width="22" height="34" rx="6" fill="${b.celana}" ${S}/>`;
  return `
  ${k.sembunyikanRambut ? '' : R.belakang(rambut)}
  ${kaki}
  <ellipse cx="84" cy="240" rx="16" ry="9" fill="${b.sepatu}" ${S}/><ellipse cx="116" cy="240" rx="16" ry="9" fill="${b.sepatu}" ${S}/>
  <path d="M68 162 Q48 172 46 192 Q48 202 58 198 Q62 186 72 180 Z" fill="${b.lengan}" ${S}/>
  <path d="M132 162 Q152 172 154 192 Q152 202 142 198 Q138 186 128 180 Z" fill="${b.lengan}" ${S}/>
  <circle cx="52" cy="198" r="9" fill="${kulit}" ${S}/><circle cx="148" cy="198" r="9" fill="${kulit}" ${S}/>
  <path d="M74 150 Q66 152 64 166 L60 200 Q60 208 70 208 L130 208 Q140 208 140 200 L136 166 Q134 152 126 150 Z" fill="${b.badan}" ${S}/>
  ${b.detail()}
  ${k.sembunyikanRambut ? '' : `<circle cx="42" cy="112" r="11" fill="${kulit}" ${S}/><circle cx="158" cy="112" r="11" fill="${kulit}" ${S}/>`}
  <ellipse cx="100" cy="104" rx="60" ry="54" fill="${kulit}" ${S}/>
  ${EKSPRESI[ekspresi]}
  <ellipse cx="66" cy="126" rx="10" ry="5.5" fill="#ff8fa3" opacity="0.55"/><ellipse cx="134" cy="126" rx="10" ry="5.5" fill="#ff8fa3" opacity="0.55"/>
  <path d="M94 128 Q100 134 106 128" fill="none" ${S}/>
  ${k.sembunyikanRambut ? '' : R.depan(rambut)}
  ${k.gambar()}`;
}
