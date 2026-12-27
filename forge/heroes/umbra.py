from common import *
SEX='M';LIGHT=('#e8f0ff','#20e8c8','#5a6aff');META=dict(c1='#20e8c8',c2='#5a7aff');BODY=dict(curl=60,shoulder=1.27,chestx=1.13,waistx=.96,armT=1.16)
def build(b,D):
    f=Face(b,eyeh=.66,browang=.62,low=1.16,tilt=.0075);SK='#dcc4b8';Lv=levels(b);T=b.torso;H=f.H
    def paint(col,x,y,z,ax,fr,mix,mul):
        k=smooth(.026,.012,abs(y-.060))*smooth(.092,.080,ax);col=mix(np.array([.05,.07,.10]),.78*k);k=smooth(.0022,.0008,abs(x-.046-(y-.05)*.12))*smooth(.012,.018,y)*smooth(.108,.098,y);return mix(np.array([.72,.42,.38]),.7*k)
    P,M=face_parts(f,D,skin=SK,iris='#10f0c8',iris2='#e0fff8',brow='#10141c',line='#05080c',emit=3.2,lips='#9a6a60',blush=0,contour=.6,fn=paint)
    mats(M,b,D,SK,main='#1f2b42',mainr=.30,coat=.5,gold='#7f93ad',goldr=.24,suit='#0e131e',cloth='#121a2a',lining='#0c4a48',cape='#0f1826',gem='#18ffd8',glow='#2effd5',boot='#0c111a',glove='#0c111a',leather='#1a2230',steel='#8ea4c0',edge='#cfeaff',scarf=dict(c='#0f6b66',rough=.7,sheen=.25),chain=dict(c='#5a6880',metal=1,rough=.3))
    M['hair']=hair_mat('hair',hair_tex(D+'/hair.png','#0a0e18','#1c2a40','#2ad8c0'));P.append(under(b,neck=-.10,cuts=[]))
    P+=chest(b,mat='metal',ab=4,gemm='gem',gshape='rhomb',gsize=(.014,.026),pk='s',fil=False)
    for s_ in(1,-1):
        for (a0,y0,a1,y1) in((10,Lv['sh']+.02,52,Lv['chest']+.02),(12,Lv['chest']+.03,60,Lv['chest']-.02),(16,Lv['chest']-.12,46,Lv['waist']+.04)):a=np.linspace(a0,a1,9);P.append(tube(T(a*s_,np.linspace(y0,y1,9),.0275 if y0>Lv['chest'] else .0165),.0022,'glow',raw_=True,k=5,w='body'))
    # ---- mặt nạ che nửa dưới + khăn
    g=facepatch(f,[(-.088,.052),(-.045,.024),(0,.036),(.045,.024),(.088,.052)],[(-.086,.0),(-.052,-.044),(0,-.074),(.052,-.044),(.086,.0)],off=.0055,sharp_t=(2,));P.append(plate(g,'metal','gold',tw=.0036,ht=.0016,th=.003,nu=34,nv=14,ku=(.5,),crease=[('u',.5,.004,.10)],out=('c',*(H+A(0,.02,0))),w='head',name='mask'))
    at=facefn(f)
    for s_ in(1,-1):
        for i in range(3):P.append(tube(at(np.linspace(.018,.050,6)*s_,np.linspace(-.006,.010,6)-.015*i,.0098),.0013,'glow',raw_=True,k=4,w='head'))
    hd,_=hood(b,f,'cape','lining','gold',r=(.112,.150,.134),y=.082,z=-.014,open_=54,tail=.13,peak=.030);P+=hd;m,_=mantle(b,L=.15,n=8,tip=.09,mat='cape',lin='lining',off=.028,flare=.03,shape='point',tw=.006,a0=42);P+=m
    h=Hair(b,f);P.append(h.cap(LINE['fem']));P+=bangs(h,f,[(k*a,k*x0,k*x1,y_,w) for k in(1,-1) for a,x0,x1,y_,w in((3,.004,.014,.078,.0105),(12,.020,.034,.066,.0125),(24,.038,.058,.044,.0135),(38,.058,.076,.010,.0130))],off=.009)
    for i,(y,r,am) in enumerate(((Lv['neck']+.006,.032,.014),(Lv['neck']+.036,.024,.012))):g=lambda u,v,y=y,r=r,am=am,i=i:T(u*359.99,y+.030*(.5-v)*1.6-.020*np.cos(u*2*math.pi+.4*i),r+.020*np.sin(v*math.pi)+am*.35*np.sin(u*29+i+v*4)*np.sin(v*math.pi)+.012*np.cos(u*2*math.pi));P.append(plate(g,'scarf','scarf',tw=0,th=.004,nu=60,nv=10,sides='',out='y',w={'neck':.35,'chest':.65},tone=lambda u,v:.6+.42*np.sin(v*math.pi)))
    for s,L,sd in((1.1,1.05,1),(-.9,.95,4)):
        F=fold(1.7,.014,sd);g=lambda u,v,s=s,L=L,F=F:np.stack([.05*s+(u-.5)*(.085*(1-.5*v**3)+.03*v)+.22*s*v+.04*np.sin(v*5+s),Lv['neck']+.01-.04*v-L*.22*v**1.8+.05*np.sin(v*4.4),-.12-.04*np.sin(v*3)-L*.86*v+F(u,v)],-1);P.append(plate(g,'scarf','glow',tw=.004,ht=.0012,th=.003,nu=12,nv=36,sides='lrb',out=A(0,.7,-1),back=True,backmat='lining',w='chest',sway=lambda u,v:v**1.2*1.9))
    P+=belt(b,'leather','gold',gemm='gem',size=(.020,.022),shape='rhomb',h=.036,studs=0)
    for S in 'LR':
        q,Sh=pauldron(b,[dict(r=(.126,.100,.106),el0=.56,el1=1.02,az=72,pt=.22,flare=.05,nv=6),dict(r=(.122,.112,.118),el0=.26,el1=.80,az=78,pt=.26,flare=.07,up=.012,nv=7),dict(r=(.116,.122,.128),el0=-.08,el1=.50,az=84,pt=.30,flare=.08,up=.028,nv=9,tw=.007)],side=S,tilt=12);P+=q;k=Sh.k;w={'chest':.45,'sh'+S:.55}
        for az,L in((-22,.17),(14,.13)):p=Sh(np.array([az*1.]),np.array([.32]),(.116,.122,.128))[0];d=nrm(Sh.X*.85+Sh.Y*.65-Sh.Z*.35);P.append(spike([p-d*.012,p+d*L*.5+Sh.Y*.010,p+d*L+Sh.Y*.035],.021,.0065,'metal',edge='steel',n=12,ref=nrm(np.cross(d,Sh.Z)*.2+Sh.Z),w=w))
        P.append(tube(Sh(np.linspace(-60,60,12),np.full(12,.44),(.116,.122,.128),.08)+Sh.X*.008+Sh.Y*.010,.0020,'glow',raw_=True,k=5,w=w))
        P+=arm(b,S,claw=.018,spk=3,sp=.07,smat='steel',gemm='gem',fil=False,flare=.008);F=b.limbs['fa'+S]
        for a in(66,114):P.append(tube(F(np.full(8,a*1.),np.linspace(.30,.90,8),.0165),.0020,'glow',raw_=True,k=5,w={'el'+S:1.}))
        P+=leg(b,S,mat='metal',fil=False,kspike=.04,heel=.014,point=.6,gemm='gem');N=b.limbs['sn'+S]
        for a in(-24,24):P.append(tube(N(np.full(8,a*1.),np.linspace(.18,.84,8),.0205),.0020,'glow',raw_=True,k=5,w={'kn'+S:1.}))
        Hh=b.limbs['th'+S]
        for t in(.26,.36):P.append(ringtube(Hh.ring(t,.007,n=28),.0060,'leather',5,ref=lambda c:c-c.mean(0),w={'th'+S:1.}))
        for i in range(3):q0=Hh(np.array([70.+22*i]),np.array([.20]),.016)[0];q1=Hh(np.array([70.+22*i]),np.array([.46]),.014)[0];P.append(spike([q0,(q0+q1)/2,q1],.010,.005,'steel',edge='edge',n=8,ref=q0-(Hh.a+Hh.d*.2),prof=lambda t:np.interp(t,[0,.1,.6,1],[.5,.9,1.,0]),w={'th'+S:1.}))
    # dây xích chéo + tà áo rách
    C=T(np.linspace(58,-60,26),np.linspace(Lv['sh']+.02,Lv['hip']+.05,26),.036)
    for i in range(25):d=C[i+1]-C[i];Mx=align(d,C[i]*[1,0,1]);P.append(ring3(.0105,.0026,'chain',12,o=(C[i]+C[i+1])/2,M=Mx@(np.eye(3) if i%2 else roty(math.pi/2))@np.diag([.72,1.2,1.]),w='body'))
    y=Lv['hip']+.012;P+=panel(b,-17,17,y,.44,wid=1.,tip=.16,flare=.10,nf=1.1,amp=.007,seed=3,off=.026,nu=14,mat='cloth',lin='lining',tw=.005)
    for s_ in(1,-1):
        P+=panel(b,min(s_*34,s_*82),max(s_*34,s_*82),y,.50,wid=.95,tip=.20,flare=.22,nf=1.5,amp=.010,seed=5,off=.022,nu=16,mat='cloth',lin='lining',tw=.005);P+=panel(b,min(s_*92,s_*134),max(s_*92,s_*134),y,.34,wid=.95,tip=.26,flare=.32,back=.10,nf=1.5,amp=.012,seed=7,off=.020,nu=16,mat='cape',lin='lining',tw=.005);P+=panel(b,min(180+s_*3,180+s_*42),max(180+s_*3,180+s_*42),y,.22,wid=.95,tip=.26,flare=.34,back=.18,nf=1.5,amp=.013,seed=9+s_,off=.020,nu=16,mat='cape',lin='lining',tw=.005);P+=tasset(b,s_*58,y+.036,L=.20,wd=15,off=.032,fil=False,tw=.006)
    a=dagger(.46,hook=.09);q=[p.copy() for p in dagger(.46,hook=.09)]
    for p in q:p.w='@weapon2'
    P+=a+q;return P,M,dict(weapon=wnode('R',False),weapon2=wnode('L',False))
def eye3b(H,at):return []
