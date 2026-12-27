// enc.mjs in dir keys.js : nén, mã hoá AES-GCM, giữ khoá của ba bản gần nhất
import fs from 'node:fs';import zlib from 'node:zlib';import {createHash,randomBytes,createCipheriv} from 'node:crypto';
const[,,src,dir,kf]=process.argv,b=fs.readFileSync(src),id=createHash('sha256').update(b).digest('hex').slice(0,16);fs.mkdirSync(dir,{recursive:true});
let K={};try{K=(await import(kf)).KEYS}catch{}
if(!K[id]||!fs.existsSync(dir+id+'.bin')){const k=randomBytes(32),i=randomBytes(12),c=createCipheriv('aes-256-gcm',k,i),z=zlib.gzipSync(b,{level:9}),o=Buffer.concat([c.update(z),c.final(),c.getAuthTag()]);fs.writeFileSync(dir+id+'.bin',o);K={[id]:{k:k.toString('base64'),i:i.toString('base64')},...K}}
const L=Object.entries(K).slice(0,3);fs.writeFileSync(kf,'// khoá mở gói mã game, sinh tự động mỗi lần đưa lên\nexport const KEYS = '+JSON.stringify(Object.fromEntries(L),null,1)+';\n');for(const f of fs.readdirSync(dir))if(!L.some(([n])=>f===n+'.bin'))fs.unlinkSync(dir+f);
console.log(id,(fs.statSync(dir+id+'.bin').size/1024|0)+'KB');
