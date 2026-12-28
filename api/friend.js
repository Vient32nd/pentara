import { randomBytes } from 'node:crypto';
import { wrap, json, body, Bad, who, same, hit, tidy, idOf, season } from '../lib/core.js';
import { getUser, getFr, putFr, dir, dirPut, mem } from '../lib/store.js';
import { isAdmin } from '../lib/admin.js';
import { supNote, supMine, supSay, supList, supRead, supReply } from '../lib/sup.js';
import { mini, full } from '../lib/card.js';

const MAXF = 60, MAXI = 40, ID = /^[0-9a-f]{24}$/;
const flat = (s) => tidy(s).toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, '').replace(/đ/g, 'd');
const uid = (x) => { if (!ID.test(x || '')) throw new Bad('who'); return x; };
const inv = async (id) => { const v = await mem.get('iv:' + id); return v && Date.now() - v.t < 45e3 ? v : null; };

export const GET = wrap(async (req) => {
  const o = who(req), q = new URL(req.url).searchParams, op = q.get('op') || 'list';
  // báo đang chơi, hỏi có lời mời mới không
  if (op === 'ping') {
    hit('fp:' + o.i, 120, 600e3);
    await mem.set('on:' + o.i, { t: Date.now(), s: q.get('s') === 'fight' ? 'fight' : 'menu' }, 180);
    const F = await getFr(o.i), v = await inv(o.i);
    const n = await supNote(o.i);
    return json({ ...(n ? { sp: n } : {}), q: Object.keys(F.i).length, f: Object.keys(F.f).length, ...(v ? { inv: { n: v.n, i: v.a, room: v.room } } : {}) });
  }
  hit('fg:' + o.i, 160, 600e3);
  const u = same(o, await getUser(o.i));
  if (op === 'card') {
    const i = q.get('i') === 'me' ? o.i : uid(q.get('i')), c = await full(i), F = await getFr(o.i);
    if (!c) throw new Bad('gone', 404);
    if (i !== o.i) delete c.own;
    return json({ c, rel: i === o.i ? 'me' : F.f[i] ? 'fr' : F.i[i] ? 'in' : F.o[i] ? 'out' : '' });
  }
  if (op === 'find') {
    hit('fs:' + o.i, 40, 300e3);
    const s = flat(q.get('q') || ''); if (s.length < 2) return json({ L: [] });
    const D = await dir(), x = idOf(q.get('q')), ids = new Set();
    if (x !== o.i && (D.m[x] || await getUser(x))) ids.add(x);
    const m = Object.entries(D.m).filter(([k, v]) => k !== o.i && flat(v[0]).includes(s)).sort((a, b) => (flat(b[1][0]).startsWith(s) - flat(a[1][0]).startsWith(s)) || b[1][3] - a[1][3]);
    for (const [k] of m) { if (ids.size >= 10) break; ids.add(k); }
    const F = await getFr(o.i), L = (await Promise.all([...ids].map((k) => mini(k)))).filter(Boolean);
    return json({ L: L.map((c) => ({ ...c, rel: F.f[c.i] ? 'fr' : F.i[c.i] ? 'in' : F.o[c.i] ? 'out' : '' })) });
  }
  // danh sách bạn, lời mời đang chờ
  await Promise.all([dirPut(o.i, u.n, u.s?.sel || 'rhen', season(u).rp), mem.set('on:' + o.i, { t: Date.now(), s: 'menu' }, 180)]);
  const F = await getFr(o.i), [L, I] = await Promise.all([Object.keys(F.f), Object.keys(F.i)].map((a) => Promise.all(a.map((k) => mini(k)))));
  return json({ L: L.filter(Boolean).sort((a, b) => (b.on > 0) - (a.on > 0) || b.rp - a.rp), I: I.filter(Boolean), O: Object.keys(F.o).length });
});

// { op: 'add' gửi lời mời | 'ok' nhận | 'no' từ chối | 'del' hủy bạn, i } và rủ đấu: 'inv', 'invok', 'invno', 'invq'
export const POST = wrap(async (req) => {
  const o = who(req), b = await body(req, 6000), op = b.op;
  hit('fw:' + o.i, 160, 600e3);
  const u = same(o, await getUser(o.i));
  if (op === 'sup') return json(await supMine(o.i)); // mở khung hỗ trợ
  if (op === 'say') { hit('sy:' + o.i, 15, 600e3); return json(await supSay(o.i, u, b.x)); }
  if (op === 'supl' || op === 'supr' || op === 'supa') { // hộp thư của quản trị
    if (!isAdmin(o, u)) throw new Bad('admin', 403);
    return json(op === 'supl' ? await supList() : op === 'supr' ? await supRead(uid(b.i)) : await supReply(uid(b.i), b.x));
  }
  const i = uid(b.i);
  if (i === o.i) throw new Bad('who');
  const me = await getFr(o.i), t = Date.now();
  if (op === 'add') {
    const v = await getUser(i); if (!v) throw new Bad('gone', 404);
    const him = await getFr(i);
    if (me.f[i]) return json({ rel: 'fr' });
    if (Object.keys(me.f).length >= MAXF) throw new Bad('many');
    if (me.i[i]) { delete me.i[i]; delete him.o[o.i]; me.f[i] = t; him.f[o.i] = t; await Promise.all([putFr(o.i, me, true), putFr(i, him, true)]); return json({ rel: 'fr' }); }
    if (Object.keys(him.i).length >= MAXI) throw new Bad('busy');
    hit('fa:' + o.i, 20, 3600e3);
    me.o[i] = t; him.i[o.i] = t;
    await Promise.all([putFr(o.i, me), putFr(i, him)]);
    return json({ rel: 'out' });
  }
  if (op === 'ok' || op === 'no') {
    const him = await getFr(i);
    if (!me.i[i]) return json({ rel: me.f[i] ? 'fr' : '' });
    delete me.i[i]; delete him.o[o.i];
    if (op === 'ok') { if (Object.keys(me.f).length >= MAXF) throw new Bad('many'); me.f[i] = t; him.f[o.i] = t; }
    await Promise.all([putFr(o.i, me, op === 'ok'), putFr(i, him, op === 'ok')]);
    return json({ rel: op === 'ok' ? 'fr' : '' });
  }
  if (op === 'del') {
    const him = await getFr(i), was = !!me.f[i];
    delete me.f[i]; delete me.o[i]; delete him.f[o.i]; delete him.i[o.i];
    await Promise.all([putFr(o.i, me, was), putFr(i, him, was)]);
    return json({ rel: '' });
  }
  if (!me.f[i]) throw new Bad('who');
  // rủ bạn đấu giao hữu: người rủ hỏi lại đều cho tới khi bạn nhận lời
  if (op === 'inv') { hit('iv:' + o.i, 12, 300e3); const room = randomBytes(6).toString('hex'); await mem.set('iv:' + i, { a: o.i, n: u.n, room, t }, 60); await mem.set('ir:' + room, { s: 'wait', a: o.i, b: i }, 90); return json({ room }); }
  const R = await mem.get('ir:' + String(b.room || '').slice(0, 20));
  if (!R || ![R.a, R.b].includes(o.i)) throw new Bad('late', 404);
  if (op === 'invq') return json({ s: R.s, ...(R.s === 'ok' ? { pair: await mem.get('p:' + o.i) } : {}) });
  if (op === 'invno') { await Promise.all([mem.set('ir:' + b.room, { ...R, s: 'no' }, 60), mem.set('iv:' + R.b, null, 1)]); return json({ s: 'no' }); }
  if (op === 'invok' && o.i === R.b && R.s === 'wait') {
    const a = await mini(R.a), mp = Math.floor(Math.random() * 1e6), base = { room: b.room, mp, t, fr: 1 };
    const pa = { ...base, host: 1, foe: { n: u.n, rp: season(u).rp } }, pb = { ...base, host: 0, foe: { n: a?.n || '', rp: a?.rp || 0 } };
    await Promise.all([mem.set('p:' + R.a, pa), mem.set('p:' + o.i, pb), mem.set('iv:' + R.b, null, 1)]);
    await mem.set('ir:' + b.room, { ...R, s: 'ok' }, 60);
    return json({ pair: pb });
  }
  throw new Bad('late', 404);
});
