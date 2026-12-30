import { wrap, json, body, Bad, who, same, hit, pub } from '../lib/core.js';
import { getUser, putUser, orderLog, getCfg } from '../lib/store.js';
import { give } from '../lib/daily.js';
import { CG, VT } from '../lib/vip.js';
import { PRG, partGem, noCash } from '../lib/price.js';
import { listCodes, saveCodes, redeem } from '../lib/code.js';
import { idOf, tidy } from '../lib/core.js';
import { one } from '../lib/daily.js';
import { isAdmin } from '../lib/admin.js';
import { BASE, shopCfg, cleanShop, BANK, newKey, payCfg, cleanPay, savePay, newCode, showPay, fitPack, poCreate, poPaid, poHook, cleanPo, BINS, brief, settle, getOrder, putOrder, logOrder } from '../lib/shop.js';
import { setCfg } from '../lib/store.js';
import { live, price, onSale, offOf, heroOff, cut, needMon } from '../lib/live.js';
import { ps } from '../lib/pass.js';

// giá đang bán là v; đang khuyến mãi thì kèm giá gốc o và hạn e
const sell = (L, u) => L.filter((x) => x.on && !(x.f && u.fp)).map((x) => ({ id: x.id, n: x.n, on: 1, ...(x.f ? { f: 1 } : {}), g: fitPack(x, u), v: price(x), ...(onSale(x) ? { o: x.v, e: x.e || 0 } : {}) }));
const view = (c, p, u) => ({ top: sell(c.top, u), shop: sell(c.shop, u), gem: sell(c.gem, u), pay: p.on && (p.po || p.acc) ? 1 : 0 });
const bankOf = (p) => ({ bank: BANK[p.bank][0], bin: BANK[p.bank][1], acc: p.acc, name: p.name });

// GET: hàng đang bán. GET ?o=MÃ: xem đơn đã vào tiền chưa, có rồi thì kèm tiến trình mới
export const GET = wrap(async (req) => {
  const o = who(req), u = same(o, await getUser(o.i)), c = new URL(req.url).searchParams.get('o');
  if (c) {
    hit('oc:' + o.i, 400, 1800e3);
    const d = /^PTR[A-Z0-9]{7}$/.test(c) ? await getOrder(c) : null;
    if (!d || d.i !== o.i) throw new Bad('order', 404);
    if (d.po && d.s === 'wait' && Date.now() - d.t > 15e3 && Math.random() < .34) { const p = await payCfg(), a = p.po ? await poPaid(p.po, d) : 0; if (a) await settle(d, a, 'payos'); }
    return json({ s: d.s, ...(d.s === 'paid' ? { gift: d.g, pass: d.pass, ...pub(u) } : {}) });
  }
  const L = await live(), w = view(await shopCfg(), await payCfg(), u);
  return json(L.mon ? w : { ...w, top: [], gem: [], pay: 0 });
});

export const POST = wrap(async (req) => {
  const o = who(req), b = await body(req, 40000);
  hit('sh:' + o.i, 80, 600e3);
  const u = same(o, await getUser(o.i));
  await live(); // đọc công tắc khuyến mãi trước khi tính giá
  if (['gbuy', 'part', 'hero', 'chest', 'order'].includes(b.op)) await needMon();
  // số lượng mua một lần: 1 đến 50, mỗi món phát quà riêng để đồ ngẫu nhiên vẫn ngẫu nhiên
  const qty = ['buy', 'gbuy', 'chest'].includes(b.op) && b.n !== undefined ? b.n : 1;
  if (!Number.isInteger(qty) || qty < 1 || qty > 50) throw new Bad('gone', 400);
  const many = (g, n) => { const L = []; for (let i = 0; i < n; i++) L.push(...give(u.s, g, u)); return L; };
  if (b.op === 'buy') { // mua bằng xu
    const x = (await shopCfg()).shop.find((q) => q.id === b.id && q.on), v = x && price(x);
    if (!x) throw new Bad('gone', 404);
    if (v !== b.v) throw new Bad('newprice', 409);
    if (x.g.every((r) => r.k === 'bg' && u.s.bgs?.[r.id])) throw new Bad('own', 409);
    const n = x.g.some((r) => r.k === 'bg') ? 1 : qty;
    if (u.s.gold < v * n) throw new Bad('gold', 409);
    u.s.gold -= v * n;
    const gift = many(x.g, n);
    if (!(await putUser(o.i, u))) throw new Bad('full', 503);
    return json({ gift, ...pub(u) });
  }
  if (b.op === 'gbuy') { // mua bằng gem
    const x = (await shopCfg()).gem.find((q) => q.id === b.id && q.on), v = x && price(x);
    if (!x) throw new Bad('gone', 404);
    if (v !== b.v) throw new Bad('newprice', 409);
    if ((u.g | 0) < v * qty) throw new Bad('gem', 409);
    u.g -= v * qty; const gift = many(x.g, qty), big = v * qty >= 500;
    if (!(await putUser(o.i, u, big, big))) throw new Bad('full', 503);
    return json({ gift, ...pub(u) });
  }
  if (b.op === 'part') { // ghép một mảnh bằng gem
    const h = String(b.h || ''), i = b.p | 0, L = await live(), v0 = PRG[h] && partGem(h), v = v0 && cut(v0, heroOff(L, h));
    if (!v || noCash(h) || L.hide.includes(h) || i < 0 || i > 4) throw new Bad('gone', 404);
    const p = (u.s.parts[h] ||= [0, 0, 0, 0, 0]);
    if (u.s.own[h] || p[i]) throw new Bad('own', 409);
    if ((u.g | 0) < v) throw new Bad('gem', 409);
    u.g -= v; p[i] = 1;
    if (!(await putUser(o.i, u, v >= 500, v >= 500))) throw new Bad('full', 503);
    return json({ ...pub(u) });
  }
  if (b.op === 'hero') { // mua thẳng cả tướng: chỉ trả tiền những mảnh còn thiếu
    const h = String(b.h || ''), L = await live();
    if (!PRG[h] || noCash(h) || L.hide.includes(h)) throw new Bad('gone', 404);
    if (u.s.own[h]) throw new Bad('ownh', 409);
    const p = u.s.parts[h] || [0, 0, 0, 0, 0], v = p.filter((x) => !x).length * cut(partGem(h), heroOff(L, h));
    if (v !== b.v) throw new Bad('newprice', 409);
    if ((u.g | 0) < v) throw new Bad('gem', 409);
    u.g -= v; u.s.own[h] = 1; u.s.parts[h] = [1, 1, 1, 1, 1];
    if (!(await putUser(o.i, u, true, true))) throw new Bad('full', 503);
    return json({ h, ...pub(u) });
  }
  if (b.op === 'code') { hit('cd:' + o.i, 12, 600e3); return json(await redeem(o.i, b.c)); }
  if (b.op === 'chest') { // rương trả bằng gem
    const v = CG[b.k] && cut(CG[b.k], offOf(await live(), 'ch'));
    if (!v) throw new Bad('gone', 404);
    if ((u.g | 0) < v * qty) throw new Bad('gem', 409);
    if ((u.s.free[b.k] | 0) + qty > 99) throw new Bad('gone', 409);
    u.g -= v * qty; u.s.free[b.k] = (u.s.free[b.k] | 0) + qty;
    if (!(await putUser(o.i, u))) throw new Bad('full', 503);
    return json({ ...pub(u) });
  }
  if (b.op === 'order') { // tạo đơn nạp
    hit('or:' + o.i, 8, 3600e3);
    const L = b.id === 'pass' ? (await live()).pass : null, p = await payCfg();
    const x = L ? L.on && { ...L, n: 'Pass tháng ' + +ps(u).m.slice(5), g: [] } : (await shopCfg()).top.find((q) => q.id === b.id && q.on);
    if (!x) throw new Bad('gone', 404);
    if (!p.on || !(p.po || p.acc)) throw new Bad('nopay', 409);
    if (L && ps(u).b) throw new Bad('ownp', 409);
    if (x.f && u.fp) throw new Bad('first', 409);
    if (price(x) !== b.v) throw new Bad('newprice', 409);
    const d = { c: newCode(), i: o.i, n: u.n, p: x.n, v: price(x), g: L ? [] : fitPack(x, u), ...(L ? { pass: 1 } : {}), ...(x.f ? { f: 1 } : {}), s: 'wait', t: Date.now() };
    let q = null;
    if (p.po) { q = await poCreate(p.po, d).catch(() => null); if (!q) throw new Bad('payos', 502); d.po = 1; }
    await putOrder(d); await logOrder(brief(d));
    if (q) return json({ c: d.c, v: d.v, p: d.p, qr: q.qrCode, m: q.description, bin: q.bin, acc: q.accountNumber, name: q.accountName, bank: BINS[q.bin] || Object.values(BANK).find((x) => x[1] === String(q.bin))?.[0] || '' });
    return json({ c: d.c, v: d.v, p: d.p, ...bankOf(p) });
  }
  if (!isAdmin(o, u)) throw new Bad('admin', 403);
  if (b.op === 'adm') return json({ ...(await shopCfg()), payc: showPay(await payCfg()), banks: Object.entries(BANK).map(([k, v]) => [k, v[0]]), log: await orderLog(), gifts: (await getCfg('gifts')) || [] });
  if (b.op === 'codes') return json({ codes: await listCodes() });
  if (b.op === 'codeset') return json({ codes: await saveCodes(b.codes) });
  if (b.op === 'send') { // tặng vàng, bụi, gem, VIP cho người chơi theo tên
    const n = tidy(b.to), i = idOf(n), q = b.k === 'vip' ? { k: 'vip', n: Math.trunc(+b.n) } : one({ k: b.k, n: b.n, id: b.id });
    if (q.k === 'vip' && !(q.n >= 0 && q.n <= 20)) throw new Bad('gift');
    let t = await getUser(i);
    if (!t) throw new Bad('nouser', 404);
    const id = Date.now().toString(36);
    for (let k = 0; k < 4; k++) { // người nhận có thể đang lưu cùng lúc: ghi xong đọc lại cho chắc
      if (k) { await new Promise((r) => setTimeout(r, 300)); t = await getUser(i); }
      if (q.k === 'vip' ? k && t.vx === id : (t.ml || []).some((m) => m.i === id)) break;
      if (q.k === 'vip') { t.x = VT[q.n]; t.vx = id; } else t.ml = [...(t.ml || []), { i: id, g: [q], t: Date.now() }].slice(-20);
      if (!(await putUser(i, t, true, true))) throw new Bad('full', 503);
    }
    const L = [{ to: t.n, k: q.k, q: q.n, t: Date.now() }, ...((await getCfg('gifts')) || [])].slice(0, 60);
    await setCfg('gifts', L);
    return json({ gifts: L });
  }
  if (b.op === 'set' || b.op === 'reset') { const c = b.op === 'reset' ? BASE : cleanShop(b.cfg); if (!(await setCfg('shop', c))) throw new Bad('full', 503); return json(c); }
  if (b.op === 'pay') { const p = cleanPay(b.pay, await payCfg()); if (b.key) p.key = newKey(); if (!(await savePay(p))) throw new Bad('full', 503); return json({ payc: showPay(p) }); }
  if (b.op === 'po') { // nối, thử lại hoặc gỡ payOS
    const p = await payCfg();
    if (b.off) delete p.po; else if (b.k) p.po = cleanPo(b.k); else if (!p.po) throw new Bad('pokey');
    if (!p.key) p.key = newKey();
    if (!(await savePay(p))) throw new Bad('full', 503);
    if (p.po) { const e = await poHook(p.po); p.po = { ...p.po, w: e ? 0 : 1, e }; if (!(await savePay(p))) throw new Bad('full', 503); }
    return json({ payc: showPay(p) });
  }
  if (b.op === 'ok' || b.op === 'no') { // duyệt hoặc hủy tay
    const d = await getOrder(String(b.c || ''));
    if (!d) throw new Bad('order', 404);
    if (b.op === 'ok') { if (!(await settle(d, d.v, 'admin'))) throw new Bad('server', 503); } else if (d.s === 'wait') { d.s = 'no'; await putOrder(d); await logOrder(brief(d), true); }
    return json({ log: await orderLog() });
  }
  throw new Bad('op');
});
