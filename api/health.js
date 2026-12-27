import { wrap, json } from '../lib/core.js';
import { rcGet, rcSet } from '../lib/io.js';
import { on, status } from '../lib/db.js';
import { blobGet, blobPut, migrate, migDone, usage } from '../lib/store.js';

// Kiểm tra nhanh kho dữ liệu. Phần ghi thử chỉ chạy tối đa 6 giờ một lần để khỏi tốn lượt.
export const GET = wrap(async () => {
  const o = { ok: true, writes: await usage() };
  if (on()) { await migrate(150).catch((e) => console.error('chép kho', e)); const c = (await rcGet('dbst')) || await status(); await rcSet('dbst', c, 60); o.db = c; o.moved = await migDone(); }
  const last = await rcGet('ping');
  if (!last || Date.now() - last.t > 6 * 3600e3) {
    const t = Date.now();
    await blobPut('sys/ping.json', { t });
    o.blob = (await blobGet('sys/ping.json'))?.t === t;
    await rcSet('ping', { t, blob: o.blob });
    o.cache = (await rcGet('ping'))?.t === t;
  } else { o.blob = last.blob; o.cache = true; }
  o.ok = o.blob && o.cache;
  return json(o, o.ok ? 200 : 503);
});
