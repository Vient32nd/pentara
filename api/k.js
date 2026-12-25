import { wrap, json, Bad, hit, ip } from '../lib/core.js';
import { KEYS } from '../lib/keys.js';

// Trả khoá mở gói mã game, chỉ cho chính trang này gọi.
export const POST = wrap(async (req) => {
  const s = req.headers.get('sec-fetch-site'), ref = req.headers.get('referer') || req.headers.get('origin'), host = req.headers.get('x-forwarded-host') || req.headers.get('host');
  if ((s && s !== 'same-origin') || !ref || new URL(ref).host !== host) throw new Bad('origin', 403);
  hit('k:' + ip(req), 60, 600e3);
  const k = KEYS[new URL(req.url).searchParams.get('h') || ''];
  if (!k) throw new Bad('old', 404);
  return json(k);
});
