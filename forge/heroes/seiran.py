from common import *
SEX='M';LIGHT=('#f6fff8','#3fe8dc','#a8d8ff');META=dict(c1='#3fe8dc',c2='#d8fff4');BODY=dict(curlR=62,shoulder=1.28,chestx=1.14)
def build(b,D):
    f=Face(b,eyeh=.72,browang=.38,low=1.16,tilt=.0055);SK='#ecc9b2';Lv=levels(b);T=b.torso;H=f.H
    P,M=face_parts(f,D,skin=SK,iris='#1fb8a8',iris2='#c8fff0',brow='#0e2a2e',line='#0c1416',emit=.8,lips='#b87468',blush=.06,contour=.58)
    mats(M,b,D,SK,main='#128a86',mainr=.28,coat=.5,gold='#e2b85a',suit='#e9efe9',cloth='#0d5f62',lining='#0a3a40',cape='#1aa79c',gem='#4dffe8',glow='#7afff0',boot='#142a2e',glove='#12262a',leather='#4a3320',white=dict(c='#f2f5f0',rough=.62),straw=dict(c='#d9b568',rough=.75,bump=.5,bscale=260),strawd=dict(c='#a87c34',rough=.7),scarf=dict(c='#17b3a4',rough=.7,sheen=.2),red=dict(c='#c8303a',rough=.5))
    h=Hair(b,f);L_=LINE['fem'];M['hair']=hair_mat('hair',hair_tex(D+'/hair.png','#0c2a30','#176a70','#7af0de',streak=.24));P.append(nothigh(under(b,extra=lambda y,x,z,k:'cloth' if k[:2] in('th','kn') or k=='hips' else None),b))
    # ---- áo võ trắng chéo vạt
    for sd,o in((1,.010),(-1,.0165)):
        g=T.patch([(sd*-6,Lv['neck']-.01),(sd*30,Lv['sh']+.045),(sd*62,Lv['sh']-.0),(sd*110,Lv['sh']-.0),(sd*181,Lv['neck']+.0)],[(sd*-46,Lv['waist']-.03),(sd*20,Lv['waist']-.03),(sd*62,Lv['waist']-.03),(sd*110,Lv['waist']-.03),(sd*181,Lv['waist']-.03)],off=o);P.append(plate(g,'white','cape',tw=.013,ht=.0022,th=.003,nu=34,nv=18,sides='tl' if sd>0 else 'tl',out='y',w='body',name='pec'))
    # giáp ngực lệch vai trái
    g=T.patch([(6,Lv['sh']+.02),(34,Lv['sh']+.035),(62,Lv['sh']-.01)],[(10,Lv['chest']-.07),(44,Lv['chest']-.095),(86,Lv['chest']-.03)],off=.026,sharp_b=(1,));P.append(plate(g,'metal','gold',tw=.008,nu=18,nv=12,out='y',w='body',bulge=.004));P+=filig(g,baroque(.48,.50,.42,asp=1.2,kind='s',rot=.5),r=.0024,h=.0125,out='y',w='body')
    X=lambda a0,y0,a1,y1,o=.030:T(np.linspace(a0,a1,16),np.linspace(y0,y1,16),o)
    for a0,y0,a1,y1 in((62,Lv['sh']+.03,-44,Lv['waist']+.02),(-62,Lv['sh']+.03,-190,Lv['waist']+.02)):C=X(a0,y0,a1,y1,.027);P.append(sweep(C,np.full(16,1.),np.array([[.016,0],[.014,.004],[-.014,.004],[-.016,0]]),'leather',ref=lambda c:c*[1,0,1],w='body'))
    # khăn choàng
    for i,(y,r,am) in enumerate(((Lv['neck']+.002,.026,.014),(Lv['neck']+.032,.020,.012))):g=lambda u,v,y=y,r=r,am=am,i=i:T(u*359.99,y+.034*(.5-v)*1.6-.024*np.cos(u*2*math.pi+.4*i),r+.020*np.sin(v*math.pi)+am*.35*np.sin(u*29+i+v*4)*np.sin(v*math.pi)+.014*np.cos(u*2*math.pi));P.append(plate(g,'scarf','scarf',tw=0,th=.004,nu=60,nv=10,sides='',out='y',w={'neck':.35,'chest':.65},tone=lambda u,v:.65+.4*np.sin(v*math.pi)))
    for s,L,sd in((.8,.95,1),(-.2,.78,4)):
        F=fold(1.6,.014,sd);g=lambda u,v,s=s,L=L,F=F:np.stack([.03*s+(u-.5)*(.095+.07*v)+.20*s*v+.03*np.sin(v*5),Lv['neck']+.01-.06*v-L*.38*v**1.8+.04*np.sin(v*4),-.115-.04*np.sin(v*3)-L*.78*v+F(u,v)],-1);P.append(plate(g,'scarf','gold',tw=.006,ht=.0018,th=.003,nu=12,nv=34,sides='b',out=A(0,.6,-1),back=True,backmat='cape',w='chest',sway=lambda u,v:v**1.2*1.7))
    P+=belt(b,'cape','gold',gemm=None,h=.075,y=Lv['waist']-.045,off=.016);P.append(ringtube(T(np.linspace(0,360,48)[:-1],np.full(47,Lv['waist']-.045),.027),.0055,'red',7,w='body'));c=T(np.array([0.]),np.array([Lv['waist']-.045]),.032)[0]
    for s_ in(1,-1):P.append(tube([c,c+A(s_*.030,.012,.012),c+A(s_*.038,-.006,.010),c],.0048,'red',n=12,k=6,w='body'));P.append(tube([c,c+A(s_*.012,-.06,.014),c+A(s_*.022,-.13,.018),c+A(s_*.018,-.20,.02)],.0045,'red',n=10,k=6,w='body'))
    # ---- hakama xoè nếp
    y=Lv['waist']-.075
    for a0,a1,sd in((-2,62,1),(58,122,2),(118,182,3)):
        for s_ in(1,-1):
            lo,hi=min(s_*a0,s_*a1),max(s_*a0,s_*a1);P+=panel(b,lo,hi,y,.13,wid=1.12,tip=.04,flare=.26,back=.03 if abs(a0)>50 else 0,nf=3.2,amp=.013,seed=sd,off=.014,nu=36,nv=30,full=1.66,lam=.088,mat='cloth',lin='lining',shape='flat',tw=.010,trim='gold')
    P+=panel(b,-16,16,y+.01,.52,wid=.95,tip=.14,flare=.235,nf=1,amp=.004,seed=3,off=.044,nu=14,mat='white',lin='white',fil=baroque(.5,.55,.22,asp=.40,kind='wave') if 0 else baroque(.5,.55,.16,asp=.42))
    for S in 'LR':
        k=1 if S=='L' else -1
        if S=='L':
            q,Sh=pauldron(b,[dict(r=(.136,.104,.112),el0=.66,el1=1.12,az=74,pt=.08,flare=.04,nv=5,crease=[]),dict(r=(.134,.116,.122),el0=.46,el1=.92,az=80,pt=.08,flare=.05,nv=5,crease=[]),dict(r=(.130,.126,.132),el0=.24,el1=.70,az=84,pt=.08,flare=.05,nv=5,crease=[]),dict(r=(.122,.134,.140),el0=-.10,el1=.48,az=88,pt=.10,flare=.05,up=.012,nv=9,tw=.010,fil=baroque(.5,.52,.34,asp=2.1),fr=.0024)],side=S,tilt=12);P+=q
        else:
            q,Sh=pauldron(b,[dict(r=(.112,.104,.110),el0=.25,el1=.78,az=80,pt=.08,flare=.04,nv=6,mat='leather2'),dict(r=(.106,.114,.120),el0=-.05,el1=.48,az=84,pt=.08,flare=.03,nv=7,mat='leather2')],side=S,tilt=12);P+=q
        P+=arm(b,S,claw=0,spk=0,gemm='gem' if S=='L' else None,fil=True,rere=False,flare=.010);P+=cuffs(b,S,'ua',((.86,.10),),'white','cape',.014)
        ft,_=foot(b,S,heel=.012,mat='white',sole='strawd',point=.2);P+=ft;N=b.limbs['sn'+S];P.append(plate(N.patch([(0,.30),(180,.30),(359.9,.30)],[(0,.98),(180,.98),(359.9,.98)],off=.006),'white','white',tw=0,nu=24,nv=10,out=limb_out(N),w={'kn'+S:1.}));P+=cuffs(b,S,'sn',((.62,.05),(.74,.05),(.86,.05)),'cape','cape',.009)
    M['leather2']=pmat('leather2','#2a4a4c',0,.4,bump=.2,bscale=300)
    # ---- tóc đuôi ngựa dài dưới nón
    P.append(h.cap(L_));tie=H+A(0,.115,-.118);r=h.rg;HH=[]
    for i in range(26):
        az=(i-12.5)/12.5*150;yl=L_(abs(az));best=None
        for el in np.arange(-34,80,2):
            p,d=h.scalp(az,el)
            if p[1]-h.H[1]>yl+.003:best=(p,d);break
        if best is None:continue
        p,d=best;q1,_=h.scalp(az*1.05,min(70,el+22),.010);HH+=h.clump(cr([p-d*.003,q1 if abs(az)<120 else (p+tie)/2+d*.02,tie+(q1-tie)*.25,tie],14),.018,1,sway=False)
    for i in range(24):
        x=r.uniform(-1,1);L=r.uniform(.70,1.0);C=cr([tie+A(x*.008,.0,.0),tie+A(x*.020,.030,-.050),tie+A(x*.040+.02,-.06,-.12),tie+A(x*.060+.06,-L*.42,-.135-.03*r.random()),tie+A(x*.070+.10,-L*.75,-.12-.05*r.random()),tie+A(x*.050+.15,-L,-.16-.05*r.random())],30);HH+=h.clump(C,.021,2)
    P.append(ringtube(np.stack([tie[0]+np.cos(np.linspace(0,2*math.pi,20)[:-1])*.022,tie[1]+.004+0*np.linspace(0,1,19),tie[2]-.012+np.sin(np.linspace(0,2*math.pi,20)[:-1])*.022],1),.007,'gold',7,w='head'));P+=HH
    P+=bangs(h,f,[(k*a,k*x0,k*x1,y_,w) for k in(1,-1) for a,x0,x1,y_,w in((6,.008,.016,.086,.011),(16,.028,.044,.070,.013),(28,.046,.070,.040,.014),(42,.066,.088,-.0,.014),(54,.080,.090,-.045,.012))])
    # ---- nón lá
    o=H+A(0,.158,-.004);Mh=Rm(-5,0,5);n=64;P+=[lathe([(.262,-.030),(.258,-.022),(.150,.036),(.060,.082),(.012,.108),(.0,.112)],'straw',n,o=o,M=Mh,w='head'),lathe([(.0,.095),(.056,.070),(.148,.026),(.256,-.029)],'strawd',n,o=o,M=Mh,w='head')]
    q=P[-1];nn=np.cross(q.v[q.t[:,1]]-q.v[q.t[:,0]],q.v[q.t[:,2]]-q.v[q.t[:,0]]);q.t=q.t if (nn@(Mh@A(0,-1,0))).sum()>0 else q.t[:,::-1]
    for rr,yy in((.262,-.029),(.205,.004),(.150,.036),(.104,.060),(.058,.083)):P.append(ring3(rr,.0036 if rr>.25 else .0022,'strawd' if rr<.25 else 'gold',n,o=o+Mh@A(0,yy,0),M=Mh@rotx(math.pi/2),w='head'))
    for i in range(18):a=i/18*2*math.pi;d=A(math.sin(a),0,math.cos(a));P.append(tube([o+Mh@(d*.012+A(0,.110,0)),o+Mh@(d*.150+A(0,.038,0)),o+Mh@(d*.260+A(0,-.026,0))],.0016,'strawd',n=6,k=4,w='head'))
    P.append(lathe([(0,.100),(.020,.104),(.022,.114),(.010,.126),(0,.130)],'gold',18,o=o,M=Mh,w='head'))
    for s_ in(1,-1):P.append(tube([o+Mh@A(s_*.098,.045,.0),H+A(s_*.100,.02,.035),H+A(s_*.045,-.062,.060),H+A(0,-.072,.066)],.0028,'red',n=14,k=5,w='head'))
    # ---- kiếm gió
    P+=sword(.98,.034,'kat',trim='gold',g=.26,curve=.11,handle='cape',pom=None);W='@weapon';t=np.linspace(0,1,16);P.append(tube(np.stack([0*t,.14+.92*t,-.11*(t*.94)**2-.0035],1),.0022,'glow',raw_=True,k=5,w=W))
    # vỏ kiếm bên hông
    p=T(np.array([78.]),np.array([Lv['waist']-.05]),.035)[0];d=nrm(A(.12,-.42,-1.));P.append(tube([p-d*.16,p+d*.30,p+d*.78+A(0,.05,0)],.017,'metal',n=14,k=10,flat=.62,w='hips'));P+=[ring3(.021,.004,'gold',20,o=p-d*.16,M=align(d)@rotx(math.pi/2),w='hips'),ring3(.0195,.0035,'gold',20,o=p+d*.05,M=align(d)@rotx(math.pi/2),w='hips')]
    return P,M,dict(weapon=wnode('R',False))
