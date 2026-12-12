// Avatar 3D bergaya figur mainan: dibangun dari bentuk dasar, bagian-bagiannya bisa diganti (item).
import * as THREE from 'three';

const V = (x, y, z) => new THREE.Vector3(x, y, z);

function mat(color, o = {}) {
  return new THREE.MeshPhysicalMaterial({
    color, roughness: 0.55, clearcoat: 0.25, clearcoatRoughness: 0.5, ...o,
  });
}

function mesh(geo, m, pos = [0, 0, 0], scale = [1, 1, 1], rot = [0, 0, 0]) {
  const x = new THREE.Mesh(geo, m);
  x.position.set(...pos); x.scale.set(...scale); x.rotation.set(...rot);
  x.castShadow = true; x.receiveShadow = true;
  return x;
}

function stripes(base, stripe, n) {
  const c = document.createElement('canvas'); c.width = 16; c.height = 512;
  const g = c.getContext('2d');
  g.fillStyle = base; g.fillRect(0, 0, 16, 512);
  g.fillStyle = stripe; const h = 512 / (n * 2);
  for (let i = 0; i < n; i++) g.fillRect(0, i * 2 * h + h * 0.5, 16, h);
  const t = new THREE.CanvasTexture(c);
  t.colorSpace = THREE.SRGBColorSpace; t.wrapS = t.wrapT = THREE.RepeatWrapping;
  return t;
}

// Kepala: elipsoid. Titik dan normal di permukaannya untuk menempelkan mata, alis, rambut.
const HR = 0.62, HS = [1.05, 0.95, 0.95];
const A = HR * HS[0], B = HR * HS[1], C = HR * HS[2];
function onHead(dir, lift = 0) {
  const d = dir.clone().normalize();
  const t = 1 / Math.sqrt((d.x / A) ** 2 + (d.y / B) ** 2 + (d.z / C) ** 2);
  const p = d.multiplyScalar(t);
  const n = V(p.x / A ** 2, p.y / B ** 2, p.z / C ** 2).normalize();
  return { p: p.add(n.clone().multiplyScalar(lift)), n };
}
function stick(parent, obj, dir, lift, spin = 0) {
  const { p, n } = onHead(dir, lift);
  const g = new THREE.Group();
  g.position.copy(p);
  parent.add(g);
  g.lookAt(p.clone().add(n));          // +z menghadap keluar permukaan
  g.rotateZ(spin);
  g.add(obj);
  return g;
}
const faceDir = (x, y) => V(x / A, y / B, Math.sqrt(Math.max(0, 1 - (x / A) ** 2 - (y / B) ** 2)));

export const PRESET = {
  pria: {
    skin: '#f6c7a5', hair: 'pendek', hairColor: '#4a2e22', eye: '#2b1a12',
    top: { type: 'kaos', base: '#fff3df', stripe: '#f2a33a' },
    bottom: { type: 'jins', color: '#3e5778' }, shoe: '#b36b3e',
  },
};

export function buildAvatar(o) {
  const root = new THREE.Group();
  const skin = mat(o.skin, { roughness: 0.6, clearcoat: 0.1, sheen: 0.4, sheenColor: new THREE.Color('#ffd9c8') });
  const hairM = mat(o.hairColor, { roughness: 0.45, clearcoat: 0.4 });

  // ---------- Kepala ----------
  const head = new THREE.Group();
  head.add(mesh(new THREE.SphereGeometry(HR, 64, 48), skin, [0, 0, 0], HS));
  const white = mat('#ffffff', { roughness: 0.2, clearcoat: 1 });
  const iris = mat(o.eye, { roughness: 0.15, clearcoat: 1 });
  const pupil = mat('#0b0705', { roughness: 0.1, clearcoat: 1 });
  const shine = new THREE.MeshBasicMaterial({ color: '#ffffff' });
  for (const s of [-1, 1]) {
    const eye = new THREE.Group();
    eye.add(mesh(new THREE.SphereGeometry(0.125, 32, 24), white, [0, 0, -0.03], [0.95, 1.12, 0.45]));
    eye.add(mesh(new THREE.SphereGeometry(0.098, 32, 24), iris, [0.004 * s, -0.008, 0.0], [1, 1.12, 0.38]));
    eye.add(mesh(new THREE.SphereGeometry(0.055, 24, 16), pupil, [0.004 * s, -0.01, 0.02], [1, 1.12, 0.3]));
    eye.add(mesh(new THREE.SphereGeometry(0.03, 16, 12), shine, [0.035, 0.045, 0.04], [1, 1, 0.3]));
    eye.add(mesh(new THREE.SphereGeometry(0.014, 12, 8), shine, [-0.035, -0.045, 0.035], [1, 1, 0.3]));
    stick(head, eye, faceDir(0.215 * s, -0.03), 0.0);
    const brow = mesh(new THREE.CapsuleGeometry(0.022, 0.12, 6, 12), hairM, [0, 0, 0], [1, 1, 0.6], [0, 0, Math.PI / 2 + 0.12 * s]);
    stick(head, brow, faceDir(0.22 * s, 0.17), 0.012);
    const ear = mesh(new THREE.SphereGeometry(0.12, 24, 16), skin, [0, 0, 0], [0.55, 1, 0.75]);
    if (o.hair !== 'hijab') stick(head, ear, V(s, -0.05, -0.05), -0.02);
    const blush = new THREE.Mesh(new THREE.CircleGeometry(0.085, 32),
      new THREE.MeshBasicMaterial({ color: '#ff8f80', transparent: true, opacity: 0.35, depthWrite: false }));
    stick(head, blush, faceDir(0.35 * s, -0.15), 0.004);
  }
  stick(head, mesh(new THREE.SphereGeometry(0.045, 24, 16), mat('#efae8a'), [0, 0, 0], [1.15, 0.9, 0.7]), faceDir(0, -0.09), 0.0);
  const mouth = mesh(new THREE.TorusGeometry(0.075, 0.014, 10, 32, Math.PI * 0.7), mat('#8a3b2c'), [0, 0, 0], [1, 1, 0.6], [0, 0, Math.PI * 1.15]);
  stick(head, mouth, faceDir(0, -0.17), 0.0);

  // ---------- Rambut / hijab ----------
  if (o.hair === 'pendek' || o.hair === 'panjang') {
    head.add(mesh(new THREE.SphereGeometry(HR + 0.045, 48, 32), hairM, [0, 0.075, -0.075], HS));
    const tuft = (dir, w, len, spin, lift = 0.015) =>
      stick(head, mesh(new THREE.SphereGeometry(1, 20, 14), hairM, [0, -len * 0.35, 0], [w, len, 0.07]), dir, lift, spin);
    if (o.hair === 'pendek') {
      [[-0.42, 0.62, -0.55], [-0.2, 0.68, -0.45], [0.02, 0.7, -0.35], [0.24, 0.66, -0.25], [0.44, 0.6, -0.15]]
        .forEach(([x, y, sp]) => tuft(V(x, y, 0.75), 0.11, 0.2, sp));
      for (const s of [-1, 1]) [[0.95, 0.25, 0.25], [0.9, 0.45, -0.2], [0.75, 0.6, 0.35]].forEach(([x, y, z]) => tuft(V(x * s, y, z), 0.1, 0.17, 0.25 * s));
      // jambul di ubun-ubun
      for (const [x, z, r] of [[-0.05, -0.1, 0.5], [0.08, -0.2, -0.4], [0.0, 0.05, 0.1]]) {
        const g = stick(head, mesh(new THREE.ConeGeometry(0.07, 0.2, 16), hairM, [0, 0, 0.07], [1, 1, 1], [Math.PI / 2, 0, 0]), V(x, 1, z), -0.02);
        g.rotateX(-0.6); g.rotateY(r);
      }
    } else {
      // poni menyamping + rambut belakang sampai bahu + juntaian depan
      [[-0.45, 0.58, -0.7], [-0.25, 0.66, -0.6], [-0.05, 0.7, -0.5], [0.16, 0.68, -0.35], [0.36, 0.62, -0.2], [0.5, 0.52, -0.05]]
        .forEach(([x, y, sp]) => tuft(V(x, y, 0.75), 0.12, 0.22, sp));
      head.add(mesh(new THREE.CapsuleGeometry(0.5, 0.55, 12, 32), hairM, [0, -0.45, -0.2], [1.3, 1, 0.6]));
      for (const s of [-1, 1]) {
        head.add(mesh(new THREE.CapsuleGeometry(0.11, 0.55, 8, 20), hairM, [0.6 * s, -0.55, 0.05], [1, 1, 0.8], [0.1, 0, -0.12 * s]));
      }
      // jepit rambut (contoh item)
      stick(head, mesh(new THREE.TorusGeometry(0.06, 0.025, 10, 24), mat('#ff6f91', { clearcoat: 1 }), [0, 0, 0], [1, 1, 0.6]), V(0.62, 0.62, 0.55), 0.06);
    }
  } else if (o.hair === 'hijab') {
    const hm = mat(o.hijabColor, { roughness: 0.75, clearcoat: 0.05, side: THREE.DoubleSide, sheen: 0.6, sheenColor: new THREE.Color('#ffffff') });
    // kain penutup kepala: bola lebih besar yang digeser ke belakang; wajah muncul lewat lubang
    // bundar di depan. Tepi lubang (perpotongan dua bola) ditutup gulungan kain.
    const R = 0.675, c = V(0, -0.01, -0.075);
    const k = (c.lengthSq() + HR * HR - R * R) / (2 * c.length());   // jarak bidang potong dari pusat kepala
    const n = c.clone().normalize().negate();
    const ring = Math.sqrt(HR * HR - k * k);
    const hj = new THREE.Group(); hj.scale.set(...HS); head.add(hj);
    hj.add(mesh(new THREE.SphereGeometry(R, 64, 48), hm, c.toArray()));
    const rimM = mesh(new THREE.TorusGeometry(ring + 0.01, 0.05, 16, 72), hm, n.clone().multiplyScalar(-k).toArray());
    rimM.rotation.x = Math.asin(-n.y); hj.add(rimM);
    const drape = new THREE.LatheGeometry(
      [V(0.3, 0.15, 0), V(0.5, 0.0, 0), V(0.66, -0.2, 0), V(0.74, -0.48, 0), V(0.72, -0.55, 0)].map(v => new THREE.Vector2(v.x, v.y)), 64);
    head.add(mesh(drape, hm, [0, -0.62, 0], [1, 1, 0.82]));
  }

  head.position.set(0, 2.3, 0);
  head.rotation.set(-0.04, 0, 0);
  root.add(head);

  // ---------- Badan ----------
  root.add(mesh(new THREE.CylinderGeometry(0.11, 0.12, 0.25, 24), skin, [0, 1.78, 0]));
  const t = o.top;
  let shirtM, sleeveM;
  if (t.stripe) {
    shirtM = mat('#ffffff', { map: stripes(t.base, t.stripe, 6), roughness: 0.7, clearcoat: 0.05 });
    sleeveM = mat('#ffffff', { map: stripes(t.base, t.stripe, 2), roughness: 0.7, clearcoat: 0.05 });
  } else sleeveM = shirtM = mat(t.base, { roughness: 0.7, clearcoat: 0.05 });
  const torso = new THREE.LatheGeometry([[0.0, 0.43], [0.13, 0.42], [0.26, 0.37], [0.31, 0.27], [0.32, 0.0], [0.33, -0.3], [0.335, -0.38], [0.31, -0.405], [0.0, -0.405]]
    .map(([x, y]) => new THREE.Vector2(x, y)).reverse(), 48);
  root.add(mesh(torso, shirtM, [0, 1.4, 0], [1.12, 1, 0.8]));

  const longSleeve = t.type === 'lengan-panjang';
  for (const s of [-1, 1]) {
    const arm = new THREE.Group();
    arm.position.set(0.37 * s, 1.68, 0);
    arm.rotation.z = 0.16 * s;
    if (o.hair !== 'hijab') arm.add(mesh(new THREE.SphereGeometry(0.13, 24, 16), shirtM, [0, -0.02, 0]));
    if (longSleeve) {
      arm.add(mesh(new THREE.CapsuleGeometry(0.1, 0.42, 8, 20), shirtM, [0, -0.3, 0]));
    } else {
      arm.add(mesh(new THREE.CylinderGeometry(0.125, 0.135, 0.2, 24), sleeveM, [0, -0.1, 0]));
      arm.add(mesh(new THREE.CapsuleGeometry(0.085, 0.4, 8, 20), skin, [0, -0.33, 0]));
    }
    arm.add(mesh(new THREE.SphereGeometry(0.1, 24, 16), skin, [0, -0.62, 0.01], [1, 1.1, 0.9]));
    root.add(arm);
  }

  // ---------- Bawahan & sepatu ----------
  const b = o.bottom;
  const bm = mat(b.color, { roughness: 0.8, clearcoat: 0 });
  const shoeM = mat(o.shoe, { roughness: 0.5 });
  const sole = mat('#f4efe6', { roughness: 0.6 });
  const legX = 0.15;
  if (b.type === 'jins') {
    root.add(mesh(new THREE.CylinderGeometry(0.33, 0.31, 0.16, 32), bm, [0, 0.95, 0], [1.08, 1, 0.78]));
    for (const s of [-1, 1]) {
      root.add(mesh(new THREE.CylinderGeometry(0.13, 0.135, 0.8, 24), bm, [legX * s, 0.6, 0]));
      root.add(mesh(new THREE.TorusGeometry(0.135, 0.035, 10, 24), bm, [legX * s, 0.24, 0], [1, 1, 1], [Math.PI / 2, 0, 0]));
    }
  } else if (b.type === 'rok') {
    const skirt = new THREE.LatheGeometry([[0.3, 0.12], [0.33, 0.05], [0.42, -0.25], [0.45, -0.32]].map(([x, y]) => new THREE.Vector2(x, y)), 48);
    root.add(mesh(skirt, mat(b.color, { roughness: 0.8, side: THREE.DoubleSide }), [0, 1.0, 0], [1.05, 1, 0.85]));
    for (const s of [-1, 1]) {
      root.add(mesh(new THREE.CylinderGeometry(0.1, 0.09, 0.62, 20), skin, [legX * s, 0.52, 0]));
      root.add(mesh(new THREE.CylinderGeometry(0.1, 0.1, 0.12, 20), mat('#ffffff', { roughness: 0.9 }), [legX * s, 0.24, 0]));
    }
  } else if (b.type === 'rok-panjang') {
    const skirt = new THREE.LatheGeometry([[0.3, 0.12], [0.34, 0.0], [0.42, -0.5], [0.48, -0.82], [0.47, -0.86]].map(([x, y]) => new THREE.Vector2(x, y)), 48);
    root.add(mesh(skirt, mat(b.color, { roughness: 0.85, side: THREE.DoubleSide }), [0, 1.02, 0], [1, 1, 0.82]));
  }
  for (const s of [-1, 1]) {
    root.add(mesh(new THREE.SphereGeometry(0.15, 24, 16), shoeM, [legX * s, 0.12, 0.06], [0.95, 0.65, 1.45]));
    root.add(mesh(new THREE.CylinderGeometry(0.145, 0.15, 0.05, 24), sole, [legX * s, 0.035, 0.06], [1, 1, 1.5]));
  }
  return root;
}
