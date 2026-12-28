// Máy chủ thử tại chỗ: phục vụ public/ và gọi thẳng các hàm trong api/ với kho giả.  node dev.mjs [cổng]
import http from 'node:http';import fs from 'node:fs';import path from 'node:path';import {pathToFileURL} from 'node:url';
process.env.PENTARA_FAKE='1';const R='/home/claude/pentara/',P=path.normalize(R+'public'),T={html:'text/html; charset=utf-8',js:'text/javascript',json:'application/json',webp:'image/webp',mp4:'video/mp4',svg:'image/svg+xml',png:'image/png',jpg:'image/jpeg',webmanifest:'application/manifest+json'};
const port=+(process.argv[2]||4173);
http.createServer(async(q,s)=>{const u=new URL(q.url,'http://'+q.headers.host);
  if(u.pathname.startsWith('/api/')){const n=u.pathname.slice(5).replace(/[^a-z]/g,'');const f=R+'api/'+n+'.js';if(!fs.existsSync(f)){s.writeHead(404).end();return}const m=await import(pathToFileURL(f).href);const h=m[q.method];if(!h){s.writeHead(405).end();return}const B=[];for await(const c of q)B.push(c);const r=await h(new Request(u,{method:q.method,headers:q.headers,body:['GET','HEAD'].includes(q.method)?undefined:Buffer.concat(B)}));s.writeHead(r.status,Object.fromEntries(r.headers));s.end(Buffer.from(await r.arrayBuffer()));return}
  const f=path.join(P,u.pathname==='/'?'index.html':path.normalize(u.pathname));if(!f.startsWith(P)||!fs.existsSync(f)||fs.statSync(f).isDirectory()){s.writeHead(404).end();return}
  s.writeHead(200,{'content-type':T[f.split('.').pop()]||'application/octet-stream','content-length':fs.statSync(f).size});fs.createReadStream(f).pipe(s)}).listen(port,()=>console.log('http://localhost:'+port));
