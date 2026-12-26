import { wrap, json, body, Bad, who, same, hit, rowOf, pub } from '../lib/core.js';
import { getUser, putUser, putRow, getCfg, setCfg } from '../lib/store.js';
import { BASE, cleanCfg, giftOf, state, give, today } from '../lib/daily.js';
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
    const c = await cfg(), day = state(u).day, got = give(u.s, giftOf(c, day));
    u.d = { c: day, l: today() };
    if (!(await putUser(o.i, u, got.some((g) => g.k === 'hero')))) throw new Bad('full', 503);
    await putRow(o.i, rowOf(u)).catch((e) => console.error('row', e));
    return json({ gift: got, ...state(u), cfg: c, ...pub(u) });
  }
  if (b.op === 'set' || b.op === 'reset') {
    if (!isAdmin(o, u)) throw new Bad('admin', 403);
    const c = b.op === 'reset' ? BASE : cleanCfg(b.cfg);
    if (!(await setCfg('daily', c))) throw new Bad('full', 503);
    return json({ ...state(u), cfg: c });
  }
  throw new Bad('op');
});
