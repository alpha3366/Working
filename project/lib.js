import * as K from './engine/horror.js';
const T = K.T;
export const FL = -5;
export const put = (o, x = 0, y = 0, z = 0, ry = 0, s = 1) => { o.position.set(x, y, z); o.rotation.y = ry; o.scale.setScalar(s); return o; };
/* light: warm = the family's lamp, cold = the truth */
export function lit(S, m = 'warm', k = 1) {
  const P = { warm: ['#ffbd85', 2.1, '#3f78ff', 3.4, 0.5], cold: ['#9dbbf0', 1.35, '#2f6bff', 3.6, 0.5], back: ['#ffa060', 1.6, '#3f78ff', 3.8, 0.36], dawn: ['#c9d6e8', 2.2, '#ffb48a', 1.2, 1.0] }[m];
  const l = new T.DirectionalLight(P[0], P[1] * k); l.position.set(5, 4.2, 8); l.castShadow = true; l.shadow.mapSize.set(2048, 2048); Object.assign(l.shadow.camera, { left: -9, right: 9, top: 8, bottom: -10, far: 50 }); l.shadow.bias = -0.0008; l.shadow.normalBias = 0.03; l.shadow.intensity = 0.82; S.add(l);
  S.add(new T.HemisphereLight('#6d86c0', '#3a1a10', P[4])); const r = new T.DirectionalLight(P[2], P[3]); r.position.set(-6, 3, -3); S.add(r);
}
/* kitchen seen from the floor seats; mat = the long eating mat */
export function rasoi(S, { tint = '#184a94', lamp = 55, lx = 3.3, ly = 1.6, lz = -5.2, mat = true, ...o } = {}) {
  const r = K.room({ z: -6, tint, ...o }); r.scale.setScalar(1.15); r.position.set(0, FL, 0); S.add(r); if (lamp) { const l = K.lantern(lamp); l.position.set(lx, ly, lz); S.add(l); }
  if (mat) { const q = K.mesh(new T.BoxGeometry(5.4, 0.08, 22), K.cloth('#5c2030', { rep: [2, 8], motif: 'rgba(230,170,80,.45)', seam: false }), [0, FL + 0.05, -2]); q.castShadow = false; S.add(q); }
}
/* light from below: turns any face into a mask */
export const neeche = (S, c = '#ffb878', i = 12, x = 0, z = 3) => { const l = new T.PointLight(c, i, 9); l.position.set(x, -3.1, z); S.add(l); return l; };
/* lightning: bijli(S) in build, chamak(S, t, [1.2, ...]) in anim */
export const bijli = (S, x = 3, z = -12) => { const l = new T.DirectionalLight('#a9c8ff', 0); l.name = 'bijli'; l.position.set(x, 6, z); S.add(l); const h = new T.HemisphereLight('#a9c8ff', '#20304a', 0); h.name = 'bijli2'; S.add(h); };
export const chamak = (S, t, at) => { let k = 0; for (const a of at) { const d = t - a; if (d >= 0 && d < 0.55) k = Math.max(k, d < 0.06 ? 1 : d < 0.12 ? 0.15 : d < 0.2 ? 0.85 : 0.6 * (1 - (d - 0.2) / 0.35)); } S.getObjectByName('bijli').intensity = 4.2 * k; S.getObjectByName('bijli2').intensity = 1.3 * k; return k; };
/* night and rain outside an open door */
export const raat = (S, z = -15) => { const r = K.rain(420); r.position.z = z - 6; S.add(r); const l = new T.PointLight('#4f86ff', 60, 20); l.position.set(1, 2, z + 1); S.add(l); };
const dhundla = (g, k) => { g.traverse((o) => { const m = o.material; if (m && !m.emissiveMap && m.color) m.color.multiplyScalar(k); }); return g; };
