// Những thứ quản trị chỉnh cho cả máy chủ: tướng ẩn, sự kiện, Pass tháng, giảm giá rương và mảnh.
import { randomBytes } from 'node:crypto';
import { Bad, month, tidy } from './core.js';
import { getCfg, setCfg } from './store.js';
import { RAR, HERO } from './heroes.js';
import { one } from './daily.js';
import { weekly, WEEK, PRG } from './price.js';
import { TIERS } from './pass.js';

const GO = ['', 'shop top', 'shop gem', 'shop item', 'shop fx', 'daily pass', 'daily quest', 'packs', 'roster', 'rank', 'tower', 'explore'];
export const PASSH = HERO.filter((h) => RAR[h] !== 'C');
const ROT = HERO.filter((h) => RAR[h] === 'UR');
const I = (x, a, b, d = a) => (Number.isFinite(+x) ? Math.max(a, Math.min(b, Math.trunc(+x))) : d);
// hai công tắc tổng của quản trị: mon tiền và giao dịch, promo mọi khuyến mãi
let PROMO = 1;
const read = async () => ({ hide: [], ev: [], off: { ch: 0, pt: 0, e: 0 }, ...(await getCfg('live')), pass: { on: 1, v: 30000, s: 0, e: 0, h: {}, ...(await getCfg('live'))?.pass } });
export const live = async () => { const L = { mon: 1, promo: 1, ...(await read()) }; PROMO = L.promo; return L; };
/** Chặn mọi việc mua bán bằng tiền thật và gem khi quản trị đã tắt. */
export const needMon = async () => { if (!(await live()).mon) throw new Bad('monoff', 409); };
export const saveLive = async (d) => { if (!(await setCfg('live', d))) throw new Bad('full', 503); return d; };
/** Đang giảm giá thì trả giá khuyến mãi, hết hạn thì tự về giá gốc. x.v: giá gốc, x.s: giá giảm, x.e: hạn. */
export const onSale = (x) => !!PROMO && !!x.s && x.s < x.v && (!x.e || Date.now() < x.e);
export const price = (x) => (onSale(x) ? x.s : x.v);
export const offOf = (L, k) => (L.promo && L.off[k] && (!L.off.e || Date.now() < L.off.e) ? L.off[k] : 0);
export const cut = (v, p) => Math.max(1, Math.round((v * (100 - p)) / 100));
/** Tướng của Pass trong tháng: quản trị chọn, chưa chọn thì xoay vòng các tướng Thần thoại. */
export function passHero(L, m = month()) {
  if (PASSH.includes(L.pass.h[m])) return L.pass.h[m];
  const [y, k] = m.split('-').map(Number), P = ROT.filter((h) => !L.hide.includes(h));
  return P[(y * 12 + k) % P.length] || 'valdemar';
}
export const passView = (L) => ({ on: L.pass.on && L.mon ? 1 : 0, m: month(), h: passHero(L), v: price(L.pass), ...(onSale(L.pass) ? { o: L.pass.v, e: L.pass.e } : {}), g: Math.round(price(L.pass) / 100), img: L.pass.img || '' });
// công thức đổi tướng mặc định; quản trị sửa được
export const FX0 = [['leoric', ['blaise', 'drake'], 8000], ['theron', ['ozrath', 'helianthe'], 0], ['paradox', ['erebus', 'lumen'], 0], ['auren', ['rowan', 'bastian', 'juno', 'nerissa', 'regina', 'vesta', 'edmund', 'ravenna', 'archer', 'silvan', 'lorelei', 'marisol'], 0]].map(([h, q, d]) => ({ h, q, d, on: 1 }));
export function cleanFx(L) {
  if (!Array.isArray(L) || L.length > 40) throw new Bad('gift');
  const seen = new Set();
  return L.map((x) => {
    const h = String(x?.h || ''), q = [...new Set(Array.isArray(x?.q) ? x.q.map(String) : [])].filter((i) => RAR[i] && i !== h).slice(0, 12);
    if (!RAR[h] || !q.length || seen.has(h)) throw new Bad('fx');
    seen.add(h);
    return { h, q, d: I(x.d, 0, 5e5), on: x.on ? 1 : 0 };
  });
}
export const evView = (L, t = Date.now()) => L.ev.filter((x) => x.on && (!x.a || t >= x.a) && (!x.b || t < x.b)).map(({ on, ...x }) => x);
/** Giảm giá tuần: on bật tắt, p phần trăm, h danh sách quản trị tự chọn (để trống thì máy xoay vòng). */
export const wkCfg = (L) => ({ on: 1, p: WEEK, h: [], ...L.wk });
export const wkList = (L) => { const w = wkCfg(L); return !w.on || !L.promo ? [] : w.h.length ? w.h.filter((h) => PRG[h] && !L.hide.includes(h)) : weekly(L.hide); };
export const cleanWk = (w) => ({ on: w?.on ? 1 : 0, p: I(w?.p, 1, 90, WEEK), h: [...new Set(Array.isArray(w?.h) ? w.h.map(String) : [])].filter((h) => PRG[h]).slice(0, 12) });
export const view = (L) => ({ mon: L.mon ? 1 : 0, promo: L.promo ? 1 : 0, hide: L.hide, ev: evView(L), pass: passView(L), fx: L.fx || FX0, off: { ch: offOf(L, 'ch'), pt: offOf(L, 'pt') }, wk: wkList(L), wp: wkCfg(L).p });
/** Phần trăm đang giảm cho mảnh của một tướng: lấy mức lớn hơn giữa giảm chung và tướng của tuần. */
export const heroOff = (L, h) => Math.max(offOf(L, 'pt'), wkList(L).includes(h) ? wkCfg(L).p : 0);
export const cleanEv = (x, old) => {
  const n = tidy(x?.n).slice(0, 60), d = String(x?.d ?? '').normalize('NFC').replace(/\r/g, '').trim().slice(0, 900);
  if (!n) throw new Bad('evname');
  const a = I(x.a, 0, 4e12), b = I(x.b, 0, 4e12);
  if (a && b && b <= a) throw new Bad('evtime');
  return { id: old?.id || 'e' + randomBytes(5).toString('hex'), n, d, a, b, go: GO.includes(x.go) ? x.go : '', on: x.on ? 1 : 0, img: old?.img || '' };
};
export function cleanPass(p, old) {
  const v = I(p?.v, 2000, 50e6, 30000), s = I(p?.s, 0, 50e6), h = { ...old.h };
  if (s && (s < 2000 || s >= v)) throw new Bad('sale');
  for (const [m, id] of Object.entries(p?.h || {})) if (/^\d{4}-\d\d$/.test(m)) { if (!id) delete h[m]; else if (PASSH.includes(id)) h[m] = id; }
  for (const m in h) if (m < month(Date.now() - 100 * 86400e3)) delete h[m];
  let t = old.t || null;
  if (p?.t === null) t = null; // về quà mẫu
  else if (Array.isArray(p?.t)) {
    if (p.t.length !== TIERS) throw new Bad('gift');
    t = p.t.map((r) => [0, 1].map((q) => { const x = r?.[q]; if (!x) return null; if (x.k === 'part') { const i = Math.trunc(+x.i); if (!(i >= 0 && i < 5)) throw new Bad('gift'); return { k: 'part', i, n: 1 }; } return one(x); }));
  }
  return { on: p?.on ? 1 : 0, v, s, e: I(p?.e, 0, 4e12), h, t, img: old.img || '' };
}
export const cleanOff = (o) => ({ ch: I(o?.ch, 0, 90), pt: I(o?.pt, 0, 90), e: I(o?.e, 0, 4e12) });
