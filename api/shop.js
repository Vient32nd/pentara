import { wrap, json, body, Bad, who, same, hit, pub } from '../lib/core.js';
import { getUser, putUser, orderLog } from '../lib/store.js';
import { give } from '../lib/daily.js';
import { isAdmin } from '../lib/admin.js';
import { BASE, shopCfg, cleanShop, BANK, newKey, payCfg, cleanPay, savePay, newCode, brief, settle, getOrder, putOrder, logOrder } from '../lib/shop.js';
import { setCfg } from '../lib/store.js';

const view = (c, p) => ({ top: c.top.filter((x) => x.on), shop: c.shop.filter((x) => x.on), pay: p.on && p.acc ? 1 : 0 });
const bankOf = (p) => ({ bank: BANK[p.bank][0], bin: BANK[p.bank][1], acc: p.acc, name: p.name });

// GET: hàng đang bán. GET ?o=MÃ: xem đơn đã vào tiền chưa, có rồi thì kèm tiến trình mới
export const GET = wrap(async (req) => {
  const o = who(req), u = same(o, await getUser(o.i)), c = new URL(req.url).searchParams.get('o');
  if (c) {
    hit('oc:' + o.i, 400, 1800e3);
    const d = /^PTR[A-Z0-9]{7}$/.test(c) ? await getOrder(c) : null;
    if (!d || d.i !== o.i) throw new Bad('order', 404);
    return json({ s: d.s, ...(d.s === 'paid' ? { gift: d.g, ...pub(u) } : {}) });
  }
  return json(view(await shopCfg(), await payCfg()));
});

export const POST = wrap(async (req) => {
  const o = who(req), b = await body(req, 40000);
  hit('sh:' + o.i, 80, 600e3);
  const u = same(o, await getUser(o.i));
  if (b.op === 'buy') { // mua bằng xu
    const x = (await shopCfg()).shop.find((q) => q.id === b.id && q.on);
    if (!x) throw new Bad('gone', 404);
    if (x.v !== b.v) throw new Bad('newprice', 409);
    if (x.g.every((r) => r.k === 'bg' && u.s.bgs?.[r.id])) throw new Bad('own', 409);
    if (u.s.gold < x.v) throw new Bad('gold', 409);
    u.s.gold -= x.v;
    const gift = give(u.s, x.g);
    if (!(await putUser(o.i, u))) throw new Bad('full', 503);
    return json({ gift, ...pub(u) });
  }
  if (b.op === 'order') { // tạo đơn nạp
    hit('or:' + o.i, 8, 3600e3);
    const x = (await shopCfg()).top.find((q) => q.id === b.id && q.on), p = await payCfg();
    if (!x) throw new Bad('gone', 404);
    if (!p.on || !p.acc) throw new Bad('nopay', 409);
    if (x.v !== b.v) throw new Bad('newprice', 409);
    const d = { c: newCode(), i: o.i, n: u.n, p: x.n, v: x.v, g: x.g, s: 'wait', t: Date.now() };
    await putOrder(d); await logOrder(brief(d));
    return json({ c: d.c, v: d.v, p: d.p, ...bankOf(p) });
  }
  if (!isAdmin(o, u)) throw new Bad('admin', 403);
  if (b.op === 'adm') return json({ ...(await shopCfg()), payc: await payCfg(), banks: Object.entries(BANK).map(([k, v]) => [k, v[0]]), log: await orderLog() });
  if (b.op === 'set' || b.op === 'reset') { const c = b.op === 'reset' ? BASE : cleanShop(b.cfg); if (!(await setCfg('shop', c))) throw new Bad('full', 503); return json(c); }
  if (b.op === 'pay') { const p = cleanPay(b.pay, await payCfg()); if (b.key) p.key = newKey(); if (!(await savePay(p))) throw new Bad('full', 503); return json({ payc: p }); }
  if (b.op === 'ok' || b.op === 'no') { // duyệt hoặc hủy tay
    const d = await getOrder(String(b.c || ''));
    if (!d) throw new Bad('order', 404);
    if (b.op === 'ok') { if (!(await settle(d, d.v, 'admin'))) throw new Bad('server', 503); } else if (d.s === 'wait') { d.s = 'no'; await putOrder(d); await logOrder(brief(d), true); }
    return json({ log: await orderLog() });
  }
  throw new Bad('op');
});
