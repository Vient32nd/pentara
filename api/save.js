import { wrap, json, body, Bad, who, same, clean, pub, hit } from '../lib/core.js';
import { waitUntil } from '@vercel/functions';
import { getUser, putUser, migrate } from '../lib/store.js';

export const GET = wrap(async (req) => { const o = who(req); return json(pub(same(o, await getUser(o.i)))); });

// { v: phiên bản đang giữ, save, end: 1 nếu sắp đóng trang }
export const POST = wrap(async (req) => {
  const o = who(req), b = await body(req);
  hit('sv:' + o.i, 40, 600e3);
  const s = clean(b.save), u = same(o, await getUser(o.i));
  if (!s) throw new Bad('save');
  if ((b.v | 0) !== u.v) throw new Bad('stale', 409, pub(u)); // máy khác đã lưu sau, để người chơi gộp lại
  u.s = s;
  if (!(await putUser(o.i, u, !!b.end))) throw new Bad('full', 503);
  try { waitUntil(migrate().catch((e) => console.error('chép kho', e))); } catch { /* chạy ngoài Vercel */ }
  return json({ v: u.v, t: u.t });
});
