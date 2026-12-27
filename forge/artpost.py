import sys,os,json,math,numpy as np,cv2
from PIL import Image,ImageDraw
D='/home/claude/forge/artout/';BG='/home/claude/game3/art/'
sys.path.insert(0,'/home/claude/forge')
CI={'rhen':('#4db8ff','#ffe2a0','spark'),'grumak':('#4dffa0','#c8b48a','rock'),'thorne':('#8dff5a','#ffd1f0','leaf'),'seiran':('#5dfff0','#eafffb','wind'),'axiom':('#2fa8ff','#ff2638','hex'),'ignara':('#ff7a2a','#ffd05a','ember'),'tuyet':('#8fdcff','#ffffff','snow'),'umbra':('#2effd5','#4a7aff','spark'),'vesper':('#b14bff','#ffd76a','card'),'valdemar':('#d13bff','#ff2458','bat'),'voltar':('#ffe14a','#6fa8ff','bolt'),'tamae':('#ff9a4a','#ff4a8a','petal'),'kairon':('#4dffe8','#ffcf6a','spark'),'ozrath':('#ff3df2','#8a5bff','spark'),'astraea':('#ffd76a','#8fa0ff','star'),'drake':('#9fc0ff', '#ffffff', 'scale'),'arden':('#8f5bff', '#e6b0ff', 'crystal'),'damien':('#ff3524', '#ffb06a', 'link'),'grace':('#ffe2a0', '#9fd8ff', 'feather'),'felix':('#dcff3d', '#8a3dff', 'mask'),'equinox':('#ffc24a', '#7f9bff', 'star')}
hx=lambda h:np.array([int(h.lstrip('#')[i:i+2],16)/255 for i in(0,2,4)],np.float32)
def noise(w,h,s,seed):
    r=np.random.default_rng(seed);o=np.zeros((h,w),np.float32);a=1;t=0
    for k in range(5):
        n=r.random((max(2,int(h/s))+2,max(2,int(w/s))+2)).astype(np.float32);o+=a*cv2.resize(n,(w,h),interpolation=cv2.INTER_CUBIC);t+=a;a*=.55;s=max(2,s/2.1)
    return o/t
def blur(x,s):return cv2.GaussianBlur(x,(0,0),s)
def shape(kind,s,rng,c1,c2):
    """một mẩu trang trí bay trong không khí, RGBA cỡ s"""
    S=s*4;im=Image.new('RGBA',(S,S),(0,0,0,0));g=ImageDraw.Draw(im);C=tuple(int(x*255) for x in (c1 if rng.random()<.6 else c2));h=S/2
    if kind=='card':g.rounded_rectangle([S*.28,S*.12,S*.72,S*.88],S*.05,fill=(246,238,222,255),outline=C+(255,),width=max(2,S//40));g.polygon([(h,S*.32),(S*.60,h),(h,S*.68),(S*.40,h)],fill=C+(255,))
    elif kind=='leaf':g.polygon([(h,S*.08),(S*.70,S*.42),(h,S*.92),(S*.30,S*.42)],fill=C+(255,));g.line([(h,S*.1),(h,S*.95)],fill=(255,255,255,120),width=S//50)
    elif kind=='petal':g.pieslice([S*.2,S*.1,S*.8,S*.9],200,340,fill=C+(255,));g.ellipse([S*.3,S*.25,S*.7,S*.75],fill=C+(255,))
    elif kind=='snow':
        for i in range(6):
            a=i*math.pi/3;x,y=math.cos(a),math.sin(a);g.line([(h,h),(h+x*S*.42,h+y*S*.42)],fill=(255,255,255,255),width=S//22)
            for t in(.55,.8):
                for q in(-.6,.6):b=a+q;g.line([(h+x*S*.42*t,h+y*S*.42*t),(h+x*S*.42*t+math.cos(b)*S*.12,h+y*S*.42*t+math.sin(b)*S*.12)],fill=(255,255,255,255),width=S//30)
    elif kind=='rock':g.polygon([(h+math.cos(a)*S*.38*rng.uniform(.7,1),h+math.sin(a)*S*.38*rng.uniform(.7,1)) for a in np.linspace(0,6.28,8)[:-1]],fill=(70,78,90,255))
    elif kind=='bat':g.polygon([(S*x,S*(y+.1)) for x,y in((.5,.42),(.56,.28),(.62,.36),(.82,.2),(.98,.46),(.8,.42),(.7,.52),(.58,.5),(.5,.66),(.42,.5),(.3,.52),(.2,.42),(.02,.46),(.18,.2),(.38,.36),(.44,.28))],fill=(24,6,34,255))
    elif kind=='star':g.polygon([(h+math.cos(i*math.pi/4)*S*(.46 if i%2==0 else .08),h+math.sin(i*math.pi/4)*S*(.46 if i%2==0 else .08)) for i in range(8)],fill=C+(255,))
    elif kind=='hex':g.polygon([(h+math.cos(i*math.pi/3)*S*.4,h+math.sin(i*math.pi/3)*S*.4) for i in range(6)],outline=C+(255,),width=S//16)
    elif kind=='scale':g.polygon([(h,S*.06),(S*.80,S*.34),(S*.74,S*.70),(h,S*.95),(S*.26,S*.70),(S*.20,S*.34)],fill=C+(235,));g.line([(h,S*.12),(h,S*.88)],fill=(255,255,255,190),width=S//26)
    elif kind=='crystal':g.polygon([(h,S*.04),(S*.66,S*.34),(S*.60,S*.96),(S*.40,S*.96),(S*.34,S*.34)],fill=C+(240,));g.polygon([(h,S*.04),(S*.66,S*.34),(h,S*.44)],fill=(255,240,255,200));g.line([(h,S*.44),(h,S*.95)],fill=(255,255,255,150),width=S//40)
    elif kind=='link':g.rounded_rectangle([S*.32,S*.10,S*.68,S*.90],S*.18,outline=(60,40,44,255),width=S//9);g.rounded_rectangle([S*.35,S*.13,S*.65,S*.87],S*.15,outline=C+(200,),width=S//40)
    elif kind=='feather':
        g.polygon([(h,S*.03),(S*.62,S*.20),(S*.66,S*.55),(S*.56,S*.80),(h,S*.86),(S*.42,S*.78),(S*.36,S*.50),(S*.40,S*.18)],fill=(250,250,255,240));g.line([(h,S*.05),(h,S*.98)],fill=(190,200,226,255),width=S//40)
        for t in(.32,.5,.66):g.line([(h,S*t+S*.05),(S*.66,S*t-S*.07)],fill=(200,210,232,170),width=S//70)
    elif kind=='mask':g.pieslice([S*.22,S*-.10,S*.78,S*.94],0,180,fill=(248,244,250,255));g.rectangle([S*.22,S*.20,S*.78,S*.43],fill=(248,244,250,255));g.rectangle([h,S*.20,S*.78,S*.43],fill=C+(255,));g.pieslice([S*.22,S*-.10,S*.78,S*.94],0,90,fill=C+(255,));g.ellipse([S*.31,S*.36,S*.45,S*.45],fill=(10,6,20,255));g.ellipse([S*.55,S*.36,S*.69,S*.45],fill=(10,6,20,255));g.arc([S*.36,S*.45,S*.64,S*.74],20,160,fill=(10,6,20,255),width=S//30)
    else:return None
    im=im.rotate(rng.uniform(0,360),resample=Image.BICUBIC);w=max(2,int(s*(rng.uniform(.45,1) if kind in('card','leaf','petal','feather','mask','scale') else 1)));return np.asarray(im.resize((w,s),Image.LANCZOS)).astype(np.float32)/255
def paste(C,q,x,y,al=1.,bl=0):
    if bl:p=int(bl*3);q=np.pad(q,((p,p),(p,p),(0,0)));A=q[...,3:]*1.;q=np.dstack([blur(q[...,:3]*A,bl),blur(q[...,3],bl)]);q[...,:3]/=np.maximum(q[...,3:],1e-3)
    h,w=q.shape[:2];x=int(x-w/2);y=int(y-h/2);H,W=C.shape[:2];a0,b0=max(0,x),max(0,y);a1,b1=min(W,x+w),min(H,y+h)
    if a1<=a0 or b1<=b0:return
    r=q[b0-y:b1-y,a0-x:a1-x];a=r[...,3:]*al;C[b0:b1,a0:a1]=C[b0:b1,a0:a1]*(1-a)+r[...,:3]*a
def back(id,W,H,cfg,seed=1,sig=1.,cx=.5,cy=.42,zoom=1.):
    c1,c2,kind=CI[id];c1,c2=hx(c1),hx(c2);src=cv2.cvtColor(cv2.imread(BG+f"bg-{cfg['bg']}.webp"),cv2.COLOR_BGR2RGB).astype(np.float32)/255;h=900/zoom;w=h*W/H;x0=(1600-w)*cfg.get('bx',.5);y0=(900-h)*.35;q=cv2.resize(src[int(y0):int(y0+h),int(x0):int(x0+w)],(W,H),interpolation=cv2.INTER_AREA);q=blur(q,W/170*zoom)
    l=(q*[.3,.59,.11]).sum(2,keepdims=True);t=np.clip(l*1.25,0,1);gm=np.where(t<.45,c1*.10*(1-t/.45)+c1*.62*(t/.45),c1*.62*(1-(t-.45)/.55)+(c1*.35+.65)*((t-.45)/.55));C=(q*.45+gm*.55)*.62;Y,X=np.mgrid[0:H,0:W].astype(np.float32);u=(X/W-cx)*W/H;v=Y/H-cy;r=np.hypot(u,v)
    n=noise(W,H,W*.45,seed)
    C=C*(1-.72*np.clip((r-.28)/.62,0,1)**1.2)[...,None];an=np.arctan2(v,u);rn=np.random.default_rng(seed+5);ph=rn.random(26)*6.28;rays=sum(np.maximum(0,np.cos(an*k+p))**7 for k,p in zip((7,11,17,23,31),ph))/5;rays=rays*np.exp(-r*2.2)*np.clip(r*5,0,1)
    C=C+c1*(np.exp(-(r/.34)**2)*.20)[...,None]+(c1*.6+c2*.4)*(rays*.42)[...,None]+c2*(np.exp(-(r/.16)**2)*.08)[...,None]
    C=C*(.72+.56*n)[...,None]
    if sig:
        s=cv2.imread(D+f'sig/{id}.png',cv2.IMREAD_UNCHANGED);a=(s[...,3] if s.shape[2]==4 else s[...,0]).astype(np.float32)/255;k=int(H*.80*sig);a=cv2.resize(a,(k,k),interpolation=cv2.INTER_AREA);M=np.zeros((H,W),np.float32);x=int(W*cx-k/2);y=int(H*cy-k/2);a0,b0,a1,b1=max(0,x),max(0,y),min(W,x+k),min(H,y+k);M[b0:b1,a0:a1]=a[b0-y:b1-y,a0-x:a1-x];C=C+(c1*.75+.25)*(M*.20+blur(M,H/200)*.26+blur(M,H/40)*.20)[...,None]
    return C
def comp(id,tag,cfg,out,q=90,seed=1):
    f=cv2.imread(D+f'{id}/{tag}.png',cv2.IMREAD_UNCHANGED);f=cv2.cvtColor(f,cv2.COLOR_BGRA2RGBA).astype(np.float32)/255;H,W=f.shape[:2];c1,c2,kind=CI[id];c1,c2=hx(c1),hx(c2);rng=np.random.default_rng(seed*7+len(id));big=tag=='f'
    A=f[...,3];m=cv2.moments(A);cx=np.clip(m['m10']/max(m['m00'],1)/W,.35,.65);C=back(id,W,H,cfg,seed,1. if big else 1.15,cx if big else .5,.36 if big else .42,1. if big else 1.7)
    # vật bay phía sau
    for i in range(9 if big else 4):
        s=shape(kind,int(W*rng.uniform(.035,.085)),rng,c1,c2)
        if s is not None:paste(C,s,rng.uniform(0,W),rng.uniform(0,H*.95),.75,W*rng.uniform(.002,.006))
    C=C+c1*(blur(A,H/20)*.20+blur(A,H/80)*.20)[...,None]*(1-A[...,None])
    rgb=f[...,:3];rgb=np.where(rgb>.72,.72+(1-np.exp(-(rgb-.72)*2.2))*.24,rgb);
    # viền sáng mỏng ôm hình
    e=np.clip(A-cv2.erode(A,np.ones((3,3),np.uint8)),0,1);rgb=rgb+(c1*.6+.3)*(blur(e,.8)*.45)[...,None]
    C=C*(1-A[...,None])+rgb*A[...,None]
    # quầng sáng từ chỗ rực
    l=C.max(2);b=C*np.clip((l-.80)/.2,0,1)[...,None];C=C+blur(b,H/160)*.20+blur(b,H/50)*.20+blur(b,H/18)*.14
    # khói sáng dưới chân + tàn lửa phía trước
    Y,X=np.mgrid[0:H,0:W].astype(np.float32);n=noise(W,H,W*.5,seed+9)
    if big or tag=='4':fg=np.clip((Y/H-.80)/.24,0,1)**1.5*(.45+.9*n);C=C*(1-fg*.80)[...,None]+(c1*.24+.01)*(fg*.80)[...,None]
    sp=np.zeros((H,W,3),np.float32)
    for i in range(int((95 if big else 34))):
        x,y=rng.uniform(0,W),H*(1-rng.random()**1.4);r=(rng.random()**6*3.6+.55)*W/600;col=(c1 if rng.random()<.65 else c2);k=rng.uniform(.35,1.);cv2.circle(sp,(int(x*8),int(y*8)),int(r*8),tuple(float(z) for z in (col*.6+.4)*k),-1,cv2.LINE_AA,3)
    sp=blur(sp,W/900);C=C+sp*.95+blur(sp,W/150)*1.2+blur(sp,W/45)*.8
    for i in range(4 if big else 1):
        s=shape(kind,int(W*rng.uniform(.10,.17)),rng,c1,c2);x=rng.choice([rng.uniform(-.02,.13),rng.uniform(.87,1.02)])*W
        if s is not None:paste(C,s,x,rng.uniform(.05,.92)*H,.92,W*rng.uniform(.004,.010))
    # chỉnh màu cuối
    C=np.clip(C,0,4);C=C/(1+np.maximum(0,C-.82)*.55);l=(C*[.3,.59,.11]).sum(2,keepdims=True);C=l+(C-l)*1.10;C=np.clip(C,0,1);C=C*C*(3-2*C)*.30+C*.70;r=np.hypot((X/W-.5)*1.1,(Y/H-.48));C=C*(1-.50*np.clip((r-.36)/.42,0,1)**1.5)[...,None];C=np.clip(C+(C-blur(C.astype(np.float32),1.1))*.45,0,1);im=Image.fromarray((C*255+rng.random(C.shape)*.9).astype(np.uint8));im.save(out,quality=q,method=6);return im
if __name__=='__main__':
    P=json.load(open('/home/claude/forge/artcfg.json'))
    for id in sys.argv[1].split(','):
        for t in(sys.argv[2].split(',') if len(sys.argv)>2 else ['f','b','0','1','2','3','4']):comp(id,t,P[id],f'/home/claude/forge/artout/{id}-{t}.webp')
        print(id,'ok',flush=True)
