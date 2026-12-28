// Hộp thư hỗ trợ: mỗi người chơi một cuộc trò chuyện với quản trị.
import { Bad } from './core.js';
import { vipLv } from './vip.js';
import { getCfg, setCfg, blobGet, blobPut, mem } from './store.js';

const KEEP = 80, WEEK = 7 * 86400, path = (i) => `sup/${i.slice(0, 2)}/${i}.json`;
const text = (x) => { const t = String(x ?? '').normalize('NFC').replace(/\r/g, '').replace(/[\u0000-\u0009\u000b-\u001f\u007f]/g, '').replace(/\n{3,}/g, '\n\n').trim().slice(0, 600); if (!t) throw new Bad('empty'); return t; };
const load = async (i) => (await mem.get('sp:' + i)) || (await blobGet(path(i))) || { m: [] };
const store = async (i, d) => { d.m = d.m.slice(-KEEP); await blobPut(path(i), d); await mem.set('sp:' + i, d, WEEK); };
const index = async () => (await getCfg('sup')) || {};
async function mark(i, f) {
  const I = await index(); I[i] = { ...I[i], ...f(I[i] || {}) };
  const E = Object.entries(I).sort((a, b) => b[1].t - a[1].t).slice(0, 300);
  await setCfg('sup', Object.fromEntries(E));
}
/** Có lời đáp chưa đọc hay không, hỏi cùng nhịp với bạn bè. */
export const supNote = async (i) => (await mem.get('sn:' + i)) | 0;
export async function supMine(i) { const d = await load(i); await mem.set('sn:' + i, 0, 5); return { m: d.m }; }
export async function supSay(i, u, x) {
  const t = text(x), d = await load(i), n = Date.now();
  if (d.m.slice(-6).length === 6 && d.m.slice(-6).every((q) => !q.a && n - q.t < 60e3)) throw new Bad('slow', 429, { s: 60 });
  d.m.push({ x: t, t: n }); await store(i, d);
  await mark(i, (o) => ({ n: u.n, v: vipLv(u.x | 0), t: n, x: t.slice(0, 90), w: (o.w | 0) + 1 }));
  return { m: d.m };
}
export async function supList() { const L = Object.entries(await index()).map(([i, d]) => ({ i, ...d })).sort((a, b) => b.t - a.t); return { L, w: L.reduce((s, x) => s + (x.w ? 1 : 0), 0) }; }
export async function supRead(i) { const d = await load(i); await mark(i, () => ({ w: 0 })); return { m: d.m, ...(await supList()) }; }
export async function supReply(i, x) {
  const t = text(x), d = await load(i); if (!d.m.length) throw new Bad('gone', 404);
  d.m.push({ a: 1, x: t, t: Date.now() }); await store(i, d);
  await mem.set('sn:' + i, ((await supNote(i)) | 0) + 1, WEEK);
  await mark(i, () => ({ w: 0, t: Date.now(), x: 'Bạn: ' + t.slice(0, 80) }));
  return { m: d.m, ...(await supList()) };
}
