import { wrap, json } from '../lib/core.js';
import { board } from '../lib/store.js';

// ?k=rp điểm hạng, ?k=tower tầng tháp
export const GET = wrap(async (req) => {
  const k = new URL(req.url).searchParams.get('k') === 'tower' ? 'tower' : 'rp';
  const L = Object.values((await board()).rows), on = k === 'tower' ? L.filter((r) => r.tw > 0) : L.filter((r) => r.w + r.l > 0);
  on.sort(k === 'tower' ? (a, b) => b.tw - a.tw || b.own - a.own || a.t - b.t : (a, b) => b.rp - a.rp || b.w - a.w);
  return json({ k, n: L.length, rows: on.slice(0, 100).map(({ n, h, lv, tw, rp, w, l, own }) => ({ n, h, lv, tw, rp, w, l, own })) }, 200, { 'Cache-Control': 'public, s-maxage=15, stale-while-revalidate=120' });
});
