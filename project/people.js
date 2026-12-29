// "Chhe Chooriyan": Sana, Ammi (all three wear the same face) and the bangle hand
import * as K from './engine/horror.js';
export * from './lib.js';
const T = K.T, PI = Math.PI;
export const sana = (f = {}, o = {}) => K.person({ name: 'sana', dress: '#8a2f4f', veil: '#a33a5e', trim: '#d9b45a', seed: 5, ...o, f: { skin: '#cf9670', jaw: 0.84, lipc: '#96404a', seed: 27, ...f } });
export const ammi = (f = {}, o = {}) => K.person({ name: 'ammi', dress: '#1d5548', veil: '#27705d', trim: '#d9b45a', seed: 6, ...o, f: { skin: '#b97f5c', age: 0.5, pin: true, seed: 12, freckle: 0.4, jaw: 1.08, ...f } });
/* a raised hand with n bangles that can be counted */
export function chooriHaath(n, { skin = '#b97f5c', col = '#e0261f', claw = 0 } = {}) {
  const G = new T.Group(), s = K.flat(skin, { roughness: 0.6 });
  const h = K.hand({ side: 1, curl: 0.08, spread: 0.12, skin, claw }); h.position.y = 0.15; G.add(h);
  G.add(K.mesh(new T.CylinderGeometry(0.36, 0.5, 4.2, 40), s, [0, -2.0, 0]));
  for (let i = 0; i < n; i++) { const y = -0.25 - i * 0.34, r = 0.43 + i * 0.012; const b = K.mesh(new T.TorusGeometry(r, 0.085, 16, 64), K.flat(i % 2 ? '#e8b63a' : col, { roughness: 0.25, metalness: 0.3 }), [0, y, 0]); b.rotation.x = PI / 2 + 0.06; G.add(b); }
  return G;
}
