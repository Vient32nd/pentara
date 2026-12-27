// Nhiều kho Postgres chạy như một. Nối thêm kho vào dự án là máy chủ tự nhận, không phải sửa mã.
//  - Mỗi khóa có thứ tự kho riêng (băm có hạng), nên người chơi rải đều; thêm kho không phải xáo lại dữ liệu cũ.
//  - Kho đầy, hết lượt hoặc hỏng thì ghi sang kho kế tiếp. Đọc thì lấy bản có số phiên bản cao nhất.
//  - Có kho không trả lời thì không bao giờ kết luận "chưa có người này", để khỏi tạo trùng hay mất dữ liệu.
import { createHash } from 'node:crypto';
import { deflateRawSync, inflateRawSync } from 'node:zlib';
import { neon } from '@neondatabase/serverless';
import { D1 } from './dict.js';

const CAP = (+process.env.DB_CAP_MB || 900) * 1048576, DICT = Buffer.from(D1);
export class Down extends Error {}
export const pack = (o) => Buffer.concat([Buffer.from([1]), deflateRawSync(JSON.stringify(o), { level: 9, dictionary: DICT })]);
export const unpack = (b) => { if (b[0] !== 1) throw new Error('bad pack'); return JSON.parse(inflateRawSync(b.subarray(1), { dictionary: DICT })); };
const sha = (s) => createHash('sha256').update(s).digest('hex');
const INIT = 'create table if not exists pt_kv (k text primary key, v bigint not null, d bytea not null) with (fillfactor = 85)';

function find() {
  if (globalThis.__pgs) return globalThis.__pgs; // chạy thử
  const m = new Map();
  for (const [n, u] of Object.entries(process.env)) {
    if (!/URL/.test(n) || /PRISMA|NO_SSL/.test(n) || !/^postgres(ql)?:\/\//.test(u || '')) continue;
    try { const h = new URL(u), id = h.hostname.split('.')[0].replace(/-pooler$/, '') + h.pathname; if (!m.has(id)) { const q = neon(u); m.set(id, { id, q: (s, p) => q.query(s, p) }); } } catch { /* địa chỉ hỏng thì bỏ qua */ }
  }
  return [...m.values()];
}
let SH = null;
export const shards = () => (SH ||= find().map((s) => ({ ...s, ready: null, full: 0, bad: 0, mb: 0, at: 0 })));
export const reset = () => { SH = null; };
export const on = () => shards().length > 0;
const FULL = /53100|disk full|size limit|storage.*(limit|quota)|project size|exceeded.*(storage|size)/i;

async function run(s, sql, p) {
  if (s.bad > Date.now()) throw new Down(s.id);
  let tm;
  try {
    const go = async () => { await (s.ready ||= s.q(INIT, []).catch((e) => { s.ready = null; throw e; })); return s.q(sql, p); };
    const r = await Promise.race([go(), new Promise((_, j) => { tm = setTimeout(() => j(new Error('timeout')), 9000); })]);
    return r.rows || r;
  } catch (e) {
    const m = `${e?.code || ''} ${e?.message || e}`;
    if (FULL.test(m)) s.full = Date.now() + 6 * 3600e3; else s.bad = Date.now() + (/quota|limit|suspend/i.test(m) ? 600e3 : 15e3);
    console.error('kho', s.id, m.slice(0, 160)); throw new Down(s.id);
  } finally { clearTimeout(tm); }
}
async function size(s) {
  if (Date.now() - s.at < 600e3) return;
  s.at = Date.now();
  try { const r = await run(s, 'select pg_database_size(current_database())::float8 as n', []); s.mb = Math.round(r[0].n / 1048576); if (r[0].n > CAP) s.full = Date.now() + 1200e3; } catch { /* kho đang nghỉ */ }
}
const rank = (k) => shards().map((s) => [sha(k + '|' + s.id), s]).sort((a, b) => (a[0] < b[0] ? 1 : -1)).map((x) => x[1]);

/** Mọi bản đang có của một khóa, mới nhất đứng đầu. down: có kho không trả lời. */
async function seek(k) {
  const L = shards(), R = await Promise.allSettled(L.map((s) => run(s, "select v::float8 as v, encode(d, 'base64') as d from pt_kv where k = $1", [k])));
  const h = []; let down = 0;
  R.forEach((r, i) => { if (r.status === 'rejected') down++; else if (r.value[0]) h.push({ s: L[i], v: r.value[0].v, d: r.value[0].d }); });
  h.sort((a, b) => b.v - a.v);
  return { h, down };
}
export async function dbGet(k) {
  const { h, down } = await seek(k);
  if (down) throw new Down('get'); // kho nghỉ có thể đang giữ bản mới hơn
  return h[0] ? unpack(Buffer.from(h[0].d, 'base64')) : null;
}
const UP = "insert into pt_kv as a (k, v, d) values ($1, $2::bigint, decode($3, 'base64')) on conflict (k) do update set v = excluded.v, d = excluded.d where a.v <= excluded.v returning 1 as ok";
/** Ghi: ưu tiên kho đang giữ khóa, kho đó đầy hoặc nghỉ thì sang kho kế. */
export async function dbPut(k, o, v = Date.now()) {
  const d = pack(o).toString('base64'), L = rank(k), t = Date.now(), H = globalThis.__loc ||= new Map();
  const home = H.get(k), Q = [...L].sort((a, b) => (b.id === home) - (a.id === home));
  for (const pass of [0, 1]) for (const s of Q) { // vòng hai: thử cả kho đang bị đánh dấu đầy
    if (!pass && s.full > t) continue; if (pass && !(s.full > t)) continue;
    size(s).catch(() => {});
    try {
      const r = await run(s, UP, [k, v, d]);
      if (!r.length) return false; // đã có bản mới hơn
      if (H.size > 20000) H.clear(); H.set(k, s.id);
      if (s.id !== home && L.length > 1) await Promise.allSettled(L.filter((x) => x !== s).map((x) => run(x, 'delete from pt_kv where k = $1 and v <= $2::bigint', [k, v]))); // dọn bản cũ ở kho khác
      return true;
    } catch (e) { if (!(e instanceof Down)) throw e; }
  }
  throw new Down('put');
}
/** Tạo mới. Trả false nếu khóa đã có ở bất kỳ kho nào. */
export async function dbNew(k, o, v = Date.now()) {
  const { h, down } = await seek(k);
  if (h.length) return false;
  if (down) throw new Down('new');
  const d = pack(o).toString('base64'), t = Date.now(), L = rank(k);
  for (const s of [...L.filter((x) => !(x.full > t)), ...L.filter((x) => x.full > t)]) {
    size(s).catch(() => {});
    try { return (await run(s, "insert into pt_kv (k, v, d) values ($1, $2::bigint, decode($3, 'base64')) on conflict do nothing returning 1 as ok", [k, v, d])).length > 0; } catch (e) { if (!(e instanceof Down)) throw e; }
  }
  throw new Down('new');
}
export async function status() {
  const L = shards(), n = await Promise.all(L.map(async (s) => { s.at = 0; await size(s); try { return (await run(s, "select greatest((select reltuples from pg_class where oid = 'pt_kv'::regclass), (select count(*) from (select 1 from pt_kv limit 5000) q))::float8 as n", []))[0]?.n || 0; } catch { return null; } }));
  return L.map((s, i) => ({ id: i + 1, mb: s.mb, rows: n[i], ok: n[i] !== null, full: s.full > Date.now() }));
}
