// Bậc hạng và cách tính điểm. Bảng này phải khớp với TIER trong game.
export const TIER = [0, 300, 600, 1000, 1400, 1900, 2400, 2900, 3500];
export const tier = (rp) => { let i = 0; while (i < 8 && rp >= TIER[i + 1]) i++; return i; };
const LOSE = [8, 13, 16, 18, 20, 22, 24, 25, 26];
/** Điểm sau trận: thắng 20 đến 34, thua mất ít ở bậc thấp, thắng liền ba trận trở lên được thưởng thêm. */
export function after(r, foe, win) {
  const i = tier(r.rp), gap = Math.max(-1, Math.min(1, (foe - r.rp) / 400)), s = win ? (r.s || 0) + 1 : 0;
  const d = win ? Math.round(26 + gap * 6) + (s >= 3 ? 4 : 0) : -Math.round(LOSE[i] - gap * 4);
  return { ...r, rp: Math.max(0, r.rp + d), w: r.w + (win ? 1 : 0), l: r.l + (win ? 0 : 1), s };
}
