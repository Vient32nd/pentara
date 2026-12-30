// VIP: điểm tính theo nghìn đồng đã nạp, hoặc do quản trị tặng. Bảng này khớp với VIPT trong game.
export const VT = [0, 20, 50, 100, 200, 500, 1000, 2000, 5000, 8000, 12000, 18000, 25000, 35000, 50000, 70000, 100000, 140000, 200000, 300000, 500000];
export const vipLv = (x) => { let i = 0; while (i < 20 && x >= VT[i + 1]) i++; return i; };
const g = (k, n, id) => (id ? { k, id, n } : { k, n });
/** Quà VIP mỗi ngày. */
export const vipGift = (l) => [g('gold', 60 * l), g('dust', 15 * l), ...(l >= 3 ? [g(l >= 6 ? 'cg' : 'cs', l >= 16 ? 4 : l >= 12 ? 3 : l >= 8 ? 2 : 1)] : []), ...(l >= 5 ? [g('relic', l >= 15 ? 2 : 1, 'x')] : [])];
/** Giá mảnh và giá tướng nằm ở lib/price.js. 1 gem tương đương 4 bụi ấn hoặc 12 vàng. */
export const CG = { b: 10, s: 27, g: 67 };
