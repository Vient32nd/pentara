import { createHash, timingSafeEqual } from 'node:crypto';
import { wrap, json, body, Bad, hit, ip } from '../lib/core.js';
import { payCfg, poCheck, numCode, findCode, settle, getOrder, logOrder, brief } from '../lib/shop.js';

// Dịch vụ theo dõi biến động số dư (SePay) gọi vào đây mỗi khi tài khoản có tiền vào.
// Kiểm tra khóa, tìm mã đơn trong nội dung chuyển khoản, đủ tiền thì cộng quà ngay.
const h = (s) => createHash('sha256').update(String(s)).digest();
export const POST = wrap(async (req) => {
  hit('py:' + ip(req), 600, 600e3);
  const p = await payCfg(), sig = req.headers.get('authorization') ? null : await body(req), ok = json({ success: true });
  if (sig) { // payOS báo tiền về: chữ ký đúng mới xử lý
    if (!p.po || !poCheck(sig, p.po)) throw new Bad('key', 401);
    const c = numCode(sig.data.orderCode), a = Math.trunc(+sig.data.amount) || 0;
    if (!c || a <= 0 || sig.data.code !== '00') return ok; // gồm cả tin thử lúc payOS kiểm tra địa chỉ
    const o = await getOrder(c);
    if (!o || o.s === 'paid') return ok;
    if (a < o.v) { await logOrder({ ...brief(o), s: 'less', a }, true); return ok; }
    if (!(await settle(o, a, 'payos'))) throw new Bad('server', 503);
    return ok;
  }
  const k = (req.headers.get('authorization') || '').replace(/^Apikey\s+/i, '');
  if (!p.key || !timingSafeEqual(h(k), h(p.key))) throw new Bad('key', 401);
  const b = await body(req), done = json({ success: true });
  if (b.transferType !== 'in') return done;
  const c = findCode(b.code) || findCode(b.content) || findCode(b.description), a = Math.trunc(+b.transferAmount) || 0;
  if (!c || a <= 0) return done; // tiền vào không phải của game
  const o = await getOrder(c);
  if (!o) { await logOrder({ c, u: '?', p: 'Mã không khớp đơn nào', v: 0, s: 'odd', t: Date.now(), a }, true); return done; }
  if (o.s === 'paid') return done;
  if (a < o.v) { await logOrder({ ...brief(o), s: 'less', a }, true); return done; }
  if (!(await settle(o, a, 'bank'))) throw new Bad('server', 503); // báo lỗi để bên kia gọi lại
  return done;
});
