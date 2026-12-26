// VIP: điểm tính theo nghìn đồng đã nạp, hoặc do quản trị tặng. Bảng này khớp với VIPT trong game.
export const VT = [0, 20, 50, 100, 200, 500, 1000, 2000, 5000];
export const vipLv = (x) => { let i = 0; while (i < 8 && x >= VT[i + 1]) i++; return i; };
const g = (k, n, id) => (id ? { k, id, n } : { k, n });
/** Quà VIP mỗi ngày. */
export const vipGift = (l) => [g('gold', 60 * l), g('dust', 15 * l), ...(l >= 3 ? [g(l >= 6 ? 'cg' : 'cs', l === 8 ? 2 : 1)] : []), ...(l >= 5 ? [g('relic', 1, 'x')] : [])];
/** Giá một mảnh bằng gem. 1 gem tương đương 4 bụi ấn hoặc 12 vàng. */
export const PG = { R: 7, SR: 20, SSR: 55, UR: 150, EX: 1200, SX: 6500 };
export const PGX = { ozrath: 9750 };
export const CG = { b: 10, s: 27, g: 67 };
