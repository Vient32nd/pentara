// Kho dữ liệu người chơi.
// Gói Blob miễn phí chỉ cho 2.000 lượt ghi mỗi tháng và khóa kho nếu vượt, nên mọi lần lưu
// vào bộ đệm trước, lâu lâu mới ghi xuống Blob. Máy người chơi luôn giữ bản đầy đủ của chính họ.
import { blobGet as bGet, blobPut as bPut, blobList, rcGet, rcSet, Exists } from './io.js';
import { on, dbGet, dbPut, dbNew } from './db.js';
export { Exists };

// Có kho Postgres nối vào thì dùng kho đó; kho Blob cũ chỉ còn để đọc tới khi chép xong.
let MIG = false;
export const migDone = async () => MIG || (MIG = !!(await rcGet('migrated')) || !!(await dbGet('sys/migrated.json')));
export async function blobGet(k) {
  if (!on()) return bGet(k);
  const d = await dbGet(k);
  return d || (await migDone() ? null : bGet(k));
}
export async function blobPut(k, d, o = {}) {
  if (!on()) return bPut(k, d, o);
  const v = Number.isSafeInteger(d?.v) && k.startsWith('u/') ? d.v : Date.now();
  if (!o.create) return void await dbPut(k, d, v);
  if (!(await migDone()) && await bGet(k)) throw new Exists();
  if (!(await dbNew(k, d, v))) throw new Exists();
}
/** Chép dần dữ liệu cũ từ Blob sang, mỗi lần một ít, xong thì đánh dấu. */
let migAt = 0;
export async function migrate(max = 40) {
  if (!on() || Date.now() - migAt < 30e3 || await migDone()) return;
  migAt = Date.now();
  if (await rcGet('miglock')) return; await rcSet('miglock', 1, 50);
  const st = (await dbGet('sys/migcur.json')) || { c: '', n: 0 }, r = await blobList(st.c, max);
  for (const k of r.keys) { const d = await bGet(k); if (d) await dbNew(k, d, k.startsWith('u/') ? d.v | 0 : 1); st.n++; }
  st.c = r.cursor || '';
  if (r.more) await dbPut('sys/migcur.json', st);
  else { await dbPut('sys/migrated.json', { t: Date.now(), n: st.n }); await rcSet('migrated', 1, 3600); MIG = true; }
}

const MIN = 60e3, OPS = 'sys/ops.json', LIMIT = 1900;
const month = () => new Date().toISOString().slice(0, 7);
const upath = (id) => `u/${id.slice(0, 2)}/${id}.json`;

/* ---- ngân sách lượt ghi trong tháng ---- */
async function ops(add = 0) {
  if (on()) return 0; // Postgres không tính lượt ghi theo tháng
  const k = 'ops:' + month();
  let n = await rcGet(k);
  if (n === null) { const b = await blobGet(OPS).catch(() => null); n = b?.m === month() ? b.n + 20 : 0; }
  if (add) {
    const o = n; n += add; await rcSet(k, n, 40 * 86400);
    if (Math.floor(n / 25) !== Math.floor(o / 25)) { await blobPut(OPS, { m: month(), n: n + 1 }).catch(() => {}); await rcSet(k, ++n, 40 * 86400); } // nhớ số lượt phòng khi mất bộ đệm
  }
  return n;
}
const gap = (n) => (on() ? 3 : n < 1100 ? 8 : n < 1500 ? 25 : n < 1750 ? 90 : 360) * MIN;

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
export async function putUser(id, d, now = false, must = false) {
  d.v = (d.v | 0) + 1; d.t = Date.now();
  const n = await ops(), age = d.t - (d.f || 0);
  let durable = now ? age > Math.min(gap(n), 3 * MIN) : age > gap(n);
  if (n > LIMIT) durable = false;
  if (must) durable = true; // có tiền thật: luôn ghi kho bền
  if (durable) d.f = d.t;
  const ok = await rcSet('u:' + id, d);
  if (durable || (!ok && n <= LIMIT)) { await blobPut(upath(id), d); await ops(1); }
  return ok || durable;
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

/* ---- ảnh sự kiện: mỗi lần đổi ảnh là một mã mới nên trình duyệt giữ được lâu dài ---- */
export async function putImg(id, t, d) { const k = id + '-' + Date.now().toString(16).slice(-8).padStart(8, '0'); await blobPut(`ev/${k}.json`, { t, d }); await ops(1); return k; }
export const getImg = (k) => blobGet(`ev/${k}.json`);

/* ---- đơn nạp ---- */
export async function getOrder(c) { return (await rcGet('ord:' + c)) || blobGet(`ord/${c}.json`); }
export async function putOrder(o) { await blobPut(`ord/${o.c}.json`, o); await Promise.all([ops(1), rcSet('ord:' + o.c, o)]); }
/** Danh sách đơn gần đây cho quản trị. */
export async function orderLog() { return (await rcGet('ordlog')) || (await blobGet('sys/ordlog.json').catch(() => null)) || []; }
export async function logOrder(o, keep = false) {
  const L = (await orderLog()).filter((x) => x.c !== o.c); L.unshift(o); L.length = Math.min(L.length, 120);
  await rcSet('ordlog', L); if (keep) { await blobPut('sys/ordlog.json', L); await ops(1); }
}
/* ---- hộp thư ngắn hạn cho ghép trận ---- */
export const mem = { get: (k) => rcGet('mm:' + k), set: (k, v, ttl = 60) => rcSet('mm:' + k, v, ttl) };

/* ---- bạn bè: hồ sơ riêng, không đụng vào phiên bản lưu của người chơi ---- */
const fpath = (id) => `f/${id.slice(0, 2)}/${id}.json`;
export async function getFr(id) { const d = (await rcGet('fr:' + id)) || (await blobGet(fpath(id)).catch(() => null)); return { f: {}, i: {}, o: {}, ...d }; }
/** must: vừa kết bạn hoặc hủy kết bạn thì ghi kho bền, lời mời thì để bộ đệm là đủ. */
export async function putFr(id, d, must = false) {
  const n = await ops(), t = Date.now(), dur = n <= LIMIT && (must || t - (d.d || 0) > Math.max(gap(n), 20 * MIN));
  if (dur) d.d = t;
  const ok = await rcSet('fr:' + id, d);
  if (dur || (!ok && n <= LIMIT)) { await blobPut(fpath(id), d); await ops(1); }
}
/** Danh bạ tên người chơi để tìm theo vài chữ cái. */
export async function dir() { return (await rcGet('dir')) || (await blobGet('sys/dir.json').catch(() => null)) || { m: {}, d: 0 }; }
export async function dirPut(id, n, h, rp) {
  const D = await dir(), o = D.m[id], t = Date.now();
  if (o && o[0] === n && o[1] === h && Math.abs(o[2] - rp) < 60) return;
  D.m[id] = [n, h, rp, t];
  const E = Object.entries(D.m); if (E.length > 4000) D.m = Object.fromEntries(E.sort((a, b) => b[1][3] - a[1][3]).slice(0, 3600));
  const dur = (o ? t - (D.d || 0) > 12 * 3600e3 : t - (D.d || 0) > 30 * MIN) && await ops() < LIMIT - 200;
  if (dur) D.d = t;
  await rcSet('dir', D);
  if (dur) { await blobPut('sys/dir.json', D); await ops(1); }
}
