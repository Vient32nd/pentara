// Kho dữ liệu người chơi.
// Gói Blob miễn phí chỉ cho 2.000 lượt ghi mỗi tháng và khóa kho nếu vượt, nên mọi lần lưu
// vào bộ đệm trước, lâu lâu mới ghi xuống Blob. Máy người chơi luôn giữ bản đầy đủ của chính họ.
import { blobGet, blobPut, rcGet, rcSet, Exists } from './io.js';
export { Exists };

const MIN = 60e3, BOARD = 'board.json', LIMIT = 1900;
const month = () => new Date().toISOString().slice(0, 7);
const upath = (id) => `u/${id.slice(0, 2)}/${id}.json`;

/* ---- ngân sách lượt ghi trong tháng ---- */
async function ops(add = 0) {
  const k = 'ops:' + month();
  let n = await rcGet(k);
  if (n === null) { const b = await blobGet(BOARD).catch(() => null); n = b?.ops?.m === month() ? b.ops.n : 0; }
  if (add) { n += add; await rcSet(k, n, 40 * 86400); }
  return n;
}
const gap = (n) => (n < 1100 ? 8 : n < 1500 ? 25 : n < 1750 ? 90 : 360) * MIN;

/* ---- người chơi ---- */
export async function getUser(id) {
  const c = await rcGet('u:' + id);
  if (c) return c;
  const d = await blobGet(upath(id));
  if (d) await rcSet('u:' + id, d);
  return d;
}
export async function createUser(id, d) {
  if (await ops() > LIMIT) return false;
  d.v = 1; d.t = d.f = Date.now();
  await blobPut(upath(id), d, { create: true });
  await Promise.all([ops(1), rcSet('u:' + id, d)]);
  return true;
}
/** Ghi người chơi. now=true: muốn xuống kho bền ngay (hết phiên, vừa đổi mật khẩu). */
export async function putUser(id, d, now = false) {
  d.v = (d.v | 0) + 1; d.t = Date.now();
  const n = await ops(), age = d.t - (d.f || 0);
  let durable = now ? age > Math.min(gap(n), 3 * MIN) : age > gap(n);
  if (n > LIMIT) durable = false;
  if (durable) d.f = d.t;
  const ok = await rcSet('u:' + id, d);
  if (durable || (!ok && n <= LIMIT)) { await blobPut(upath(id), d); await ops(1); }
  return ok || durable;
}

/* ---- bảng xếp hạng ---- */
let mem = null, memT = 0;
export async function board(fresh = false) {
  if (!fresh && mem && Date.now() - memT < 8e3) return mem;
  let b = await rcGet('board');
  if (!b) { b = (await blobGet(BOARD).catch(() => null)) || { rows: {}, f: 0 }; await rcSet('board', b); }
  mem = b; memT = Date.now();
  return b;
}
export async function putRow(id, row) {
  const b = await board(true), old = b.rows[id];
  b.rows[id] = { ...row, t: Date.now() };
  const L = Object.entries(b.rows);
  if (L.length > 500) { // giữ người điểm cao và người vừa chơi
    L.sort((x, y) => y[1].rp + y[1].tw * 12 - x[1].rp - x[1].tw * 12);
    const keep = new Set(L.slice(0, 300).map((x) => x[0]));
    L.sort((x, y) => y[1].t - x[1].t).slice(0, 180).forEach((x) => keep.add(x[0]));
    for (const [k] of L) if (!keep.has(k)) delete b.rows[k];
  }
  mem = b; memT = Date.now();
  const n = await ops(), wait = Math.max(gap(n), 15 * MIN), few = Object.keys(b.rows).length < 20 && !old;
  const flush = n <= LIMIT && (Date.now() - (b.f || 0) > wait || few);
  if (flush) { b.f = Date.now(); b.ops = { m: month(), n: n + 1 }; }
  await rcSet('board', b);
  if (flush) { await blobPut(BOARD, b); await ops(1); }
}
export const usage = () => ops();

/* ---- cấu hình chung do quản trị đặt ---- */
export async function getCfg(k) {
  const c = await rcGet('cfg:' + k);
  if (c) return c;
  const d = await blobGet(`sys/${k}.json`);
  if (d) await rcSet('cfg:' + k, d);
  return d;
}
export async function setCfg(k, d) {
  if (await ops() > LIMIT) return false;
  await blobPut(`sys/${k}.json`, d); await Promise.all([ops(1), rcSet('cfg:' + k, d)]);
  return true;
}
