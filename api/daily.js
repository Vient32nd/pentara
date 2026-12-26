import { wrap, json, body, Bad, who, same, hit, pub } from '../lib/core.js';
import { getUser, putUser, getCfg, setCfg } from '../lib/store.js';
import { BASE, cleanCfg, giftOf, state, give, today } from '../lib/daily.js';
import { vipLv, vipGift } from '../lib/vip.js';
import { isAdmin } from '../lib/admin.js';

const cfg = async () => (await getCfg('daily')) || BASE;

export const GET = wrap(async (req) => { const o = who(req), u = same(o, await getUser(o.i)); return json({ ...state(u), cfg: await cfg() }); });

// { op: 'claim' } nhận quà hôm nay · { op: 'set', cfg } và { op: 'reset' } chỉ dành cho quản trị
export const POST = wrap(async (req) => {
  const o = who(req), b = await body(req, 12000);
  hit('dl:' + o.i, 40, 600e3);
  const u = same(o, await getUser(o.i));
  if (b.op === 'claim') {
    if (state(u).got) throw new Bad('claimed', 409, state(u));
    const c = await cfg(), day = state(u).day, got = give(u.s, giftOf(c, day), u);
    u.d = { c: day, l: today() };
    if (!(await putUser(o.i, u, got.some((g) => g.k === 'hero')))) throw new Bad('full', 503);
    return json({ gift: got, ...state(u), cfg: c, ...pub(u) });
  }
  if (b.op === 'vip') { // quà VIP mỗi ngày
    const l = vipLv(u.x | 0);
    if (!l) throw new Bad('novip', 409);
    if (state(u).vg) throw new Bad('claimed', 409, state(u));
    const got = give(u.s, vipGift(l), u); u.vg = today();
    if (!(await putUser(o.i, u))) throw new Bad('full', 503);
    return json({ gift: got, ...state(u), cfg: await cfg(), ...pub(u) });
  }
  if (b.op === 'mail') { // mở quà quản trị gửi
    const L = u.ml || [], got = [];
    if (!L.length) throw new Bad('claimed', 409, state(u));
    for (const m of L) got.push(...give(u.s, m.g, u));
    u.ml = [];
    if (!(await putUser(o.i, u, true, true))) throw new Bad('full', 503);
    return json({ gift: got, ...state(u), cfg: await cfg(), ...pub(u) });
  }
  if (b.op === 'set' || b.op === 'reset') {
    if (!isAdmin(o, u)) throw new Bad('admin', 403);
    const c = b.op === 'reset' ? BASE : cleanCfg(b.cfg);
    if (!(await setCfg('daily', c))) throw new Bad('full', 503);
    return json({ ...state(u), cfg: c });
  }
  throw new Bad('op');
});
