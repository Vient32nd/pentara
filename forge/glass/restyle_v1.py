import re,json
P='/home/claude/game3/src/00_head.html'; s=open('/home/claude/bk/00_head.v2.html').read()
G=json.load(open('/home/claude/forge/glass/glass.json'))
s=s.replace('family=Cinzel:wght@600;700&family=Spectral+SC:wght@600;700;800','family=Grenze+Gotisch:wght@500;600;700&family=Grenze:ital,wght@0,500;0,600;0,700;1,500')
s=s.replace('--disp:"Spectral SC","Times New Roman",serif','--disp:"Grenze Gotisch","Grenze",Georgia,serif;--sub:"Grenze",Georgia,serif')
s=s.replace('Cinzel,var(--disp)','var(--disp)')
def rule(m):
    r=m.group(0)
    if 'var(--disp)' not in r or r.startswith(':root'): return r
    r=re.sub(r';?text-transform:uppercase','',r); r=re.sub(r';?letter-spacing:[^;}]+','',r); r=re.sub(r';?margin-right:-\.\d+em','',r)
    f=re.search(r'font:(\d+) ([^;}]*?)/([\d.]+) var\(--disp\)',r)
    if f:
        nums=[float(x) for x in re.findall(r'([\d.]+)px',f.group(2))]; big=max(nums or [99])
        k=1.24 if big>=20 else 1.16
        sz=re.sub(r'([\d.]+)(px|vw|vh|cqw)',lambda q:f'{round(float(q.group(1))*k,2):g}{q.group(2)}',f.group(2))
        r=r.replace(f.group(0),f'font:{f.group(1)} {sz}/{f.group(3)} var(--{"disp" if big>=20 else "sub"})')
    return r.replace('{;','{')
s=re.sub(r'[^{}]*\{[^{}]*\}',rule,s)
# bỏ khối kiểu cũ của cụm chế độ
s=re.sub(r'#modes\{position:absolute.*?\n(?=@media\(max-width:1000px\))','',s,flags=re.S)
s=re.sub(r'#modes\{grid-template-columns:repeat\(3,1fr\)\}#mEx.*?\n','',s)
s=s.replace('#modes,#mGo{width:min(38vw,440px)}','').replace('#modes{width:auto;grid-template-columns:repeat(3,1fr)}#mEx{height:92px;grid-column:1/4}#modes .mode:not(#mEx){height:66px;padding:0 10px 9px}#mGo{width:auto}','').replace('#modes,#mGo{width:300px}#mEx{height:74px}#modes .mode:not(#mEx){height:46px}','')
a=s.index('@media(max-width:1000px) and (min-width:861px){#mName'); b=s.index('</style>',a); s=s[:a]+s[b:]
a=s.index('<div id="modes">'); b=s.index('</section>',a)
s=s[:a]+'''<nav id="modes" aria-label="Chế độ chơi"><i id="mBeam" aria-hidden="true"></i><button class="mode on" id="mEx"><span><b>Khám phá</b><small></small></span></button><button class="mode" id="mFight"><span><b>Đấu trường</b><small>Đấu tay đôi, thắng hai hiệp</small></span></button><button class="mode" id="mTower" data-go="tower"><span><b>Tháp Pentara</b><small></small></span></button><button class="mode" id="mTrain"><span><b>Luyện tập</b><small>Thử chiêu của mọi tướng</small></span></button></nav>'''+s[b:]
s=s.replace('<b>PENTARA</b>','<b>Pentara</b>')
box={'mEx':'ex','mFight':'ar','mTower':'to','mTrain':'tr'}; css=''
# chữ: x, y (theo khung 620x900), cỡ, góc nghiêng, màu ánh sáng hắt
T={'mEx':(104,146,82,2.2,'#5d9ac0'),'mFight':(58,392,70,2.6,'#c2404a'),'mTower':(74,612,56,.4,'#7d62c4'),'mTrain':(112,772,54,-1.6,'#4c9474')}
for i,k in box.items():
    x,y,w,h=G[k]['box']; tx,ty,fs,ro,cl=T[i]
    css+=f"#{i}{{left:{x}%;top:{y}%;width:{w}%;height:{h}%;--g0:url(art/ui-g{k}d.webp);--g1:url(art/ui-g{k}l.webp);--ro:{ro}deg;clip-path:polygon({','.join(f'{a:g}% {b:g}%' for a,b in G[k]['clip'])})}}#{i} span{{left:{(tx/6.2-x)/w*100:.1f}%;top:{(ty/9-y)/h*100:.1f}%}}#{i} b{{font-size:{fs/9:.2f}cqh}}#modes:has(#{i}.on){{--hl:{cl};--hy:{y+h/2:.0f}%}}\n"
wav="url(\"data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 600 8' preserveAspectRatio='none'%3E%3Cpath d='M0 4.600C60 2.600 98 5.800 171 4.200S300 3 352 4.900 498 3.200 600 4.400' fill='none' stroke='%2323262e' stroke-width='5.500'/%3E%3Cpath d='M0 3.400C60 1.400 98 4.600 171 3S300 1.800 352 3.700 498 2 600 3.200' fill='none' stroke='%23a58d62' stroke-width='1'/%3E%3C/svg%3E\")"
css='''<style>
/* ==== KÍNH MÀU GHÉP CHÌ: ngôn ngữ hình khối của cả giao diện, lấy từ ô cửa kính trong sảnh ==== */
:root{--lead:'''+wav+'''}
#menu::before{content:"";position:absolute;inset:0;pointer-events:none!important;background:linear-gradient(90deg,#04080fc9 0,#04080f66 26%,#0000 44%),linear-gradient(0deg,#04080fb8,#0000 30%)}
#modes{position:absolute;right:0;top:58px;height:calc(100% - 58px);aspect-ratio:620/900;container-type:size;--hl:#5d9ac0;--hy:18%}
#mBeam{position:absolute;z-index:-1;pointer-events:none;right:12%;top:calc(var(--hy) - 38%);width:135%;height:76%;background:radial-gradient(50% 50% at 62% 50%,color-mix(in srgb,var(--hl) 46%,#0000),#0000 74%);mix-blend-mode:screen;transition:top .45s cubic-bezier(.2,.7,.2,1);animation:nm .8s both}
.mode{position:absolute;display:block;transform-origin:100% 50%;transition:transform .38s cubic-bezier(.2,.75,.2,1);-webkit-tap-highlight-color:transparent;animation:gin .6s cubic-bezier(.2,.75,.2,1) backwards}
.mode:nth-of-type(2){animation-delay:.07s}.mode:nth-of-type(3){animation-delay:.14s}.mode:nth-of-type(4){animation-delay:.21s}@keyframes gin{from{opacity:0;transform:translateX(16%)}}
.mode::before,.mode::after{content:"";position:absolute;inset:0;background:var(--g0) 0 0/100% 100% no-repeat}.mode::after{background-image:var(--g1);opacity:0;transition:opacity .32s}
.mode.on{transform:scale(1.026)}.mode.on::after{opacity:1}.mode:active{transform:scale(1.008)}.mode:focus-visible{outline:0}
.mode span{position:absolute;z-index:1;display:grid;gap:.5cqh;transform:rotate(var(--ro));transform-origin:0 50%;white-space:nowrap;text-shadow:0 .3cqh .5cqh #000c,0 0 2.4cqh #000a}
.mode b{font-family:var(--disp);font-weight:700;line-height:1;color:#cfc6b2;transition:color .3s}.mode.on b{color:#fff6e0}
.mode small{padding-left:.3em;font:500 max(13.5px,2.45cqh)/1.2 var(--num);color:#a9a598;transition:color .3s}.mode.on small{color:#e9dfc8}
'''+css+'''
#mName{position:absolute;left:max(3.6vw,18px);bottom:max(6vh,26px);width:min(38vw,640px)}
#mName h2{font-size:calc(var(--fs,1)*clamp(56px,min(7.8vw,15.200vh),154px));line-height:.8;font-weight:600;margin:0 0 .17em;color:#f3e9d2}#mName h2 i{display:block}#mName h2 i+i{margin-left:.36em}
#mName .ep{font:italic 500 clamp(18px,1.75vw,29px)/1.15 var(--sub);color:#d8cdb4}
#mName .mt{display:flex;align-items:center;gap:20px;margin:12px 0 22px;padding:0;border:0;max-width:none;font:500 17px/1.2 var(--num);color:#a9aab0}#mName .mt b{font-weight:600;color:var(--tx)}
#mName .skr{display:flex;align-items:center;gap:13px;padding-left:4px}#mName .skr span{box-shadow:none;width:clamp(42px,3.5vw,58px);flex:none}#mName .skr span:first-child{width:clamp(34px,2.8vw,46px)}#mName .skr span:last-child{width:clamp(56px,4.9vw,80px)}
#mName .skr .sk{border-radius:50%;box-shadow:0 0 0 2px #0a0c11,0 0 0 4px #3a3d45,-1px -1px 0 4.600px #a08c66,1px 2px 0 5.200px #0a0c11}
#mName .lnk{margin-top:20px;display:inline-block}
.lnk{font:600 18px/1 var(--sub);letter-spacing:0;text-transform:none;border:0;padding:12px 0;background:var(--lead) 0 calc(100% - 4px)/100% 6px no-repeat}
/* chữ: không ánh vàng chuyển màu, không giãn chữ hoa */
.gt{letter-spacing:0!important;margin-right:0!important}.gt,.hd h1,.logo b{background:none;color:#f3e9d2;-webkit-text-fill-color:currentColor}.hd h1{letter-spacing:0;font-weight:600;font-size:clamp(42px,4.700vw,78px);line-height:.92}
.logo b{font-weight:600;font-size:clamp(64px,12vw,156px);line-height:.86;margin:.04em 0 0}.logo span{margin-top:8px;font:italic 500 clamp(17px,1.9vw,26px)/1 var(--sub);letter-spacing:0;color:#c9bfa8}.logo span::before,.logo span::after{display:none}
.rar{font:600 17px/1 var(--sub);letter-spacing:0;text-transform:none}.rg,.cx .np::before{border-radius:50%;transform:none}.rg{width:9px;height:9px;box-shadow:0 0 0 2px #15171d,inset 1px 1px 1px #fff8}
.exu{font:600 17px/1 var(--sub);letter-spacing:0;text-transform:none}
.hd::after{height:7px;background:var(--lead) 0 0/100% 100% no-repeat}.pan::before{height:6px;top:-3px;background:var(--lead) 0 0/100% 100% no-repeat}
/* nút: một tấm kính, cạnh cắt tay */
.cta,.btn,.act button{--ct:0px;font:700 calc(var(--bh)*.44)/1 var(--sub);letter-spacing:0;text-transform:none;padding:0 30px;clip-path:none;color:#e6dcc4;background:none;border:0 solid;border-image:url(art/ui-gb2d.webp) 34 fill/17px stretch;text-shadow:0 1px 3px #000b}
:is(.cta,.btn,.act button)::before,button.cta.cta::before{content:"";inset:0;clip-path:none;background:none;border:0 solid;border-image:url(art/ui-gb2l.webp) 34 fill/17px stretch;box-shadow:none;opacity:0;transition:opacity .2s}
:is(.btn,.act button:not(.cta)):hover:not(:disabled){color:#fff6e0;background:none}:is(.btn,.act button:not(.cta)):hover:not(:disabled)::before{opacity:1;background:none}
button.cta.cta{color:#1c1206;text-shadow:0 1px 0 #ffe9b04d;background:none;border:0 solid;border-image:url(art/ui-gb1l.webp) 34 fill/17px stretch}button.cta.cta::before{display:none}.cta::after{display:none}
.btn.red{color:#f0b6ae;background:none}
h3,.page h2.s{font-family:var(--sub)}.hd p{margin-top:14px}#fGo{letter-spacing:0}
.chips button{font:600 18px/1 var(--sub);letter-spacing:0;text-transform:none}.chips button::after{height:6px;bottom:3px;background:var(--lead) 0 0/100% 100% no-repeat;filter:brightness(1.6)}
@media(min-width:981px){.side.e .cw{width:min(46%,27vh)}.side.e .pick{grid-template-columns:repeat(9,1fr);gap:5px}}#explore .hd{display:none}.exh>div{max-width:min(860px,100%)}#auF .logo span{font-size:18px;letter-spacing:0;margin-top:4px}#auF .logo b{font-size:clamp(52px,5.200vw,84px)}#fight .skr{gap:6px;flex-wrap:nowrap}#fight .skr span{width:auto;flex:1 1 0;max-width:46px}.exh{min-height:min(42vh,400px);box-shadow:none;background:linear-gradient(90deg,#04070df5 4%,#04070d8f 44%,#04070d00 78%),var(--bg) 50% 40%/cover;-webkit-mask:linear-gradient(90deg,#000 60%,#0000);mask:linear-gradient(90deg,#000 60%,#0000)}.exh h2{font-size:clamp(46px,5.800vw,96px);font-weight:600;line-height:.86}.exh small{font:italic 500 19px/1 var(--sub);letter-spacing:0}.exh li::before{border-radius:50%;transform:none}
#exT .exg{display:grid;grid-template-columns:repeat(9,1fr);gap:clamp(6px,.9vw,16px);margin-top:6px}#exT .rgb{aspect-ratio:100/176;min-height:0;padding:0 11% 13%;text-align:center;justify-items:center;background:none;-webkit-mask:url(\"data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 176' preserveAspectRatio='none'%3E%3Cpath d='M5 172V72C5 44 25 18 50 4C75 18 95 44 95 72V172Z' stroke='%23000' stroke-width='6'/%3E%3C/svg%3E\") 0 0/100% 100%;mask:url(\"data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 176' preserveAspectRatio='none'%3E%3Cpath d='M5 172V72C5 44 25 18 50 4C75 18 95 44 95 72V172Z' stroke='%23000' stroke-width='6'/%3E%3C/svg%3E\") 0 0/100% 100%}#exT .rgb::after{background:url(\"data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 176' preserveAspectRatio='none'%3E%3Cg fill='none' vector-effect='non-scaling-stroke'%3E%3Cpath d='M5 172V72C5 44 25 18 50 4C75 18 95 44 95 72V172Z' stroke='%2314171d' stroke-width='6'/%3E%3Cpath d='M5 172V72C5 44 25 18 50 4C75 18 95 44 95 72V172Z' stroke='%235a5548' stroke-width='2.600'/%3E%3Cpath d='M5 72C24 80 76 80 95 72M50 4V77' stroke='%2314171d' stroke-width='2.400' opacity='.8'/%3E%3C/g%3E%3C/svg%3E\") 0 0/100% 100% no-repeat,linear-gradient(0deg,#04070df5 8%,#04070d80 40%,#0000 62%);box-shadow:none}#exT .rgb::before{inset:3px 4%}#exT .rgb b{font:600 clamp(15px,1.35vw,21px)/1.05 var(--sub)}#exT .rgb.on{transform:translateY(-8px)}#exT .rgb.on::before{filter:none}
@media(max-width:860px){#exT .exg{grid-template-columns:repeat(3,1fr)}.exh{-webkit-mask:none;mask:none;background:linear-gradient(90deg,#04070de6,#04070d99),var(--bg) 50% 40%/cover}.exh h2{font-size:clamp(40px,11.500vw,64px)}.exh li{color:#9aa0aa}#exT .rgb b{font-size:18px}}
/* thanh trên */
#top::after{height:7px;bottom:-4px;background:var(--lead) 0 0/100% 100% no-repeat}#wm b{font-weight:600;font-size:31px}#wm .ui{--w:28px}
#tabs button{font:600 20px/1 var(--sub);color:#a59f91;padding:0 14px}#tabs [aria-current=page]{background:none;color:#fff3d8}#tabs button::after{height:7px;bottom:1px;background:var(--lead) 0 0/100% 100% no-repeat;filter:brightness(1.7) sepia(.3)}
@media(max-width:1180px) and (min-width:861px){#tabs button{padding:0 9px;font-size:18px}#modes{right:-4vw}}
@media(max-width:860px) and (min-height:481px),(max-width:599px){#menu::before{background:linear-gradient(0deg,#04080ff0 30%,#0000 60%),linear-gradient(#04080fb0,#0000 34%)}#mName{left:18px;top:74px;bottom:auto;width:80vw}#mName h2{font-size:clamp(50px,15.500vw,92px)}#mName .mt,#mName .skr{display:none}#mName .lnk{margin-top:2px}
#modes{left:0;right:0;top:auto;bottom:64px;height:min(43vh,360px);width:auto;aspect-ratio:auto;display:flex;flex-direction:column;gap:3px;container-type:inline-size}#mBeam{display:none}.mode.mode{position:relative!important;left:auto!important;top:auto!important;width:auto!important;height:auto!important;flex:1;margin-left:5%;clip-path:polygon(2.500% 5%,38% 0,71% 4%,100% 1%,100% 97%,60% 100%,27% 95%,0 99%)!important}.mode:nth-of-type(1){flex:1.350}.mode:nth-of-type(2){margin-left:0}.mode::before,.mode::after{background-size:100% auto;background-position:50% 46%}.mode.mode span{left:7%!important;top:50%!important;transform:translateY(-52%) rotate(var(--ro));gap:0}.mode.mode b{font-size:clamp(24px,7.300cqw,42px)}.mode small{font-size:14px}
#tabs button{font-size:14px!important;padding:0 2px}}
@media(max-width:599px){#mFight.mode span{top:43%!important}}
@media(max-height:480px) and (min-width:600px){#mName{left:18px;top:auto;bottom:20px;width:46vw}#mName h2{font-size:46px}#mName .mt,#mName .skr,#mName .lnk{display:none}#mName .ep{font-size:17px}#modes{left:auto;right:0;top:50px;bottom:auto;height:calc(100% - 50px);width:330px;aspect-ratio:auto;display:block;container-type:size}.mode small{display:none}}
@media(max-height:480px) and (min-width:600px) and (max-width:860px){#modes{height:calc(100% - 112px)}#mName{bottom:76px}}
</style>
'''
k=s.rindex('</style>')+8; s=s[:k]+'\n'+css+s[k:]
open(P,'w').write(s)
