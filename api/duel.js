import { randomBytes } from 'node:crypto';
import { wrap, json, body, Bad, who, same, sign, open, hit, rowOf } from '../lib/core.js';
import { getUser, putUser, putRow, board } from '../lib/store.js';

const pick = (a) => a[Math.floor(Math.random() * a.length)];
const BOT = ['Vệ Binh Đá', 'Lữ Khách Sương', 'Kiếm Khách Áo Xám', 'Người Gác Tháp', 'Bóng Hồ Trăng', 'Thợ Săn Tro', 'Hiệp Sĩ Lặng', 'Kẻ Giữ Ấn'];
const HERO = ['rhen', 'grumak', 'thorne', 'seiran', 'axiom', 'ignara', 'tuyet', 'umbra', 'arden', 'vesper', 'valdemar', 'voltar', 'tamae', 'damien', 'grace', 'felix', 'kairon', 'ozrath', 'astraea', 'equinox', 'drake', 'cupid', 'ophaniel', 'elowen', 'arachne', 'nezha', 'blaise', 'wuchang', 'varek', 'ezra', 'jaxon', 'brannoc', 'wukong', 'isolde', 'mortimer', 'yama', 'ethan', 'cerberus', 'aurelius', 'medusa', 'silas', 'torrin', 'scarlett', 'dunmore', 'vermilia', 'astoria', 'phaedra', 'mirelle', 'cordelia', 'lucan', 'ambrose', 'kane', 'cassian', 'octavia'];

export const POST = wrap(async (req) => {
  const o = who(req), b = await body(req, 4000);
  if (b.op === 'find') {
    hit('fd:' + o.i, 30, 600e3);
    const u = same(o, await getUser(o.i)), me = u.r.rp;
    const L = Object.entries((await board()).rows).filter(([i]) => i !== o.i).map(([, r]) => r).sort((x, y) => Math.abs(x.rp - me) - Math.abs(y.rp - me)).slice(0, 8);
    // ít người chơi thì xen đối thủ máy cho đỡ gặp lại mãi một người
    let f = L.length && Math.random() < Math.min(0.9, 0.35 + L.length * 0.1) ? pick(L) : null;
    f = f ? { n: f.n, h: f.h, lv: f.lv, rp: f.rp, eq: f.eq || [] } : { n: pick(BOT), h: pick(HERO), lv: Math.max(1, Math.min(5, Math.round((me - 900) / 170) + 1)), rp: Math.max(800, me + Math.round(Math.random() * 120 - 60)), eq: [], bot: 1 };
    return json({ foe: f, me: u.r, t: sign({ k: 'd', i: o.i, f: f.rp, a: Date.now(), x: Date.now() + 40 * 60e3, r: randomBytes(6).toString('hex') }) });
  }
  if (b.op === 'end') {
    const t = open(b.t);
    if (!t || t.k !== 'd' || t.i !== o.i) throw new Bad('ticket');
    if (Date.now() - t.a < 20e3) throw new Bad('fast');
    const u = same(o, await getUser(o.i));
    if (t.a <= (u.k || 0)) throw new Bad('used', 409);
    const me = u.r.rp, E = 1 / (1 + 10 ** ((t.f - me) / 400)), K = me < 1200 ? 44 : me < 1600 ? 34 : 26, win = !!b.win;
    let d = Math.round(K * ((win ? 1 : 0) - E));
    d = win ? Math.max(8, d) : Math.min(-5, Math.round(d * 0.8));
    u.r = { rp: Math.max(800, me + d), w: u.r.w + (win ? 1 : 0), l: u.r.l + (win ? 0 : 1) };
    u.k = t.a;
    if (!(await putUser(o.i, u))) throw new Bad('full', 503);
    await putRow(o.i, rowOf(u)).catch((e) => console.error('row', e));
    return json({ r: u.r, d: u.r.rp - me, v: u.v });
  }
  throw new Bad('op');
});
