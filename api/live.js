import { wrap, json, body, Bad, who, same, hit, pub, month } from '../lib/core.js';
import { getUser, putUser, getImg, putImg } from '../lib/store.js';
import { give } from '../lib/daily.js';
import { isAdmin } from '../lib/admin.js';
import { HERO } from '../lib/heroes.js';
import { live, saveLive, view, price, passHero, cleanEv, cleanPass, cleanOff, cleanWk, wkCfg, cleanFx, FX0 } from '../lib/live.js';
import { ps, tier, gift, table, TIERS, LV_GEM } from '../lib/pass.js';

const full = (L) => ({ ...view(L), t: table(passHero(L), L.pass.t), lv: LV_GEM });
const adm = (L) => ({ ...full(L), all: { ev: L.ev, pass: L.pass, off: L.off, wk: wkCfg(L), hide: L.hide, fx: L.fx || FX0 } });

// GET: những gì đang bật cho cả máy chủ. GET ?img=MÃ: ảnh sự kiện
export const GET = wrap(async (req) => {
  const i = new URL(req.url).searchParams.get('img');
  if (i) {
    const d = /^e[0-9a-f]{10}-[0-9a-f]{8}$/.test(i) ? await getImg(i) : null;
    if (!d) throw new Bad('gone', 404);
    return new Response(Buffer.from(d.d, 'base64'), { headers: { 'Content-Type': d.t, 'Cache-Control': 'public, max-age=31536000, immutable', 'X-Content-Type-Options': 'nosniff' } });
  }
  return json(full(await live()));
});

export const POST = wrap(async (req) => {
  const o = who(req), b = await body(req, 1200000);
  hit('lv:' + o.i, 120, 600e3);
  const u = same(o, await getUser(o.i)), L = await live();
  if (b.op === 'claim') { // nhận mọi bậc đã đạt, hoặc một bậc
    const q = ps(u), T = tier(u), h = passHero(L), G = [];
    for (let t = 1; t <= T; t++) for (const p of [0, 1]) {
      if (b.t && (b.t !== t || (b.p ? 1 : 0) !== p)) continue;
      const k = p ? 'p' : 'f', m = 1 << (t - 1), x = gift(t, p, h, L.pass.t);
      if (!x || q[k] & m || (p && !q.b)) continue;
      q[k] |= m; G.push(x);
    }
    if (!G.length) throw new Bad('claimed', 409);
    const got = give(u.s, G, u);
    if (!(await putUser(o.i, u, G.some((x) => x.k === 'part' || x.k === 'gem')))) throw new Bad('full', 503);
    return json({ gift: got, ...pub(u) });
  }
  if ((b.op === 'pbuy' || b.op === 'plv') && !L.mon) throw new Bad('monoff', 409);
  if (b.op === 'pbuy') { // mở Pass bằng gem
    const q = ps(u), v = Math.round(price(L.pass) / 100);
    if (!L.pass.on) throw new Bad('gone', 404);
    if (q.b) throw new Bad('ownp', 409);
    if (b.v !== v) throw new Bad('newprice', 409);
    if ((u.g | 0) < v) throw new Bad('gem', 409);
    u.g -= v; q.b = 1;
    if (!(await putUser(o.i, u, true, true))) throw new Bad('full', 503);
    return json(pub(u));
  }
  if (b.op === 'plv') { // mua thêm một bậc
    const q = ps(u);
    if (tier(u) >= TIERS) throw new Bad('top', 409);
    if ((u.g | 0) < LV_GEM) throw new Bad('gem', 409);
    u.g -= LV_GEM; q.l++;
    if (!(await putUser(o.i, u))) throw new Bad('full', 503);
    return json(pub(u));
  }
  if (!isAdmin(o, u)) throw new Bad('admin', 403);
  if (b.op === 'adm') return json(adm(L));
  if (b.op === 'sw') { if (b.k !== 'mon' && b.k !== 'promo') throw new Bad('op'); L[b.k] = b.on ? 1 : 0; return json(adm(await saveLive(L))); } // công tắc tổng
  if (b.op === 'hide') {
    if (!HERO.includes(b.h) || b.h === 'rhen') throw new Bad('gone', 404);
    L.hide = L.hide.filter((x) => x !== b.h); if (b.on) L.hide.push(b.h);
    return json(adm(await saveLive(L)));
  }
  if (b.op === 'ev') { // tạo mới hoặc sửa một sự kiện, kèm ảnh nếu có
    const i = L.ev.findIndex((x) => x.id === b.ev?.id), x = cleanEv(b.ev, L.ev[i]);
    if (i < 0 && L.ev.length >= 20) throw new Bad('evmany', 409);
    if (b.img) {
      const m = /^data:image\/(webp|jpeg|png);base64,([A-Za-z0-9+/=]+)$/.exec(String(b.img));
      if (!m || m[2].length > 1100000) throw new Bad('img');
      x.img = await putImg(x.id, 'image/' + m[1], m[2]);
    } else if (b.noimg) x.img = '';
    if (i < 0) L.ev.unshift(x); else L.ev[i] = x;
    return json(adm(await saveLive(L)));
  }
  if (b.op === 'evdel') { L.ev = L.ev.filter((x) => x.id !== b.id); return json(adm(await saveLive(L))); }
  if (b.op === 'pass') {
    L.pass = cleanPass(b.pass, L.pass);
    if (b.img) {
      const m = /^data:image\/(webp|jpeg|png);base64,([A-Za-z0-9+/=]+)$/.exec(String(b.img));
      if (!m || m[2].length > 1100000) throw new Bad('img');
      L.pass.img = await putImg('e0a55000000', 'image/' + m[1], m[2]);
    } else if (b.noimg) L.pass.img = '';
 return json(adm(await saveLive(L))); }
  if (b.op === 'fx') { L.fx = cleanFx(b.fx); return json(adm(await saveLive(L))); }
  if (b.op === 'off') { L.off = cleanOff(b.off); if (b.wk) L.wk = cleanWk(b.wk); return json(adm(await saveLive(L))); }
  throw new Bad('op');
});
