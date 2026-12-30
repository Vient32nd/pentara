import { vipLv } from './vip.js';
import { createHash, createHmac, randomBytes, scryptSync, timingSafeEqual } from 'node:crypto';
import { RAR } from './heroes.js';
import { Down } from './db.js';

export const json = (d, status = 200, h = {}) => Response.json(d, { status, headers: { 'Cache-Control': 'no-store', ...h } });
export class Bad extends Error { constructor(code, status = 400, extra) { super(code); this.code = code; this.status = status; this.extra = extra; } }

/** Bọc hàm xử lý: bắt lỗi, chặn trang lạ gọi vào, trả mã lỗi gọn. */
export const wrap = (fn) => async (req) => {
  try {
    const o = req.headers.get('origin'), h = req.headers.get('x-forwarded-host') || req.headers.get('host');
    if (req.method !== 'GET' && o && new URL(o).host !== h) throw new Bad('origin', 403);
    return await fn(req);
  } catch (e) {
    if (e instanceof Down) return json({ e: 'server' }, 503);
    if (e instanceof Bad) return json({ e: e.code, ...e.extra }, e.status);
    console.error(req.method, new URL(req.url).pathname, e);
    return json({ e: /suspend|quota|limit/i.test(String(e?.message)) ? 'full' : 'server' }, 503);
  }
};
export async function body(req, max = 48000) {
  const t = await req.text();
  if (t.length > max) throw new Bad('big', 413);
  try { const j = JSON.parse(t || '{}'); if (j && typeof j === 'object' && !Array.isArray(j)) return j; } catch {}
  throw new Bad('json');
}

/* ---- tên, mật khẩu ---- */
export const tidy = (n) => String(n ?? '').normalize('NFC').replace(/\s+/g, ' ').trim();
export const okName = (n) => /^[\p{L}\p{N}][\p{L}\p{M}\p{N} ._-]{1,14}[\p{L}\p{M}\p{N}._-]$/u.test(n);
export const idOf = (n) => createHash('sha256').update('pentara|' + tidy(n).toLowerCase()).digest('hex').slice(0, 24);
const kdf = (p, s) => scryptSync(String(p).normalize('NFKC'), s, 32, { N: 16384, r: 8, p: 1 });
export const hash = (p) => { const s = randomBytes(16); return `s1$${s.toString('base64url')}$${kdf(p, s).toString('base64url')}`; };
export const check = (p, h) => { const [, s, k] = String(h).split('$'); if (!k) return false; const a = kdf(p, Buffer.from(s, 'base64url')), b = Buffer.from(k, 'base64url'); return a.length === b.length && timingSafeEqual(a, b); };

/* ---- thẻ phiên và vé đấu, đều ký bằng khóa suy từ bí mật của dự án ---- */
const seed = process.env.AUTH_SECRET || process.env.BLOB_READ_WRITE_TOKEN || (process.env.PENTARA_FAKE ? 'local' : '');
const KEY = seed && createHash('sha256').update('pentara-sign|' + seed).digest();
const mac = (s) => createHmac('sha256', KEY).update(s).digest('base64url');
export const sign = (o) => { if (!KEY) throw new Error('missing secret'); const p = Buffer.from(JSON.stringify(o)).toString('base64url'); return p + '.' + mac(p); };
export function open(t) {
  if (!KEY) throw new Error('missing secret');
  const [p, m] = String(t || '').split('.');
  if (!p || !m) return null;
  const a = Buffer.from(m), b = Buffer.from(mac(p));
  if (a.length !== b.length || !timingSafeEqual(a, b)) return null;
  try { const o = JSON.parse(Buffer.from(p, 'base64url')); return o.x && o.x < Date.now() ? null : o; } catch { return null; }
}
const pv = (h) => createHash('sha256').update(h).digest('base64url').slice(0, 10);
export const session = (id, u) => sign({ k: 's', i: id, p: pv(u.p), x: Date.now() + 180 * 86400e3 });
export function who(req) {
  const o = open((req.headers.get('authorization') || '').replace(/^Bearer /, ''));
  if (!o || o.k !== 's') throw new Bad('auth', 401);
  return o;
}
export const same = (o, u) => { if (!u || pv(u.p) !== o.p) throw new Bad('auth', 401); return boost(u); };
/** Tài khoản quản trị luôn đủ mọi tướng, cấp tối đa, và VIP cao nhất. */
export const boost = (u) => { if (u.s?.own && vipLv(u.x | 0) >= 10 && !u.s.own.lucien) u.s.own.lucien = 1; // quà VIP 10: hoàng tử Grata
  if (u.a) { u.x = Math.max(u.x | 0, 5000); if (u.s) for (const h in RAR) u.s.own[h] = 10; } return u; };

/* ---- chặn dò mật khẩu, theo từng máy chủ đang chạy ---- */
const HIT = new Map();
export const ip = (req) => (req.headers.get('x-forwarded-for') || '').split(',')[0].trim() || 'x';
export function hit(key, n, ms) {
  const t = Date.now(), a = (HIT.get(key) || []).filter((x) => t - x < ms);
  a.push(t); HIT.set(key, a);
  if (HIT.size > 5000) HIT.clear();
  if (a.length > n) throw new Bad('slow', 429, { s: Math.ceil((ms - (t - a[0])) / 1000) });
}

/* ---- làm sạch tiến trình gửi lên ---- */
const I = (x, a, b) => (Number.isFinite(+x) ? Math.max(a, Math.min(b, Math.trunc(+x))) : a);
const ID = /^[a-z][a-z0-9_]{1,19}$/;
const obj = (o) => (o && typeof o === 'object' && !Array.isArray(o) ? o : {});
const map = (o, f) => Object.fromEntries(Object.entries(obj(o)).filter(([k]) => ID.test(k)).slice(0, 160).map(([k, v]) => [k, f(v)]));
const BAG = ['atk', 'sh', 'en', 'spd', 'tp', 'horn'];
/** Thống kê trọn đời: hạ gục, sát thương, đòn mạnh nhất, giờ chơi, số trận từng tướng. */
function cleanSt(e) {
  if (!e || typeof e !== 'object') return undefined;
  const h = {};
  for (const [k, v] of Object.entries(obj(e.h)).filter(([k]) => ID.test(k)).slice(0, 110)) h[k] = [I(v?.[0], 0, 1e5), I(v?.[1], 0, 1e5)];
  return { ko: I(e.ko, 0, 1e6), dmg: I(e.dmg, 0, 2e9), top: I(e.top, 0, 99999), pt: I(e.pt, 0, 4e7), sk: I(e.sk, 0, 9999), rp: I(e.rp, 0, 20000), h };
}
/** Tiến trình khám phá: vùng, giai đoạn, rương đã mở, túi đồ. */
function cleanEx(e) {
  if (!e || typeof e !== 'object') return undefined;
  const r = {}, q = {}, bag = {};
  for (let i = 0; i < 10; i++) {
    const x = e.r?.[i];
    if (x && typeof x === 'object') r[i] = { s: I(x.s, 0, 4), k: I(x.k, 0, 9), o: I(x.o, 0, 9), ch: I(x.ch, 0, 255), t: I(x.t, 0, 99999), ...(i === 9 && x.j && typeof x.j === 'object' ? { j: { t: String(x.j.t).slice(0, 2), a: I(x.j.a, 0, 99), m: I(x.j.m, 1, 99), ...(RAR[x.j.h] ? { h: x.j.h } : {}) } } : {}) };
    if (e.q?.[i]) q[i] = I(e.q[i], 0, 999);
  }
  for (const k of BAG) if (e.bag?.[k]) bag[k] = I(e.bag[k], 0, 99);
  return { c: I(e.c, 0, 9), m: I(e.m, 0, 9), cy: I(e.cy, 0, 99), r, bag, soul: I(e.soul, 0, 999), q };
}
/** Nhiệm vụ trong ngày: tiến độ và phần đã nhận. */
const cleanDq = (q) => (q && /^\d{4}-\d\d-\d\d$/.test(q.d) ? { d: q.d, p: Array.from({ length: 6 }, (_, i) => I(q.p?.[i], 0, 1e7)), c: I(q.c, 0, 63) } : undefined);
export function clean(s) {
  if (obj(s).v !== 1) return null;
  const id = (x) => (ID.test(x) ? x : null), own = map(s.own, (v) => I(v, 1, 10));
  return {
    v: 1, gold: I(s.gold, 0, 5e6), dust: I(s.dust, 0, 5e5), own,
    dupes: Object.fromEntries(['R', 'SR', 'SSR', 'UR', 'EX', 'SX'].map((k) => [k, I(s.dupes?.[k], 0, 999)])), parts: map(s.parts, (v) => Array.from({ length: 5 }, (_, i) => I(v?.[i], 0, 99))), relics: map(s.relics, (v) => I(v, 0, 9)),
    eq: Array.from({ length: 3 }, (_, i) => id(s.eq?.[i])), sel: id(s.sel) || 'rhen', wish: id(s.wish), pity: I(s.pity, 0, 200), pitx: I(s.pitx, 0, 1000), pits: I(s.pits, 0, 5000),
    tower: I(s.tower, 0, 90), free: { b: I(s.free?.b, 0, 99), s: I(s.free?.s, 0, 99), g: I(s.free?.g, 0, 99) },
    bg: id(s.bg), bgs: map(s.bgs, () => 1), win: I(s.win, 0, 1e5), loss: I(s.loss, 0, 1e5), hint: I(s.hint, 0, 99), ex: cleanEx(s.ex), st: cleanSt(s.st), tut: I(s.tut, 0, 9), dq: cleanDq(s.dq), lv: s.lv ? { x: I(s.lv.x, 0, 5e6), c: I(s.lv.c, 0, 100) } : undefined, pp: /^\d{4}-\d\d$/.test(s.pp?.m) ? { m: s.pp.m, x: I(s.pp.x, 0, 9999) } : undefined, bdg: map(s.bdg, (v) => I(v, 0, 9999)), rk: map(s.rk, (v) => I(v, 0, 7)),
  };
}
/* ---- mùa hạng: mỗi tháng một mùa theo giờ Việt Nam, đầu tháng ai cũng về bậc đầu ---- */
export const month = (t = Date.now()) => new Date(t + 7 * 3600e3).toISOString().slice(0, 7);
export const today7 = () => new Date(Date.now() + 7 * 3600e3).getUTCDate();
export function season(u) {
  const m = month();
  if (u.r?.m !== m) u.r = { rp: 0, w: 0, l: 0, s: 0, m, ...(u.r?.m ? { o: u.r.rp } : {}) };
  return u.r;
}
export const pub = (u) => boost(u) && ({ name: u.n, v: u.v, save: u.s, r: season(u), g: u.g | 0, x: u.x | 0, ...(u.ml?.length ? { ml: u.ml } : {}), ...(u.fp ? { fp: 1 } : {}), tr: Object.fromEntries(Object.entries(u.tr || {}).filter(([, e]) => e > Date.now())), ...(u.ps?.m === month() ? { ps: u.ps } : {}), ...(u.a ? { a: 1 } : {}) });
