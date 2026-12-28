# ghi bảng cân bằng và bảng giá vào game và máy chủ
import json,re
D=json.load(open('/tmp/bal.json'));H=json.load(open('/tmp/heroes.json'));f='/home/claude/game3/src/60_chars.js';s=open(f).read()
o=[h['id'] for h in H]
t="/* BẢNG CÂN BẰNG: đo bằng 450 trận hai máy tự đánh. [máu, sát thương] nhân thêm; PIX: chỉ số sức mạnh; PRG: giá cả bộ tính bằng gem */\nconst BL2="+json.dumps({i:D['B'][i] for i in o},separators=(',',':')).replace('"','')+",PIX="+json.dumps({i:round(100*2.718281828**(D['PI'][i]*.5)) for i in o},separators=(',',':')).replace('"','')+",PRG="+json.dumps({i:D['PR'][i] for i in o if i in D['PR']},separators=(',',':')).replace('"','')+";\n/* HẾT BẢNG */\n"
if '/* BẢNG CÂN BẰNG' in s:s=re.sub(r"/\* BẢNG CÂN BẰNG.*?/\* HẾT BẢNG \*/\n",lambda m:t,s,flags=re.S)
else:
    s=s.replace("const BAL={",t+"const BAL={").replace("c.pw=BAL[c.id]||1}","const q=BL2[c.id]||[1,1];c.hp=Math.round(c.hp*q[0]/10)*10;c.pw=(BAL[c.id]||1)*q[1]}")
open(f,'w').write(s)
P={i:D['PR'][i] for i in o if i in D['PR']}
open('/home/claude/pentara/lib/price.js','w').write("""// Giá cả bộ một tướng bằng gem, tính theo sức mạnh đo được. Bảng này sinh tự động, khớp với PRG trong game.
import { RAR, HERO } from './heroes.js';
export const PRG = """+json.dumps(P,separators=(',',':'))+""";
export const partGem = (h) => Math.round((PRG[h] || 0) / 5);
/** Bốn tướng giảm 20% mỗi tuần, đổi vào 0 giờ thứ hai giờ Việt Nam. */
export const WEEK = 20;
export const weekNo = (t = Date.now()) => Math.floor((t + 7 * 3600e3 - 4 * 86400e3) / (7 * 86400e3));
const by = (r) => HERO.filter((h) => RAR[h] === r).sort();
export const weekly = (hide = [], t = Date.now()) => { const w = weekNo(t); return [['SX', 1, 3], ['EX', 1, 4], ['UR', 2, 7]].flatMap(([r, n, k]) => { const L = by(r).filter((h) => !hide.includes(h)); return Array.from({ length: Math.min(n, L.length) }, (_, i) => L[(w * k + i * 11) % L.length]); }); };
/** Tướng dùng thử: từ Tối thượng trở lên, càng mạnh càng hiếm. */
const ODDS = [['EX', 88], ['SX', 11], ['GX', 1]];
export function rollTrial(skip, rnd = Math.random) {
  const pool = ODDS.map(([r, w]) => [Object.keys(RAR).filter((h) => RAR[h] === r && !skip(h)), w]).filter(([L]) => L.length);
  if (!pool.length) return null;
  let x = rnd() * pool.reduce((a, [, w]) => a + w, 0), L = pool[0][0];
  for (const [l, w] of pool) { x -= w; if (x <= 0) { L = l; break; } }
  const W = L.map((h) => (4000 / (PRG[h] || 4000)) ** 3); let y = rnd() * W.reduce((a, b) => a + b, 0);
  for (let i = 0; i < L.length; i++) { y -= W[i]; if (y <= 0) return L[i]; }
  return L[L.length - 1];
}
""")
