// Thẻ thông tin công khai của một người chơi: chỉ những gì hiện trong game.
import { season } from './core.js';
import { getUser, mem } from './store.js';
import { vipLv } from './vip.js';

const LIVE = 100e3;
/** Tóm tắt cho danh sách: tên, tướng đang dùng, điểm hạng, có đang chơi không. */
export async function mini(id, u) {
  let c = u ? null : await mem.get('cd:' + id);
  if (!c) {
    u ||= await getUser(id);
    if (!u) return null;
    const r = season(u);
    c = { i: id, n: u.n, h: u.s?.sel || 'rhen', rp: r.rp, w: r.w, l: r.l, t: u.t || u.c };
    await mem.set('cd:' + id, c, 300);
  }
  const p = await mem.get('on:' + id), on = p && Date.now() - p.t < LIVE;
  return { ...c, on: on ? (p.s === 'fight' ? 2 : 1) : 0, ...(p ? { t: Math.max(c.t || 0, p.t) } : {}) };
}
/** Đầy đủ cho trang thống kê. */
export async function full(id) {
  const u = await getUser(id);
  if (!u) return null;
  const s = u.s || {}, st = s.st || {}, r = season(u);
  return {
    ...(await mini(id, u)), c: u.c, lv: s.lv?.x | 0, vl: vipLv(u.a ? 5000 : u.x | 0), r: { rp: r.rp, w: r.w, l: r.l, s: r.s, o: r.o || 0 }, best: Math.max(st.rp || 0, r.rp, r.o || 0),
    bg: s.bg && s.bgs?.[s.bg] ? s.bg : 'hall', win: s.win | 0, loss: s.loss | 0, tower: s.tower | 0, heroes: Object.keys(s.own || {}).length, relics: Object.keys(s.relics || {}).length, ex: s.ex?.m | 0,
    st: { ko: st.ko | 0, dmg: st.dmg | 0, top: st.top | 0, pt: st.pt | 0, sk: st.sk | 0, h: st.h || {} }, own: Object.fromEntries(Object.entries(s.own || {}).slice(0, 80)),
  };
}
