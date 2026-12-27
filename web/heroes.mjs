// sinh lib/heroes.js: bậc của từng tướng, và danh sách tướng cho quà, trận ghép
import fs from 'fs';const D='/home/claude/game3/src/';let s='';for(const f of fs.readdirSync(D).filter(f=>/^(5|6)/.test(f)))s+=fs.readFileSync(D+f,'utf8');
const o={};for(const m of s.matchAll(/id:'([a-z]+)',n:'[^']+',s:'[^']*',t:'[^']+',rar:'([A-Z]+)'/g))o[m[1]]=m[2];
{const on=(s.match(/const ON12='([^']*)'/)||[])[1]||'';for(const m of s.matchAll(/N12\('([a-z]+)','[^']+','[^']+','([A-Z]+)'/g))if(on.split(' ').includes(m[1]))o[m[1]]=m[2]}
{const on=((s.match(/const ON12='([^']*)'/)||[])[1]||'').split(' '),Z=(s.match(/const ZOD=\[([^\]]*)\]/)||[])[1];if(Z)for(const h of Z.match(/[a-z]+/g))if(on.includes(h))o[h]='UR'}
fs.writeFileSync('/home/claude/pentara/lib/heroes.js','// sinh tự động từ danh sách tướng trong game\nexport const RAR = '+JSON.stringify(o)+';\nexport const HERO = Object.keys(RAR).filter((k) => RAR[k] !== \'GX\' && k !== \'leoric\');\n');console.log(Object.keys(o).length,'tướng');
