import { wrap, json, body, Bad, tidy, okName, idOf, hash, check, session, hit, ip, clean, rowOf, pub } from '../lib/core.js';
import { getUser, createUser, putRow, Exists } from '../lib/store.js';

// Đăng ký hoặc đăng nhập: { mode: 'up' | 'in', name, pass, save? }
export const POST = wrap(async (req) => {
  const b = await body(req), name = tidy(b.name), pass = String(b.pass ?? '');
  if (!okName(name)) throw new Bad('name');
  if (pass.length < 6 || pass.length > 72) throw new Bad('pass');
  const id = idOf(name);
  if (b.mode === 'up') {
    hit('up:' + ip(req), 6, 3600e3);
    const s = clean(b.save) || clean({ v: 1, gold: 300, dust: 60, own: { rhen: 1 }, sel: 'rhen', free: { b: 3, s: 1, g: 0 } });
    const u = { n: name, p: hash(pass), c: Date.now(), s, r: { rp: 1000, w: 0, l: 0 }, k: 0 };
    try { if (!(await createUser(id, u))) throw new Bad('full', 503); } catch (e) { if (e instanceof Exists) throw new Bad('taken', 409); throw e; }
    await putRow(id, rowOf(u)).catch((e) => console.error('row', e));
    return json({ token: session(id, u), ...pub(u) });
  }
  hit('in:' + ip(req), 30, 600e3); hit('id:' + id, 12, 600e3);
  const u = await getUser(id);
  if (!u || !check(pass, u.p)) throw new Bad('wrong', 401);
  return json({ token: session(id, u), ...pub(u) });
});
