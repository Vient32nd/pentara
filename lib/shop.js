// Gói nạp bằng tiền thật và cửa hàng bằng xu. Quản trị chỉnh được tất cả ngay trong game.
import { randomBytes } from 'node:crypto';
import { Bad, tidy } from './core.js';
import { one, give } from './daily.js';
import { ps } from './pass.js';
import { getCfg, setCfg, getUser, putUser, getOrder, putOrder, logOrder } from './store.js';

const g = (k, n, id) => (id ? { k, id, n } : { k, n });
export const BASE = {
  top: [
    { id: 'g1', n: 'Nhúm Gem', v: 10000, on: 1, g: [g('gem', 100)] },
    { id: 'g2', n: 'Túi Gem', v: 20000, on: 1, g: [g('gem', 210)] },
    { id: 'g3', n: 'Hộp Gem', v: 50000, on: 1, g: [g('gem', 540)] },
    { id: 'g4', n: 'Hòm Gem', v: 100000, on: 1, g: [g('gem', 1120)] },
    { id: 'g5', n: 'Kho Gem', v: 200000, on: 1, g: [g('gem', 2300)] },
    { id: 'g6', n: 'Mỏ Gem', v: 500000, on: 1, g: [g('gem', 6000)] },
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
    { id: 'm7', n: 'Vật Phẩm Ngẫu Nhiên', v: 75, on: 1, g: [g('relic', 1, 'x')] },
    { id: 'm8', n: 'Hành Trang Chiến Binh', v: 120, on: 1, g: [g('item', 4, 'atk'), g('item', 4, 'sh'), g('item', 3, 'en')] },
  ],
  shop: [
    { id: 's1', n: 'Vật Phẩm Ngẫu Nhiên', v: 900, on: 1, g: [g('relic', 1, 'x')] },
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
export const shopCfg = async () => { const c = await getCfg('shop'); if (!c) return BASE; return c.gem ? c : { top: [...BASE.top.filter((x) => x.g[0].k === 'gem'), ...c.top], shop: c.shop, gem: BASE.gem }; };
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
      return { id, n, v, ...(s ? { s, e } : {}), on: x.on ? 1 : 0, g: x.g.map(one) };
    });
  };
  return { top: list(c?.top, 2000, 50e6), shop: list(c?.shop, 1, 5e6), gem: list(c?.gem ?? BASE.gem, 1, 1e6) };
}

/* ---- nơi nhận tiền ---- */
export const BANK = { TPB: ['TPBank', '970423'], MB: ['MBBank', '970422'], ACB: ['ACB', '970416'], VTB: ['VietinBank', '970415'], STB: ['Sacombank', '970403'], VPB: ['VPBank', '970432'], VCB: ['Vietcombank', '970436'], BIDV: ['BIDV', '970418'] };
export const newKey = () => randomBytes(24).toString('hex');
export async function payCfg() { return (await getCfg('pay')) || { on: 0, bank: 'TPB', acc: '', name: '', key: '' }; }
export function cleanPay(p, old) {
  const bank = BANK[p?.bank] ? p.bank : 'TPB', acc = String(p?.acc || '').replace(/\s/g, ''), name = tidy(p?.name).toUpperCase().slice(0, 50);
  if (acc && !/^[0-9A-Za-z]{4,19}$/.test(acc)) throw new Bad('acc');
  if (p?.on && (!acc || !name)) throw new Bad('acc');
  return { on: p?.on ? 1 : 0, bank, acc, name, key: old.key || newKey() };
}
export const savePay = (p) => setCfg('pay', p);

/* ---- đơn nạp: PTR + 7 ký tự, dễ đọc, không lẫn O với 0 ---- */
const AB = 'ABCDEFGHJKLMNPQRSTUVWXYZ23456789';
export const newCode = () => 'PTR' + [...randomBytes(7)].map((b) => AB[b & 31]).join('');
export const findCode = (t) => (String(t || '').toUpperCase().replace(/[^A-Z0-9]/g, '').match(/PTR[A-HJ-NP-Z2-9]{7}/) || [])[0] || null;
export const brief = (o) => ({ c: o.c, u: o.n, p: o.p, v: o.v, s: o.s, t: o.t, d: o.d || 0, a: o.a || 0 });

/** Cộng quà của đơn đúng một lần. Mã đơn nằm trong chính hồ sơ người chơi nên gọi lại bao nhiêu lần cũng không cộng thêm. */
export async function settle(o, amount, by) {
  if (o.s === 'paid') return true;
  // người chơi có thể đang lưu tiến trình cùng lúc, nên cộng xong thì đọc lại để chắc phần quà còn đó
  for (let k = 0; k < 4; k++) {
    const u = await getUser(o.i);
    if (!u) return false;
    if ((u.pd || []).includes(o.c)) { if (k) break; else { k = 9; continue; } }
    if (o.pass) { const q = ps(u); if (q.b) u.g = Math.min(5e6, (u.g | 0) + Math.round(o.v / 100)); else q.b = 1; } else give(u.s, o.g, u); // đã có Pass thì trả lại bằng gem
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
