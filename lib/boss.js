// Boss trong cung điện của Silas: mỗi ngày một tướng, mỗi tuần một tướng, ai cũng gặp cùng một người.
import { Bad, sign, open } from './core.js';
import { HERO, RAR } from './heroes.js';
import { today, give } from './daily.js';

export const TRY = 1; // một trận, trong trận có ba mạng
export const GIFT = {
  d: [{ k: 'gold', n: 1200 }, { k: 'dust', n: 150 }, { k: 'cs', n: 1 }],
  w: [{ k: 'gold', n: 4000 }, { k: 'dust', n: 500 }, { k: 'cg', n: 1 }],
};
// tuần bắt đầu từ thứ hai, giờ Việt Nam
export const week = (t = Date.now()) => { const d = new Date(t + 7 * 3600e3), k = (d.getUTCDay() + 6) % 7; return new Date(d.getTime() - k * 864e5).toISOString().slice(0, 10); };
const rnd = (s) => { let h = 2166136261; for (const c of s) h = Math.imul(h ^ c.charCodeAt(0), 16777619); h ^= h >>> 15; h = Math.imul(h, 2246822507); h ^= h >>> 13; return h >>> 0; };
const LIST = HERO.filter((h) => RAR[h] === 'SX' || RAR[h] === 'GX');
export function who(k, hide = []) {
  const L = LIST.filter((h) => !hide.includes(h)), A = L.length ? L : LIST, w = A[rnd('w' + week()) % A.length];
  if (k === 'w') return w;
  const B = A.length > 1 ? A.filter((h) => h !== w) : A, at = (s) => B[rnd('d' + s) % B.length], d = today(), y = today(Date.now() - 864e5);
  return B.length > 1 && at(d) === at(y) ? B[(B.indexOf(at(d)) + 1) % B.length] : at(d); // không lặp lại người hôm qua
}
const cell = (u, k) => { const id = k === 'w' ? week() : today(), b = u.b?.[k]; return b && b.i === id ? b : { i: id, n: 0, w: 0 }; };
export const view = (u, hide) => Object.fromEntries(['d', 'w'].map((k) => { const b = cell(u, k); return [k, { h: who(k, hide), left: b.w ? 0 : Math.max(0, TRY - b.n), won: b.w, g: GIFT[k] }]; }));
export function start(u, i, k, hide) {
  if (k !== 'd' && k !== 'w') throw new Bad('op');
  const b = cell(u, k);
  if (b.w) throw new Bad('claimed', 409);
  if (b.n >= TRY) throw new Bad('notry', 409);
  u.b = { ...u.b, [k]: { ...b, n: b.n + 1 } };
  return { h: who(k, hide), t: sign({ k: 'b', i, b: k, d: b.i, n: b.n + 1, h: who(k, hide), a: Date.now(), x: Date.now() + 40 * 60e3 }) };
}
export function end(u, i, tk, win) {
  const t = open(tk);
  if (!t || t.k !== 'b' || t.i !== i) throw new Bad('ticket');
  if (Date.now() - t.a < 25e3) throw new Bad('fast');
  const b = u.b?.[t.b];
  if (!b || b.i !== t.d || b.n !== t.n) throw new Bad('used', 409);
  if (b.w) throw new Bad('claimed', 409);
  if (!win) return [];
  u.b = { ...u.b, [t.b]: { ...b, w: 1 } };
  const L = [...GIFT[t.b]];
  if (t.b === 'w') L.push({ k: 'part', id: t.h, i: Math.floor(Math.random() * 5) });
  return give(u.s, L, u);
}
