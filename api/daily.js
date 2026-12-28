import { wrap, json, body, Bad, who, same, hit, pub } from '../lib/core.js';
import { getUser, putUser, getCfg, setCfg } from '../lib/store.js';
import { BASE, renew, cleanCfg, giftOf, state, give, today } from '../lib/daily.js';
import { vipLv, vipGift } from '../lib/vip.js';
import { isAdmin } from '../lib/admin.js';
import * as boss from '../lib/boss.js';
import { live } from '../lib/live.js';

const cfg = async () => renew(await getCfg('daily'));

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
    if (!(await putUser(o.i, u, got.some((g) => g.k === 'hero' || g.k === 'rnd')))) throw new Bad('full', 503);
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
  if (b.op === 'boss') return json({ boss: boss.view(u, (await live()).hide) });
  if (b.op === 'bgo') { // dùng một lượt thách đấu
    const r = boss.start(u, o.i, b.k, (await live()).hide);
    if (!(await putUser(o.i, u))) throw new Bad('full', 503);
    return json({ ...r, v: u.v, boss: boss.view(u, (await live()).hide) });
  }
  if (b.op === 'bend') {
    const got = boss.end(u, o.i, b.t, !!b.win);
    if (got.length && !(await putUser(o.i, u, true))) throw new Bad('full', 503);
    return json({ gift: got, boss: boss.view(u, (await live()).hide), ...pub(u) });
  }
  if (b.op === 'set' || b.op === 'reset') {
    if (!isAdmin(o, u)) throw new Bad('admin', 403);
    const c = b.op === 'reset' ? BASE : cleanCfg(b.cfg);
    if (!(await setCfg('daily', c))) throw new Bad('full', 503);
    return json({ ...state(u), cfg: c });
  }
  throw new Bad('op');
});
