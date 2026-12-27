from common import *
SEX='M';LIGHT=('#fff4e2','#6fb8ff','#ffb060')
META=dict(c1='#6fb8ff',c2='#ffb060')
def build(b,D):
    f=Face(b,eyeh=.86,eyes=.95,browang=.30,smile=.25,low=1.13,browth=1.35);SK='#f0c8ae';Lv=levels(b);T=b.torso
    P,M=face_parts(f,D,skin=SK,iris='#2f8fe8',iris2='#a8e6ff',brow='#5a2e16',line='#1e0f0a',emit=.4,lips='#c8746a',blush=.22,contour=.5)
    mats(M,b,D,SK,main='#8fb2dc',mainr=.24,coat=.3,gold='#f2b84e',suit='#1d2c52',cloth='#1f4a9c',lining='#e8742a',cape='#f0f2f8',gem='#2aa8ff',glow='#58c8ff',boot='#3a2a24',glove='#3a2620',leather='#5a3620',scarf=dict(c='#f0761e',rough=.7,sheen=.2),white=dict(c='#eef1f8',rough=.6))
    P.append(vhair(b,f,D,('#3a1a0c','#a85a22','#ffcf80'),grow=1.03));M['hair']=hair_mat('hair',D+'/hair.png')
    P.append(under(b))
    P+=chest(b,ab=3,gemm='gem',gshape='hex',gsize=(.024,.024),pk='s',prot=.5)
    # khăn cam quấn cổ, đuôi khăn bay
    for i,(y,r,am) in enumerate(((Lv['neck']+.004,.022,.012),(Lv['neck']+.030,.016,.010))):
        g=lambda u,v,y=y,r=r,am=am,i=i:T(u*359.99,y+.030*(.5-v)*1.6-.022*np.cos(u*2*math.pi+.3*i),r+.018*np.sin(v*math.pi)+am*.35*np.sin(u*31+i+v*4)*np.sin(v*math.pi)+.012*np.cos(u*2*math.pi));P.append(plate(g,'scarf','scarf',tw=0,th=.004,nu=60,nv=10,sides='',out='y',w={'neck':.35,'chest':.65},tone=lambda u,v:.7+.35*np.sin(v*math.pi)))
    for s,L,sd in((1,.62,1),(-.2,.52,4)):
        F=fold(1.6,.010,sd);g=lambda u,v,s=s,L=L,F=F:np.stack([.03*s+(u-.5)*(.085+.06*v)+.10*s*v,Lv['neck']+.0-.10*v-L*.55*v**1.6,-.115-.03*np.sin(v*3)-L*.62*v+F(u,v)],-1);P.append(plate(g,'scarf','gold',tw=.006,ht=.0018,th=.003,nu=12,nv=26,sides='b',out=A(0,.5,-1),back=True,backmat='scarf',w='chest',sway=lambda u,v:v**1.2*1.3))
    P+=belt(b,'leather','gold',gemm='gem',size=(.026,.026),shape='hex',studs=14)
    for S in 'LR':
        k=1 if S=='L' else -1;q,Sh=pauldron(b,[dict(r=(.128,.102,.108),el0=.62,el1=1.06,az=74,pt=.10,flare=.04,nv=6),dict(r=(.124,.112,.118),el0=.38,el1=.84,az=82,pt=.12,flare=.05,nv=6),dict(r=(.118,.124,.130),el0=-.10,el1=.58,az=88,pt=.16,flare=.07,up=.016,nv=11,tw=.011,fil=baroque(.5,.52,.36,asp=2.1,kind='pal'),fr=.0024)],side=S,tilt=12);P+=q;P+=arm(b,S,claw=0,spk=0,gemm='gem' if S=='R' else None,fil=S=='R');P+=leg(b,S,kspike=.02,gemm='gem')
    # khiên ấn trên tay trái
    F=b.limbs['faL'];p=F(np.array([90.]),np.array([.42]),.040)[0];n=nrm(F(np.array([90.]),np.array([.42]),.1)[0]-F(np.array([90.]),np.array([.42]),0)[0]);Mx=np.stack([np.cross(-F.x,n),-F.x,n],1);W={'elL':1.}
    P+=[lathe([(0,-.010),(.100,-.010),(.118,-.002),(.112,.008),(.100,.010),(.094,.004),(.080,.012),(.062,.014),(.058,.008),(0,.010)][::1],'metal',48,o=p,M=Mx@rotx(math.pi/2),w=W,trimrows=(1,2,3,4))];P+=[star(.078,.034,5,.014,'gold',W,p+n*.012,Mx)];P+=gem(p+n*.020,n,-F.x,.020,.020,'gem','gold','hex',w=W)
    a=np.arange(6)/5*2*math.pi+math.pi/2;P.append(tube(np.stack([p+Mx@A(math.cos(q)*.088,math.sin(q)*.088,.013) for q in a]),.0022,'glow',raw_=True,k=5,w=W))
    y=Lv['hip']+.020
    for s_ in(1,-1):P+=tasset(b,s_*44,y+.028,L=.22,wd=18,off=.030);P+=tasset(b,s_*84,y+.026,L=.19,wd=18,off=.032,flare=.2)
    P+=panel(b,-24,24,y,.42,wid=1.0,tip=.10,flare=.10,nf=1.4,amp=.007,off=.024,seed=3,mat='cloth',lin='cloth',nu=16,fil=baroque(.5,.55,.13,asp=.42))
    for s_ in(1,-1):P+=panel(b,min(s_*62,s_*150),max(s_*62,s_*150),y,.46,wid=1.1,tip=.12,flare=.30,back=.05,nf=2.4,amp=.014,off=.020,seed=6,mat='cloth',lin='cloth',nu=22)
    cp,_=cape(b,y1=.42,tip=.10,n=3,shape='swallow',spread=1.25,flare=.42,mat='cape',lin='lining',amp=.020);P+=cp
    # kiếm ngắn đeo hông
    return P,M,{}
