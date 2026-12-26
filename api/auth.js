import { wrap, json, body, Bad, tidy, okName, idOf, hash, check, session, hit, ip, clean, rowOf, pub } from '../lib/core.js';
import { who, same } from '../lib/core.js';
import { getUser, createUser, putUser, putRow, Exists } from '../lib/store.js';
import { ADMIN } from '../lib/admin.js';

const START = { v: 1, gold: 300, dust: 60, own: { rhen: 1 }, sel: 'rhen', free: { b: 3, s: 1, g: 0 } };

// Đăng ký hoặc đăng nhập: { mode: 'up' | 'in', name, pass, save? }. Đổi mật khẩu: { mode: 'pw', old, pass }
export const POST = wrap(async (req) => {
  const b = await body(req), name = tidy(b.name), pass = String(b.pass ?? '');
  if (b.mode === 'pw') {
    const o = who(req); hit('pw:' + o.i, 8, 600e3);
    const u = same(o, await getUser(o.i));
    if (pass.length < 6 || pass.length > 72) throw new Bad('pass');
    if (!check(String(b.old ?? ''), u.p)) throw new Bad('old', 401);
    u.p = hash(pass);
    if (!(await putUser(o.i, u, true))) throw new Bad('full', 503);
    return json({ token: session(o.i, u), v: u.v });
  }
  if (!okName(name)) throw new Bad('name');
  if (pass.length < 6 || pass.length > 72) throw new Bad('pass');
  const id = idOf(name);
  if (b.mode === 'up') {
    if (id === ADMIN.id) throw new Bad('taken', 409);
    hit('up:' + ip(req), 6, 3600e3);
    const s = clean(b.save) || clean(START);
    const u = { n: name, p: hash(pass), c: Date.now(), s, r: { rp: 1000, w: 0, l: 0 }, k: 0 };
    try { if (!(await createUser(id, u))) throw new Bad('full', 503); } catch (e) { if (e instanceof Exists) throw new Bad('taken', 409); throw e; }
    await putRow(id, rowOf(u)).catch((e) => console.error('row', e));
    return json({ token: session(id, u), ...pub(u) });
  }
  hit('in:' + ip(req), 30, 600e3); hit('id:' + id, 12, 600e3);
  const u = await getUser(id);
  if (id === ADMIN.id && !u?.a) { // lần đầu quản trị đăng nhập: dựng tài khoản, giữ lại tiến trình nếu tên này từng có người dùng
    hit('ad:' + ip(req), 6, 600e3);
    if (!check(pass, ADMIN.p)) throw new Bad('wrong', 401);
    const n = { ...(u || { c: Date.now(), s: clean(START), r: { rp: 1000, w: 0, l: 0 }, k: 0 }), n: ADMIN.n, p: ADMIN.p, a: 1 };
    const ok = u ? await putUser(id, n, true) : await createUser(id, n);
    if (!ok) throw new Bad('full', 503);
    return json({ token: session(id, n), ...pub(n) });
  }
  if (!u || !check(pass, u.p)) throw new Bad('wrong', 401);
  return json({ token: session(id, u), ...pub(u) });
});
