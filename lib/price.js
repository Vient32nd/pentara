// Giá cả bộ một tướng bằng gem, tính theo sức mạnh đo được. Bảng này sinh tự động, khớp với PRG trong game.
import { RAR, HERO } from './heroes.js';
export const PRG = {"everard":5400,"winifred":5400,"noelle":1000,"desmond":1000,"rainer":1000,"corne":5400,"horatio":5400,"rosalba":1000,"tamsin":1000,"octavio":1000,"thad":5350,"cosima":5350,"phil":1000,"leon":1000,"jasper":1000,"finn":5300,"aub":5300,"meli":1000,"lenore":1000,"auguste":1000,"gaspard":5300,"quentin":5250,"ingrid":1000,"barth":1000,"orsolya":1000,"severin":5250,"cassius":1000,"thalia":1000,"barnaby":1000,"ottilie":450,"emeric":5150,"amara":1000,"hector":1000,"odessa":1000,"linnea":450,"lysander":5100,"selene":5200,"rosalind":1000,"zane":1000,"nadia":450,"bao":1000,"quill":1000,"rowena":450,"ilaria":1000,"kai":950,"lucien":15400,"soren":5200,"grumak":55,"thorne":60,"seiran":60,"tobias":45,"odette":55,"bram":50,"nell":45,"piers":45,"wren":45,"hugo":60,"ivy":50,"ignara":120,"tuyet":130,"umbra":125,"arden":110,"cupid":110,"julian":150,"maren":125,"dorian":140,"odile":140,"magnus":150,"zephyra":125,"caspian":150,"axiom":390,"vesper":300,"valdemar":350,"voltar":400,"tamae":300,"damien":300,"grace":330,"elowen":300,"arachne":310,"ezra":360,"jaxon":300,"isolde":320,"ethan":330,"celestine":380,"gideon":350,"isadora":400,"leopold":400,"vivienne":380,"alistair":360,"astraea":900,"equinox":800,"drake":950,"ophaniel":850,"nezha":800,"blaise":1000,"wuchang":850,"varek":900,"brannoc":900,"wukong":850,"mortimer":900,"yama":900,"cerberus":950,"aurelius":850,"torrin":900,"scarlett":900,"dunmore":950,"cordelia":800,"lucan":900,"kane":900,"cassian":850,"octavia":900,"sabine":900,"cyrus":1000,"lucinda":1100,"ragnar":1100,"eleanora":1000,"cornelius":1050,"rowan":1000,"bastian":1100,"juno":1050,"nerissa":1100,"regina":1100,"vesta":1050,"edmund":1050,"ravenna":1000,"archer":900,"silvan":1050,"lorelei":1100,"marisol":1000,"orion":1100,"kairon":4000,"felix":4000,"medusa":4000,"silas":4800,"vermilia":4000,"astoria":4500,"phaedra":4000,"mirelle":4000,"ambrose":4700,"evangeline":4300,"brynhild":4700,"malachai":4900,"ondine":4500,"evander":5000,"ozrath":15000,"erebus":10500,"helianthe":9500,"lumen":9000,"alaric":8500,"caelan":12000,"bodhi":11000,"valen":16500,"kestra":13000,"balgor":15500,"lacviet":15400,"auco":14300,"thessaly":14800};
/** Tướng khóa bán bằng gem: hiện không có. */
export const noCash = () => false;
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
