// Mã thưởng. Quản trị tạo mã, mỗi người dùng một mã đúng một lần, mã có giới hạn thì hết lượt là đóng.
import { randomBytes } from 'node:crypto';
import { Bad, tidy, pub } from './core.js';
import { one, give } from './daily.js';
import { getCfg, setCfg, getUser, putUser, blobPut, Exists } from './store.js';

export const norm = (c) => String(c || '').toUpperCase().replace(/[^A-Z0-9]/g, '');
export const listCodes = async () => (await getCfg('codes')) || [];
export async function saveCodes(L) {
  if (!Array.isArray(L) || L.length > 100) throw new Bad('code');
  const old = new Map((await listCodes()).map((x) => [x.i, x])), seen = new Set();
  const N = L.map((x) => {
    const c = norm(x?.c), was = old.get(x?.i), m = Math.trunc(+x?.m) || 0, e = Math.trunc(+x?.e) || 0;
    if (!/^[A-Z0-9]{4,20}$/.test(c) || seen.has(c)) throw new Bad('code');
    if (!Array.isArray(x.g) || !x.g.length || x.g.length > 5 || m < 0 || m > 1e6) throw new Bad('gift');
    seen.add(c);
    return { i: was ? was.i : randomBytes(5).toString('hex'), c, n: tidy(x.n).slice(0, 60), g: x.g.map(one), m, e, u: was ? was.u | 0 : 0, on: x.on ? 1 : 0, t: was?.t || Date.now() };
  });
  if (!(await setCfg('codes', N))) throw new Bad('full', 503);
  return N;
}
const claim = async (k, d) => { try { await blobPut(k, d, { create: true }); return true; } catch (e) { if (e instanceof Exists) return false; throw e; } };
/** Ghi giữ chỗ bằng tệp chỉ tạo được một lần, nên bấm dồn dập hay nhiều người cùng lúc cũng không lố lượt. */
export async function redeem(i, raw) {
  const c = norm(raw), L = await listCodes(), x = c && L.find((q) => q.c === c);
  if (!x || !x.on) throw new Bad('nocode', 404);
  if (x.e && Date.now() > x.e) throw new Bad('oldcode', 409);
  if (x.m && x.u >= x.m) throw new Bad('outcode', 409);
  let u = await getUser(i);
  if ((u.cu || []).includes(x.i)) throw new Bad('usedcode', 409);
  if (!(await claim(`code/${x.i}/u/${i}.json`, { t: Date.now() }))) throw new Bad('usedcode', 409);
  if (x.m) {
    let ok = false;
    for (let n = x.u; n < x.m && !ok; n++) ok = await claim(`code/${x.i}/n/${n}.json`, { i });
    if (!ok) throw new Bad('outcode', 409);
  }
  let got = [];
  for (let k = 0; k < 4; k++) { // người chơi có thể đang lưu cùng lúc: ghi xong đọc lại cho chắc
    if (k) { await new Promise((r) => setTimeout(r, 300)); u = await getUser(i); }
    if ((u.cu || []).includes(x.i)) break;
    got = give(u.s, x.g, u); u.cu = [x.i, ...(u.cu || [])].slice(0, 300);
    if (!(await putUser(i, u, true, true))) throw new Bad('full', 503);
  }
  const N = await listCodes(), y = N.find((q) => q.i === x.i); if (y) { y.u = (y.u | 0) + 1; await setCfg('codes', N); }
  return { gift: got, ...pub(u) };
}
