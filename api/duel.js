import { randomBytes } from 'node:crypto';
import { wrap, json, body, Bad, who, same, sign, open, hit, season } from '../lib/core.js';
import { getUser, putUser, mem } from '../lib/store.js';
import { after } from '../lib/rank.js';

const pick = (a) => a[Math.floor(Math.random() * a.length)], R = () => randomBytes(6).toString('hex');
const BOT = ['Vệ Binh Đá', 'Lữ Khách Sương', 'Kiếm Khách Áo Xám', 'Người Gác Tháp', 'Bóng Hồ Trăng', 'Thợ Săn Tro', 'Hiệp Sĩ Lặng', 'Kẻ Giữ Ấn', 'Sứ Giả Đêm', 'Quạ Bạc', 'Lính Gác Cổng', 'Ẩn Sĩ Núi Cao'];
const HERO = ['rhen', 'grumak', 'thorne', 'seiran', 'axiom', 'ignara', 'tuyet', 'umbra', 'arden', 'vesper', 'valdemar', 'voltar', 'tamae', 'damien', 'grace', 'felix', 'kairon', 'ozrath', 'astraea', 'equinox', 'drake', 'cupid', 'ophaniel', 'elowen', 'arachne', 'nezha', 'blaise', 'wuchang', 'varek', 'ezra', 'jaxon', 'brannoc', 'wukong', 'isolde', 'mortimer', 'yama', 'ethan', 'cerberus', 'aurelius', 'medusa', 'silas', 'torrin', 'scarlett', 'dunmore', 'vermilia', 'astoria', 'erebus', 'phaedra', 'mirelle', 'cordelia', 'lucan', 'ambrose', 'kane', 'cassian', 'octavia', 'tobias', 'odette', 'julian', 'maren', 'celestine', 'gideon', 'sabine', 'cyrus', 'evangeline', 'helianthe'];
const LIVE = 7e3; // quá lâu không hỏi lại thì coi như đã rời hàng chờ
const ticket = (i, rp) => sign({ k: 'd', i, f: rp, a: Date.now(), x: Date.now() + 40 * 60e3, r: R() });

export const POST = wrap(async (req) => {
  const o = who(req), b = await body(req, 24000);
  // xếp hàng tìm người thật: gọi lại đều đặn cho tới khi có cặp
  if (b.op === 'wait') {
    hit('mw:' + o.i, 200, 600e3);
    const u = same(o, await getUser(o.i)), r = season(u), t = Date.now(), mine = await mem.get('p:' + o.i);
    if (mine && t - mine.t < 15e3 && mine.t >= (b.since || 0)) return json({ pair: mine });
    const q = (await mem.get('q')) || {};
    for (const k in q) if (t - q[k].u > LIVE) delete q[k];
    const me = { f: q[o.i]?.f || t, u: t, rp: r.rp, n: u.n };
    const room = 250 + (t - me.f) / 1000 * 60; // chờ càng lâu thì chấp nhận lệch hạng càng nhiều
    const f = Object.entries(q).filter(([k, x]) => k !== o.i && Math.abs(x.rp - r.rp) <= room).sort((x, y) => Math.abs(x[1].rp - r.rp) - Math.abs(y[1].rp - r.rp))[0];
    if (f) {
      const id = R(), mp = Math.floor(Math.random() * 1e6), a = { room: id, host: 1, foe: { n: f[1].n, rp: f[1].rp }, mp, t, k: ticket(o.i, f[1].rp) };
      delete q[f[0]]; delete q[o.i];
      await Promise.all([mem.set('q', q), mem.set('p:' + f[0], { room: id, host: 0, foe: { n: u.n, rp: r.rp }, mp, t, k: ticket(f[0], r.rp) }), mem.set('p:' + o.i, a)]);
      return json({ pair: a });
    }
    q[o.i] = me; await mem.set('q', q);
    return json({ n: Object.keys(q).length - 1 });
  }
  if (b.op === 'stop') { const q = (await mem.get('q')) || {}; if (q[o.i]) { delete q[o.i]; await mem.set('q', q); } return json({ ok: 1 }); }
  // trao đổi thông tin kết nối trực tiếp giữa hai máy
  if (b.op === 'sig') {
    hit('sg:' + o.i, 200, 600e3);
    const p = await mem.get('p:' + o.i);
    if (!p || p.room !== b.room) throw new Bad('room', 404);
    if (b.d) await mem.set(`s:${p.room}:${p.host}`, String(b.d).slice(0, 16000));
    return json({ d: await mem.get(`s:${p.room}:${p.host ? 0 : 1}`) });
  }
  // không có ai: gặp máy, cấp và độ khó theo điểm hạng
  if (b.op === 'find') {
    hit('fd:' + o.i, 40, 600e3);
    const u = same(o, await getUser(o.i)), rp = season(u).rp, f = Math.max(0, rp + Math.round(Math.random() * 120 - 60));
    return json({ foe: { n: pick(BOT), h: pick(HERO), rp: f, bot: 1 }, me: u.r, t: ticket(o.i, f) });
  }
  if (b.op === 'end') {
    const t = open(b.t);
    if (!t || t.k !== 'd' || t.i !== o.i) throw new Bad('ticket');
    if (Date.now() - t.a < 20e3) throw new Bad('fast');
    const u = same(o, await getUser(o.i));
    if (t.a <= (u.k || 0)) throw new Bad('used', 409);
    const r = season(u), rp = r.rp;
    u.r = after(r, t.f, !!b.win); u.k = t.a;
    if (!(await putUser(o.i, u))) throw new Bad('full', 503);
    return json({ r: u.r, d: u.r.rp - rp, v: u.v });
  }
  throw new Bad('op');
});
