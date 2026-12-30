// Quà đăng nhập: cấu hình, kiểm tra và cộng quà vào tiến trình. Ngày tính theo giờ Việt Nam.
import { Bad } from './core.js';

import { HERO, RAR } from './heroes.js';
import { rollTrial } from './price.js';
// mảnh đã có rồi thì đổi ra bụi ấn
const PDUST = { R: 15, SR: 45, SSR: 120, UR: 320, EX: 1400, SX: 2600 };
export const HALL = ['crimson', 'void', 'sakura', 'frost', 'sun', 'jade'];
export const RELIC = ['core', 'claw', 'glass', 'boot', 'fang', 'rage', 'ward', 'pinion', 'lens', 'cell'];
const ITEM = ['atk', 'sh', 'en', 'spd', 'tp', 'horn'];
const TOP = { gem: 1000000, gold: 1000000, dust: 100000, cb: 50, cs: 50, cg: 50, item: 50, relic: 5, hero: 1, bg: 1, rnd: 1 };

const TR = { k: 'rnd', n: 1 };
/** d: bảy ngày đầu. a: bảy phần quà xoay vòng cho những ngày sau đó. */
export const BASE = {
  d: [
    [{ k: 'gold', n: 300 }, { k: 'cb', n: 1 }], [{ k: 'dust', n: 100 }, TR], [{ k: 'cs', n: 1 }],
    [{ k: 'relic', id: 'x', n: 1 }], [{ k: 'gold', n: 600 }, TR], [{ k: 'cg', n: 1 }], [{ k: 'hero', id: 'valdemar', n: 1 }],
  ],
  a: [
    [{ k: 'gold', n: 300 }, TR], [{ k: 'relic', id: 'x', n: 1 }], [{ k: 'dust', n: 150 }, { k: 'item', id: 'spd', n: 2 }],
    [{ k: 'cs', n: 1 }, TR], [{ k: 'gold', n: 500 }, { k: 'item', id: 'atk', n: 2 }], [{ k: 'relic', id: 'x', n: 1 }, { k: 'item', id: 'sh', n: 2 }], [{ k: 'cg', n: 1 }, TR],
  ],
  ver: 2,
};
/** Lịch quà lưu từ trước khi có Tướng ngẫu nhiên: chèn thêm vào những ngày còn chỗ. */
export const renew = (c) => { if (!c) return BASE; if (c.ver === BASE.ver) return c; const put = (w, D) => w.map((l, i) => (D.includes(i) && l.length < 3 && !l.some((r) => r.k === 'rnd') ? [...l, TR] : l)); return { ver: BASE.ver, d: put(c.d, [1, 4]), a: put(c.a, [0, 3, 6]) }; };
export const one = (r) => {
  if (!r || !TOP[r.k]) throw new Bad('gift');
  const n = Math.trunc(+r.n);
  if (!(n >= 1 && n <= TOP[r.k])) throw new Bad('gift');
  if (r.k === 'hero') { if (!HERO.includes(r.id)) throw new Bad('gift'); return { k: 'hero', id: r.id, n: 1 }; }
  if (r.k === 'bg') { if (!HALL.includes(r.id)) throw new Bad('gift'); return { k: 'bg', id: r.id, n: 1 }; }
  if (r.k === 'relic') { if (r.id !== 'x' && !RELIC.includes(r.id)) throw new Bad('gift'); return { k: 'relic', id: r.id, n }; }
  if (r.k === 'item') { if (!ITEM.includes(r.id)) throw new Bad('gift'); return { k: 'item', id: r.id, n }; }
  return { k: r.k, n };
};
/** Kiểm tra cấu hình admin gửi lên: đủ 7 + 7 ngày, mỗi ngày một đến ba món. */
export function cleanCfg(c) {
  const wk = (w) => {
    if (!Array.isArray(w) || w.length !== 7) throw new Bad('gift');
    return w.map((l) => { if (!Array.isArray(l) || l.length < 1 || l.length > 3) throw new Bad('gift'); return l.map(one); });
  };
  return { ver: BASE.ver, d: wk(c?.d), a: wk(c?.a) };
}
export const today = (t = Date.now()) => new Date(t + 7 * 3600e3).toISOString().slice(0, 10);
export const giftOf = (cfg, day) => (day <= 7 ? cfg.d[day - 1] : cfg.a[(day - 8) % 7]);
export const state = (u) => { const c = u.d?.c | 0, got = u.d?.l === today(); return { c, got: got ? 1 : 0, day: got ? c : c + 1, vg: u.vg === today() ? 1 : 0 }; };

/** Cộng quà vào s, trả về danh sách thực nhận (vật phẩm ngẫu nhiên đã chọn, tướng trùng đã quy đổi). */
export function give(s, list, u, rnd = Math.random) {
  const out = [];
  for (const r of list) {
    if (r.k === 'gem') { if (u) { u.g = Math.min(5e6, (u.g | 0) + r.n); out.push(r); } }
    else if (r.k === 'rnd') {
      if (!u) continue;
      const t = Date.now(), L = (u.tr = Object.fromEntries(Object.entries(u.tr || {}).filter(([, e]) => e > t)));
      const h = rollTrial((x) => s.own[x] || L[x], rnd);
      if (h) { L[h] = t + 86400e3; out.push({ k: 'rnd', id: h, n: 1, e: L[h] }); } else { s.dust = Math.min(5e5, s.dust + 300); out.push({ k: 'dust', n: 300, dup: 1 }); }
    } else if (r.k === 'gold') { s.gold = Math.min(5e6, s.gold + r.n); out.push(r); }
    else if (r.k === 'dust') { s.dust = Math.min(5e5, s.dust + r.n); out.push(r); }
    else if (r.k === 'part') {
      const p = (s.parts[r.id] ||= [0, 0, 0, 0, 0]);
      if (s.own[r.id] || p[r.i]) { const n = PDUST[RAR[r.id]] || 100; const d = (s.dupes ||= {}); d[RAR[r.id]] = Math.min(999, (d[RAR[r.id]] || 0) + 1); s.dust = Math.min(5e5, s.dust + n); out.push({ k: 'dust', n, dup: 1 }); } else { p[r.i] = 1; out.push(r); }
    } else if (r.k[0] === 'c') { const k = r.k[1]; s.free[k] = Math.min(99, s.free[k] + r.n); out.push(r); }
    else if (r.k === 'item') {
      s.ex ||= { c: 0, m: 0, cy: 0, r: {}, bag: { atk: 1, sh: 1, tp: 1 }, soul: 0, q: {} };
      s.ex.bag[r.id] = Math.min(99, (s.ex.bag[r.id] || 0) + r.n); out.push(r);
    } else if (r.k === 'relic') {
      for (let i = 0; i < r.n; i++) {
        const open = RELIC.filter((x) => (s.relics[x] || 0) < 5), id = r.id !== 'x' ? r.id : open[Math.floor(rnd() * open.length)];
        if (!id || (s.relics[id] || 0) >= 5) { s.dust = Math.min(5e5, s.dust + 60); out.push({ k: 'dust', n: 60, dup: 1 }); } else { s.relics[id] = (s.relics[id] || 0) + 1; out.push({ k: 'relic', id, n: 1, lv: s.relics[id] }); }
      }
    } else if (r.k === 'bg') { (s.bgs ||= {})[r.id] = 1; out.push(r); } else if (r.k === 'hero') {
      const lv = s.own[r.id];
      if (!lv) { s.own[r.id] = 1; out.push({ ...r, nw: 1 }); }
      else if (lv < 10) { s.own[r.id] = lv + 1; out.push({ ...r, lv: lv + 1 }); }
      else { s.dust = Math.min(5e5, s.dust + 500); out.push({ k: 'dust', n: 500, dup: 1 }); }
    }
  }
  return out;
}
