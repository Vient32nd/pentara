// Pass tháng: 30 bậc, mỗi bậc 100 điểm. Hàng miễn phí ai cũng có, hàng Pass mở bằng 30.000đ hoặc gem.
import { month, today7 } from './core.js';
const g = (k, n, id) => (id ? { k, id, n } : { k, n });
export const TIERS = 30, STEP = 100, LV_GEM = 25;
const FREE = { 1: g('gold', 200), 3: g('cb', 1), 5: g('dust', 40), 7: g('item', 2, 'atk'), 9: g('gold', 300), 11: g('cb', 1), 13: g('item', 2, 'spd'), 15: g('cs', 1), 17: g('dust', 60), 19: g('gold', 400), 21: g('item', 2, 'sh'), 23: g('cb', 2), 25: g('relic', 1, 'x'), 27: g('dust', 100), 30: g('cg', 1) };
const PAID = { 2: g('gold', 600), 3: g('cs', 1), 4: g('dust', 150), 5: g('gem', 20), 6: g('relic', 1, 'x'), 7: g('cg', 1), 9: g('gold', 800), 10: g('gem', 30), 11: g('item', 3, 'en'), 12: g('cs', 2), 13: g('dust', 250), 14: g('relic', 1, 'x'), 16: g('gold', 1000), 17: g('cg', 1), 18: g('gem', 30), 19: g('item', 4, 'atk'), 20: g('gold', 1200), 21: g('dust', 300), 23: g('cg', 2), 24: g('gem', 30), 25: g('relic', 2, 'x'), 26: g('gold', 1500), 27: g('cs', 3), 28: g('gem', 40), 29: g('cg', 3) };
const PART = [1, 8, 15, 22, 30];
/** Quà của bậc t. p=1: hàng Pass, h: tướng của tháng. */
export const gift = (t, p, h, T) => {
  if (!T) return base(t, p, h);
  const x = T[t - 1]?.[p];
  return x ? (x.k === 'part' ? { ...x, id: h } : x) : null;
};
const base = (t, p, h) => (p ? (PART.includes(t) ? { k: 'part', id: h, i: PART.indexOf(t), n: 1 } : PAID[t]) : FREE[t]) || null;
export const table = (h, T) => Array.from({ length: TIERS }, (_, i) => [gift(i + 1, 0, h, T), gift(i + 1, 1, h, T)]);
/** Trạng thái Pass của người chơi trong tháng này. b: đã mở, f/p: các bậc đã nhận (bit), l: bậc mua thêm bằng gem. */
export function ps(u) { const m = month(); if (u.ps?.m !== m) u.ps = { m, b: 0, f: 0, p: 0, l: 0 }; return u.ps; }
/** Điểm lấy từ tiến trình đã lưu, chặn ở mức một ngày kiếm được tối đa. */
export const xp = (u) => { const q = u.s?.pp; return q && q.m === month() ? Math.min(q.x, today7() * 260) : 0; };
export const tier = (u) => Math.min(TIERS, Math.floor(xp(u) / STEP) + ps(u).l);
