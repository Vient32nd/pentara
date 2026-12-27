import {chromium} from 'playwright-core';
const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--no-sandbox']});const p=await b.newPage({viewport:{width:480,height:270}});
await p.route(/npm\/three@0\.170\.0\//,r=>r.fulfill({path:'/tmp/t/node_modules/three/'+r.request().url().match(/three@0\.170\.0\/([^?]*)/)[1],contentType:'text/javascript',headers:{'access-control-allow-origin':'*'}}));
p.on('console',m=>m.type()=='error'&&console.log('C',m.text().slice(0,200)));p.on('pageerror',e=>console.log('PE',e.message));const t=Date.now();const bad=[];p.on('response',r=>r.status()>=400&&bad.push(r.status()+' '+r.url()));
await p.goto('http://localhost:4188/',{waitUntil:'commit'});for(let i=0;i<30;i++){await p.waitForTimeout(1000);const h=await p.evaluate(()=>[document.querySelector('#boot').hidden,document.querySelector('#bootMsg').textContent,document.querySelector('#bootBar').style.width].join('|'));if(i%4==0||h.startsWith('true'))console.log(Date.now()-t,h);if(h.startsWith('true'))break}
console.log(bad.slice(0,5));await b.close();
