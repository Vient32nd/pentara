import {chromium} from 'playwright-core';
const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--no-sandbox']});const p=await b.newPage({viewport:{width:400,height:225}});
await p.route(/npm\/three@0\.170\.0\//,r=>r.fulfill({path:'/tmp/t/node_modules/three/'+r.request().url().match(/three@0\.170\.0\/([^?]*)/)[1],contentType:'text/javascript',headers:{'access-control-allow-origin':'*'}}));
p.on('console',m=>m.type()=='error'&&!/TUNNEL/.test(m.text())&&console.log('C',m.text().slice(0,300)));p.on('pageerror',e=>console.log('PE',e.message));
await p.addInitScript(k=>localStorage.setItem(k,'1'),'pentara-tut');await p.goto('http://localhost:4188/',{waitUntil:'commit'});await p.waitForFunction(()=>window.NA&&document.querySelector('#boot').hidden,null,{timeout:60000});
await p.waitForTimeout(3000);console.log('truoc',await p.evaluate(()=>NA.G.mode));for(let i=0;i<9;i++){const t=Date.now();await p.evaluate(i=>{const S=NA.S();S.ex=S.ex||{c:0,m:0,cy:0,r:{},bag:{},soul:0,q:{}};S.ex.m=8;window.__r='';NA.EX.start(i).then(()=>window.__r='xong')},i);
const r=await p.waitForFunction(()=>window.__r,null,{timeout:50000}).then(()=>'ok',()=>'TREO');console.log(i,r,Date.now()-t,await p.evaluate(()=>[document.querySelector('#load').hidden,document.querySelector('#loadBar').style.width,NA.G.mode].join('|')));await p.waitForTimeout(1500)}
await b.close();
