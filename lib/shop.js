// Gói nạp bằng tiền thật và cửa hàng bằng xu. Quản trị chỉnh được tất cả ngay trong game.
import { randomBytes, createHmac, timingSafeEqual } from 'node:crypto';
import { Bad, tidy } from './core.js';
import { one, give } from './daily.js';
import { ps } from './pass.js';
import { PRG } from './price.js';
import { getCfg, setCfg, getUser, putUser, getOrder, putOrder, logOrder } from './store.js';

const g = (k, n, id) => (id ? { k, id, n } : { k, n });
export const BASE = {
  ver: 3,
  top: [
    { id: 'f1', n: 'Gói Nạp Lần Đầu', v: 49000, on: 1, f: 1, g: [g('hero', 1, 'scarlett'), g('gem', 200), g('cg', 2), g('rnd', 1)] },
    { id: 'g1', n: 'Nhúm Gem', v: 10000, on: 1, g: [g('gem', 100)] },
    { id: 'g2', n: 'Túi Gem', v: 20000, on: 1, g: [g('gem', 210)] },
    { id: 'g3', n: 'Hộp Gem', v: 50000, on: 1, g: [g('gem', 530)] },
    { id: 'g4', n: 'Hòm Gem', v: 100000, on: 1, g: [g('gem', 1080)] },
    { id: 'g5', n: 'Kho Gem', v: 200000, on: 1, g: [g('gem', 2200)] },
    { id: 'g6', n: 'Mỏ Gem', v: 400000, on: 1, g: [g('gem', 4500)] },
    { id: 'g7', n: 'Kho Báu Hoàng Gia', v: 800000, on: 1, g: [g('gem', 9200)] },
    { id: 'g8', n: 'Ngai Vàng Pentara', v: 1500000, on: 1, g: [g('gem', 17500)] },
    { id: 't1', n: 'Túi Xu', v: 10000, on: 1, g: [g('gold', 1200)] },
    { id: 't2', n: 'Rương Khởi Hành', v: 20000, on: 1, g: [g('gold', 2500), g('dust', 150)] },
    { id: 't3', n: 'Kho Bạc', v: 50000, on: 1, g: [g('gold', 6800), g('cs', 3)] },
    { id: 't4', n: 'Kho Nhật Thực', v: 100000, on: 1, g: [g('gold', 14500), g('cg', 3), g('dust', 500)] },
    { id: 't5', n: 'Kho Lãnh Chúa', v: 200000, on: 1, g: [g('gold', 31000), g('cg', 8), g('dust', 1200)] },
    { id: 't6', n: 'Ngân Khố Pentara', v: 500000, on: 1, g: [g('gold', 82000), g('cg', 20), g('dust', 4000)] },
  ],
  gem: [
    { id: 'm1', n: 'Rương Trăng Bạc', v: 27, on: 1, g: [g('cs', 1)] },
    { id: 'm2', n: 'Rương Nhật Thực', v: 67, on: 1, g: [g('cg', 1)] },
    { id: 'm3', n: 'Mười Rương Nhật Thực', v: 640, on: 1, g: [g('cg', 10)] },
    { id: 'm4', n: 'Bụi Ấn', v: 100, on: 1, g: [g('dust', 400)] },
    { id: 'm5', n: 'Kho Bụi Ấn', v: 1000, on: 1, g: [g('dust', 4200)] },
    { id: 'm6', n: 'Túi Vàng', v: 100, on: 1, g: [g('gold', 1200)] },
    { id: 'm9', n: 'Tướng Ngẫu Nhiên, một ngày', v: 40, on: 1, g: [g('rnd', 1)] },
    { id: 'm7', n: 'Vật Phẩm Ngẫu Nhiên', v: 75, on: 1, g: [g('relic', 1, 'x')] },
    { id: 'm8', n: 'Hành Trang Chiến Binh', v: 120, on: 1, g: [g('item', 4, 'atk'), g('item', 4, 'sh'), g('item', 3, 'en')] },
  ],
  shop: [
    { id: 's1', n: 'Vật Phẩm Ngẫu Nhiên', v: 900, on: 1, g: [g('relic', 1, 'x')] },
    { id: 's7', n: 'Tướng Ngẫu Nhiên, một ngày', v: 700, on: 1, g: [g('rnd', 1)] },
    { id: 's2', n: 'Bụi Ấn', v: 600, on: 1, g: [g('dust', 200)] },
    { id: 's3', n: 'Bùa Cuồng Nộ', v: 420, on: 1, g: [g('item', 3, 'atk')] },
    { id: 's4', n: 'Bùa Hộ Thể', v: 380, on: 1, g: [g('item', 3, 'sh')] },
    { id: 's5', n: 'Tinh Thể Ấn', v: 420, on: 1, g: [g('item', 2, 'en')] },
    { id: 's6', n: 'Giày Gió', v: 300, on: 1, g: [g('item', 3, 'spd')] },
    { id: 'b1', n: 'Huyết Nguyệt Điện', v: 3000, on: 1, g: [g('bg', 1, 'crimson')] },
    { id: 'b2', n: 'Rừng Cổ Ngọc', v: 3000, on: 1, g: [g('bg', 1, 'jade')] },
    { id: 'b3', n: 'Băng Cung', v: 4500, on: 1, g: [g('bg', 1, 'frost')] },
    { id: 'b4', n: 'Đền Nguyệt Anh', v: 4500, on: 1, g: [g('bg', 1, 'sakura')] },
    { id: 'b5', n: 'Thái Dương Điện', v: 6000, on: 1, g: [g('bg', 1, 'sun')] },
    { id: 'b6', n: 'Vực Tinh Không', v: 8000, on: 1, g: [g('bg', 1, 'void')] },
  ],
};
// cấu hình lưu từ trước khi có gem thì ghép thêm gói gem và quầy gem
export const shopCfg = async () => { const c = await getCfg('shop'); return c ? renew(c) : BASE; };
// cấu hình lưu từ bảng giá cũ: lấy giá mới cho các món có sẵn, giữ nguyên những món quản trị tự thêm
const renew = (c) => { if (c.ver === BASE.ver) return c; if (c.ver === 2) { const x = BASE.top.find((q) => q.id === 'g8'), t = c.top.filter((q) => q.id !== 'g8'), i = t.findIndex((q) => q.id === 'g7'); t.splice(i < 0 ? t.length : i + 1, 0, x); return { ...c, ver: BASE.ver, top: t }; } const m = (k) => { const own = new Set(BASE[k].map((x) => x.id)); return [...BASE[k], ...(c[k] || []).filter((x) => !own.has(x.id))].slice(0, 40); }; return { ver: BASE.ver, top: m('top'), shop: m('shop'), gem: m('gem') }; };
export function cleanShop(c) {
  const list = (L, lo, hi) => {
    if (!Array.isArray(L) || L.length > 40) throw new Bad('gift');
    const seen = new Set();
    return L.map((x) => {
      const id = String(x?.id || ''), n = tidy(x?.n).slice(0, 40), v = Math.trunc(+x?.v);
      if (!/^[a-z][a-z0-9]{0,11}$/.test(id) || seen.has(id) || !n || !(v >= lo && v <= hi)) throw new Bad('price');
      if (!Array.isArray(x.g) || x.g.length < 1 || x.g.length > 4) throw new Bad('gift');
      seen.add(id);
      const s = Math.trunc(+x.s) || 0, e = Math.trunc(+x.e) || 0;
      if (s && !(s >= lo && s < v)) throw new Bad('sale');
      return { id, n, v, ...(s ? { s, e } : {}), ...(x.f ? { f: 1 } : {}), on: x.on ? 1 : 0, g: x.g.map(one) };
    });
  };
  return { ver: BASE.ver, top: list(c?.top, 2000, 50e6), shop: list(c?.shop, 1, 5e6), gem: list(c?.gem ?? BASE.gem, 1, 1e6) };
}

/* ---- nơi nhận tiền ---- */
export const BANK = { TPB: ['TPBank', '970423'], MB: ['MBBank', '970422'], ACB: ['ACB', '970416'], VTB: ['VietinBank', '970415'], STB: ['Sacombank', '970403'], VPB: ['VPBank', '970432'], VCB: ['Vietcombank', '970436'], BIDV: ['BIDV', '970418'] };
export const newKey = () => randomBytes(24).toString('hex');
export async function payCfg() { return (await getCfg('pay')) || { on: 0, bank: 'TPB', acc: '', name: '', key: '' }; }
export function cleanPay(p, old) {
  const bank = BANK[p?.bank] ? p.bank : 'TPB', acc = String(p?.acc || '').replace(/\s/g, ''), name = tidy(p?.name).toUpperCase().slice(0, 50);
  if (acc && !/^[0-9A-Za-z]{4,19}$/.test(acc)) throw new Bad('acc');
  if (p?.on && !old.po && (!acc || !name)) throw new Bad('acc');
  return { on: p?.on ? 1 : 0, bank, acc, name, key: old.key || newKey(), ...(old.po ? { po: old.po } : {}) };
}
export const savePay = (p) => setCfg('pay', p);
// bản gửi cho bàn quản trị: ba khóa payOS không bao giờ rời máy chủ, chỉ báo đã có hay chưa
export const showPay = ({ po, ...p }) => ({ ...p, po: po ? 1 : 0, poe: po?.e || '', wh: po?.w ? 1 : 0 });

/* ---- payOS: tạo mã QR riêng từng đơn, tiền về thẳng tài khoản đã liên kết ---- */
const PO = 'https://api-merchant.payos.vn', SITE = 'https://pentara-arena.vercel.app';
const sha = (k, t) => createHmac('sha256', k).update(t).digest('hex');
const eq = (a, b) => { const x = Buffer.from(String(a)), y = Buffer.from(String(b)); return x.length === y.length && timingSafeEqual(x, y); };
/** Mã đơn đổi qua lại giữa chữ và số vì payOS chỉ nhận số */
export const codeNum = (c) => [...c.slice(3)].reduce((n, x) => n * 32 + AB.indexOf(x), 1);
export const numCode = (n) => { let s = '', k = Math.trunc(+n); if (!(k >= 32 ** 7 && k < 2 * 32 ** 7)) return null; for (let i = 0; i < 7; i++) { s = AB[k % 32] + s; k = Math.floor(k / 32); } return 'PTR' + s; };
export const poSign = (d, key) => sha(key, Object.keys(d).sort().map((k) => { let v = d[k]; if (v === null || v === undefined || v === 'null' || v === 'undefined') v = ''; else if (typeof v === 'object') v = JSON.stringify(Array.isArray(v) ? v.map((o) => (o && typeof o === 'object' ? Object.fromEntries(Object.entries(o).sort(([a], [b]) => (a < b ? -1 : 1))) : o)) : v); return `${k}=${v}`; }).join('&'));
export const poCheck = (b, po) => !!(po?.k && b?.data && typeof b.data === 'object' && b.signature && eq(poSign(b.data, po.k), String(b.signature).toLowerCase()));
async function poCall(po, path, data) {
  const r = await fetch(PO + path, { method: data ? 'POST' : 'GET', headers: { 'content-type': 'application/json', 'x-client-id': po.c, 'x-api-key': po.a }, ...(data ? { body: JSON.stringify(data) } : {}), signal: AbortSignal.timeout(9000) });
  return r.json().catch(() => ({ code: String(r.status) }));
}
export async function poCreate(po, d) {
  const q = { orderCode: codeNum(d.c), amount: d.v, description: d.c.slice(3), cancelUrl: SITE + '/', returnUrl: SITE + '/' };
  const j = await poCall(po, '/v2/payment-requests', { ...q, expiredAt: Math.floor(Date.now() / 1000) + 1800, signature: poSign(q, po.k) });
  if (j.code !== '00' || !j.data?.qrCode) { console.error('payos', String(j.code), String(j.desc || '').slice(0, 120)); return null; }
  return j.data;
}
/** Hỏi thẳng payOS đơn đã đủ tiền chưa, phòng khi tin báo bị lạc */
export async function poPaid(po, d) { const j = await poCall(po, '/v2/payment-requests/' + codeNum(d.c)).catch(() => null); return j?.code === '00' && j.data?.status === 'PAID' && +j.data.amountPaid >= d.v ? +j.data.amountPaid : 0; }
export async function poHook(po) { const j = await poCall(po, '/confirm-webhook', { webhookUrl: SITE + '/api/pay' }).catch(() => null); return j?.code === '00' ? '' : String(j?.desc || 'payOS chưa trả lời').slice(0, 120); }
export const cleanPo = (p) => { const f = (x) => String(x || '').trim(), c = f(p?.c), a = f(p?.a), k = f(p?.k); if (![c, a, k].every((x) => /^[\w-]{16,128}$/.test(x))) throw new Bad('pokey'); return { c, a, k, w: 0, e: '' }; };
export const BINS = { 970452: 'KienlongBank', 970426: 'MSB', 970448: 'OCB', 970424: 'Shinhan Bank' };

/* ---- đơn nạp: PTR + 7 ký tự, dễ đọc, không lẫn O với 0 ---- */
const AB = 'ABCDEFGHJKLMNPQRSTUVWXYZ23456789';
export const newCode = () => 'PTR' + [...randomBytes(7)].map((b) => AB[b & 31]).join('');
export const findCode = (t) => (String(t || '').toUpperCase().replace(/[^A-Z0-9]/g, '').match(/PTR[A-HJ-NP-Z2-9]{7}/) || [])[0] || null;
export const brief = (o) => ({ c: o.c, u: o.n, p: o.p, v: o.v, s: o.s, t: o.t, d: o.d || 0, a: o.a || 0 });

/** Đã có tướng trong gói thì đổi sang gem đúng bằng giá tướng đó, để không ai mua phải thứ mình có rồi. */
export const fitPack = (x, u) => (x.f ? x.g.map((r) => (r.k === 'hero' && u.s?.own?.[r.id] ? g('gem', PRG[r.id] || 500) : r)) : x.g);

/** Cộng quà của đơn đúng một lần. Mã đơn nằm trong chính hồ sơ người chơi nên gọi lại bao nhiêu lần cũng không cộng thêm. */
export async function settle(o, amount, by) {
  if (o.s === 'paid') return true;
  // người chơi có thể đang lưu tiến trình cùng lúc, nên cộng xong thì đọc lại để chắc phần quà còn đó
  for (let k = 0; k < 4; k++) {
    const u = await getUser(o.i);
    if (!u) return false;
    if ((u.pd || []).includes(o.c)) { if (k) break; else { k = 9; continue; } }
    if (o.pass) { const q = ps(u); if (q.b) u.g = Math.min(5e6, (u.g | 0) + Math.round(o.v / 100)); else q.b = 1; } else give(u.s, o.g, u); // đã có Pass thì trả lại bằng gem
    if (o.f) u.fp = 1;
    u.x = (u.x | 0) + Math.floor(o.v / 1000);
    u.pd = [o.c, ...(u.pd || [])].slice(0, 80);
    if (!(await putUser(o.i, u, true, true))) return false;
    await new Promise((r) => setTimeout(r, 350));
  }
  o.s = 'paid'; o.a = amount; o.d = Date.now(); o.by = by;
  await putOrder(o); await logOrder(brief(o), true);
  return true;
}
export { getOrder, putOrder, logOrder };
