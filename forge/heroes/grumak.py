from common import *
SEX='M';LIGHT=('#fff8e8','#3fffa0','#8fd0ff');META=dict(c1='#3fffa0',c2='#c8e8a0',S=1.0)
BODY=dict(uni=1.16,shoulder=2.05,armL=1.16,legL=.90,chestx=1.5,hipx=1.55,legT=1.6,armT=1.7,neckL=.55,head=1.0,legA=5)
ICO={}
def ico(n):
    if n in ICO:return ICO[n]
    p=(1+5**.5)/2;V=nrm(np.array([(-1,p,0),(1,p,0),(-1,-p,0),(1,-p,0),(0,-1,p),(0,1,p),(0,-1,-p),(0,1,-p),(p,0,-1),(p,0,1),(-p,0,-1),(-p,0,1)],float));F=np.array([(0,11,5),(0,5,1),(0,1,7),(0,7,10),(0,10,11),(1,5,9),(5,11,4),(11,10,2),(10,7,6),(7,1,8),(3,9,4),(3,4,2),(3,2,6),(3,6,8),(3,8,9),(4,9,5),(2,4,11),(6,2,10),(8,6,7),(9,8,1)])
    for _ in range(n):
        E={};L=list(V)
        def m(a,b):
            k=(min(a,b),max(a,b))
            if k not in E:E[k]=len(L);L.append(nrm(V[a]+V[b]))
            return E[k]
        G=[]
        for a,b,c in F:x,y,z=m(a,b),m(b,c),m(c,a);G+=[(a,x,z),(b,y,x),(c,z,y),(x,y,z)]
        V=np.array(L);F=np.array(G)
    nb=[set() for _ in V]
    for a,b,c in F:nb[a]|={b,c};nb[b]|={a,c};nb[c]|={a,b}
    ICO[n]=(V,F,nb);return ICO[n]
def rock(c,r,W,seed=0,n=16,cut=(.70,.94),M=None,mat='rock',sub=None,rough=.012,box=0.,moss=.0):
    sub=sub if sub is not None else (4 if LOD_()>=1 else 3);V,F,nb=ico(sub);rg=np.random.default_rng(seed);v=V.copy()
    if box:v=np.sign(v)*abs(v)**(1-box*.55);v=v/np.maximum(np.linalg.norm(v,axis=1,keepdims=True),1e-6)**.0;v*=.86
    P=nrm(rg.normal(size=(n,3)))
    for q in P:
        d=rg.uniform(*cut);x=v@q;o=np.maximum(0,x-d);v=v-q*(o*.97)[:,None]
    f=sum(np.sin(v@(rg.normal(size=3)*k)+rg.uniform(0,6))*a for k,a in((3.,1.),(7.,.5),(13.,.35)));v=v*(1+rough*f)[:,None];m_=np.array([v[list(s)].mean(0) for s in nb]);cur=((v-m_)*nrm(v)).sum(1);cur=cur/np.std(cur);tn=np.clip(.92+.16*np.clip(cur,-2,2.4),.6,1.42)*(1+.10*np.sin(v@(rg.normal(size=3)*2.)+seed));r=np.asarray(r,float)*np.ones(3);p=v*r
    if M is not None:p=p@np.asarray(M).T
    fn=np.cross(p[F[:,1]]-p[F[:,0]],p[F[:,2]]-p[F[:,0]]);F=F if (fn*p[F].mean(1)).sum()>0 else F[:,::-1];ms=np.full(len(F),mat,object)
    if moss:nn=nrm(np.cross(p[F[:,1]]-p[F[:,0]],p[F[:,2]]-p[F[:,0]]));w=p[F].mean(1)+c;g=np.sin(w[:,0]*31+seed)+np.sin(w[:,2]*27+1.3*seed)+np.sin(w[:,1]*23);ms[nn[:,1]>1.02-moss*.55-.09*g]='moss'
    q=Part(p+np.asarray(c),F,ms,None,W,0,tn,'rock');return q
def crystal(p,d,L,w,W,mat='crystal',seed=0):
    d=nrm(np.asarray(d,float));e=nrm(np.cross(d,A(.3,.2,1)));return spike([p-d*L*.18,p+d*L*.62,p+d*L],w,w*.88,mat,n=5,ref=e,prof=lambda t:np.interp(t,[0,.70,1],[.78,1,0]),w=W)
def build(b,D):
    J=b.j;Lv=levels(b);H=J['head'];P=[];M={}
    os.makedirs(D,exist_ok=True);mats(M,b,D,'#888888',main='#8a93a0',gold='#e0b04a',gem='#4dffa0',glow='#5affb0',suit='#3a4048',rock=dict(c='#7d8592',rough=.82,noise=.12,bump=1.1,bscale=55),rockd=dict(c='#5a6270',rough=.85,noise=.1,bump=1.1,bscale=60),moss=dict(c='#5f9a34',rough=.95,bump=1.6,bscale=240,sheen=.5),crystal=dict(c='#4dffb0',rough=.06,emit=.9,ec='#20ff90',coat=1),grass=dict(c='#7cc244',rough=.8),bronze=dict(c='#c08a3c',metal=1,rough=.32,noise=.12))
    ch=J['chest'];hp=J['hips'];cy=ch[1]+.06
    # thân
    P+=[rock(A(0,cy+.045,-.035),(.335,.215,.215),'chest',1,20,moss=.55),rock(A(0,cy-.17,-.01),(.225,.145,.165),{'chest':.5,'spine':.5},2,16),rock(A(0,hp[1]+.115,.0),(.225,.125,.175),'spine',3,16),rock(A(0,hp[1]-.02,-.005),(.270,.135,.195),'hips',4,18,moss=.2)]
    for s in(1,-1):P+=[rock(A(s*.150,cy+.020,.125),(.165,.130,.095),'chest',5+s,16,M=Rm(-8,s*16,s*-6)),rock(A(s*.085,cy-.140,.110),(.080,.058,.060),{'chest':.4,'spine':.6},8+s,12),rock(A(s*.078,cy-.245,.105),(.072,.052,.055),'spine',11+s,12),rock(A(s*.200,cy-.150,.03),(.090,.120,.110),{'chest':.5,'spine':.5},14+s,14),rock(A(s*.18,cy+.215,-.055),(.165,.100,.130),'chest',17+s,14,moss=.95),rock(A(s*.13,hp[1]-.045,.115),(.105,.085,.070),'hips',20+s,14)]
    P+=[rock(A(0,cy+.10,-.20),(.21,.19,.12),'chest',30,16,moss=.6),rock(A(0,cy-.12,-.155),(.15,.13,.10),'spine',31,14)]
    # đầu: trán nhô, hàm vuông
    h=H+A(0,.030,.075);P+=[rock(h+A(0,.050,-.020),(.112,.098,.115),'head',40,18,box=.30,moss=.6),rock(h+A(0,-.066,.026),(.092,.056,.088),'head',41,18,box=.45)]
    def slab(pts,mat='rock',w='head',tn=1.):
        """phiến đá phẳng: đa giác 8 đỉnh trước-sau, vát cạnh"""
        V=np.array(pts,float);c=V.mean(0);F=np.array([(0,1,2),(0,2,3),(4,6,5),(4,7,6),(0,4,5),(0,5,1),(1,5,6),(1,6,2),(2,6,7),(2,7,3),(3,7,4),(3,4,0)]);n=np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]]);F[(n*(V[F].mean(1)-c)).sum(1)<0]=F[(n*(V[F].mean(1)-c)).sum(1)<0][:,::-1]
        for _ in range(2 if LOD_()<1 else 3):
            E={};L=list(V)
            def m(a,b):
                k=(min(a,b),max(a,b))
                if k not in E:E[k]=len(L);L.append((V[a]+V[b])/2)
                return E[k]
            G=[]
            for a_,b_,c_ in F:x,y,z=m(a_,b_),m(b_,c_),m(c_,a_);G+=[(a_,x,z),(b_,y,x),(c_,z,y),(x,y,z)]
            V=np.array(L);F=np.array(G)
        nb=[set() for _ in V]
        for a_,b_,c_ in F:nb[a_]|={b_,c_};nb[b_]|={a_,c_};nb[c_]|={a_,b_}
        for _ in range(1):V=V*.62+np.array([V[list(q)].mean(0) for q in nb])*.38
        g=np.random.default_rng(int(abs(c[0])*9999)+7);V=V+.0016*np.sin(V@g.normal(size=(3,3))*160.);return Part(V,F,np.full(len(F),mat,object),None,w,0,np.full(len(V),tn),'rock')
    for s in(1,-1):
        X=lambda *p:h+A(s*p[0],p[1],p[2])
        # gờ mày chữ V
        P.append(slab([X(-.004,.032,.128),X(.074,.074,.092),X(.082,.098,.070),X(-.004,.070,.112),X(-.004,.026,.070),X(.078,.066,.030),X(.086,.100,.020),X(-.004,.080,.050)]))
        # gò má vát xuống hàm
        P.append(slab([X(.022,-.004,.116),X(.078,.026,.086),X(.086,-.042,.064),X(.040,-.060,.100),X(.020,-.006,.060),X(.088,.030,.030),X(.094,-.050,.016),X(.040,-.064,.050)],tn=.96))
        # khe mắt phát sáng
        P.append(slab([X(.018,.012,.112),X(.066,.040,.094),X(.068,.054,.086),X(.018,.030,.108),X(.018,.012,.085),X(.066,.040,.066),X(.068,.054,.060),X(.018,.030,.080)],'glow'))
        # ngà đá mọc từ hàm dưới
        P.append(spike([h+A(s*.046,-.092,.092),h+A(s*.058,-.060,.118),h+A(s*.066,-.018,.128)],.017,.016,'rockd',n=14,ref=A(0,0,1),prof=lambda t:np.interp(t,[0,.35,1],[1.,.9,.0]),w='head'));P.append(ring3(.0150,.0030,'gold',16,o=h+A(s*.0555,-.066,.114),M=align(A(s*.25,.85,.45))@rotx(math.pi/2),w='head'))
        P.append(spike([h+A(s*.080,.080,-.01),h+A(s*.155,.120,-.01),h+A(s*.200,.205,.015),h+A(s*.178,.300,.065)],.038,.034,'rockd',n=16,ref=A(0,0,1),prof=lambda t:np.interp(t,[0,.3,1],[1.05,.9,.0]),w='head'))
        for t in(.25,.45):P.append(ring3(.038*(1-t*.5),.0045,'gold',16,o=np.array([h[0]+s*(.080+.215*t),h[1]+.080+.16*t,h[2]-.01]),M=align(A(s*.8,.6,.05))@rotx(math.pi/2),w='head'))
    X=lambda *p:h+A(*p)
    # sống mũi và cằm vuông
    P.append(slab([X(-.016,-.030,.132),X(.016,-.030,.132),X(.012,.050,.124),X(-.012,.050,.124),X(-.024,-.030,.090),X(.024,-.030,.090),X(.020,.056,.080),X(-.020,.056,.080)],tn=1.04))
    P.append(slab([X(-.046,-.118,.104),X(.046,-.118,.104),X(.058,-.066,.112),X(-.058,-.066,.112),X(-.056,-.122,.030),X(.056,-.122,.030),X(.074,-.066,.030),X(-.074,-.066,.030)],tn=.98))
    # cổ ngữ trên trán
    P.append(tube([X(0,.118,.082),X(0,.092,.100),X(0,.076,.112)],.0042,'glow',n=6,k=5,w='head'))
    for s in(1,-1):P.append(tube([X(s*.018,.112,.086),X(s*.012,.096,.098),X(s*.018,.084,.106)],.0032,'glow',n=6,k=5,w='head'))
    for S in 'LR':
        k=1 if S=='L' else -1;sh,el,ha=J['sh'+S],J['el'+S],J['ha'+S];w={'chest':.45,'sh'+S:.55};u=nrm(el-sh);f=nrm(ha-el);Mu=align(-u);Mf=align(-f)
        o=sh+A(k*.055,.045,0);P+=[rock(o,(.190,.175,.180),w,50+k,18,moss=.95),rock(o+A(k*.060,-.10,.01),(.135,.085,.140),w,53+k,14,M=Rm(0,0,k*-28)),rock(o+A(k*-.02,.115,-.01),(.115,.080,.120),w,56+k,12,moss=1.1)]
        r=np.random.default_rng(9)
        for (dx,dy,dz,L,wd) in((.30,1.,-.05,.30,.046),(.75,.8,.25,.20,.034),(.15,.9,-.55,.23,.036),(.95,.45,-.25,.17,.030),(.55,.95,.55,.15,.026)):d=nrm(A(k*dx,dy,dz));P.append(crystal(o+d*.145,d,L,wd,w))
        P+=[rock(sh+(el-sh)*.52,(.108,.155,.112),{'sh'+S:1.},60+k,16,M=Mu),rock(el,(.092,.092,.096),{'sh'+S:.5,'el'+S:.5},63+k,12,mat='rockd')]
        c=el+(ha-el)*.52;P+=[rock(c,(.142,.190,.146),{'el'+S:1.},66+k,20,M=Mf,moss=.25),rock(el+(ha-el)*.98,(.108,.060,.112),{'el'+S:.6,'ha'+S:.4},69+k,12,mat='rockd',M=Mf)]
        for q,rr in((.30,.150),(.78,.142)):
            c=el+(ha-el)*q;P.append(xf(plate(lambda uu,vv,rr=rr:np.stack([np.sin(uu*2*math.pi)*rr,.050*(.5-vv),np.cos(uu*2*math.pi)*rr],-1),'bronze','gold',tw=.009,ht=.005,th=.010,nu=40,nv=3,sides='tb',out='y',back=True,backmat='dark',w={'el'+S:1.}),Mf,c))
            for i in range(8):a=i/8*2*math.pi;d=Mf@A(math.sin(a),0,math.cos(a));P.append(tube([c+d*(rr+.012)+Mf@A(0,.012,0),c+d*(rr+.012)+Mf@A(math.cos(a)*.010,-.0,-math.sin(a)*.010),c+d*(rr+.012)+Mf@A(0,-.012,0)],.0036,'glow',n=5,k=4,w={'el'+S:1.}))
        # nắm đấm
        hb=ha+f*.095;x=nrm(np.cross(f,A(0,0,1)))*k;wH='ha'+S;P.append(rock(hb,(.088,.090,.108),wH,72+k,16,box=.35,M=Mf))
        for i in range(4):zz=(1.5-i)*.052;P+=[rock(hb+f*.075+A(0,0,zz)+x*.018,(.040,.036,.028),wH,80+i,10,box=.45,M=Mf),rock(hb+f*.060+A(0,0,zz)-x*.052,(.036,.044,.027),wH,85+i,10,box=.45,M=Mf)]
        P.append(rock(hb+f*.01+A(0,0,.110)-x*.035,(.034,.052,.032),wH,90,10,box=.4,M=Mf@Rm(-30)))
        # chân
        th,kn,fo=J['th'+S],J['kn'+S],J['fo'+S];t=nrm(kn-th);g=nrm(fo-kn);Mt=align(-t);Mg=align(-g);P+=[rock(th+(kn-th)*.46,(.132,.205,.138),{'th'+S:1.},100+k,18,M=Mt),rock(kn+A(0,.0,.035),(.092,.090,.085),{'kn'+S:.6,'th'+S:.4},103+k,14,mat='rockd'),rock(kn+(fo-kn)*.48,(.138,.215,.142),{'kn'+S:1.},106+k,20,M=Mg,moss=.2),rock(fo+A(0,.015,.012),(.140,.135,.150),'fo'+S,109+k,14,mat='rockd'),rock(fo+A(k*.004,-.078,.115),(.130,.058,.135),'fo'+S,112+k,16,box=.3,moss=.3)]
        for i in range(3):P.append(rock(fo+A((i-1)*.080,-.092,.215),(.043,.040,.060),'fo'+S,115+i,10,box=.35))
    # ---- lõi ngọc + rãnh cổ ngữ phát sáng chạm vào đá
    V=np.vstack([p.v for p in P if p.name=='rock']);o_=0;T_=[]
    for p in P:
        if p.name=='rock':T_.append(p.t+o_);o_+=len(p.v)
    tr=bvh(V,np.vstack(T_))
    def pj(C,off=.003):
        out=[]
        for x,y in C:
            q=tr.ray_cast(Vector((x,y,1.)),Vector((0,0,-1.)),2.);out.append(A(x,y,(q[0].z if q[0] is not None else 0)+off))
        return np.array(out)
    c=pj([(0,cy+.055)],.0)[0]+A(0,0,-.012);P+=[lathe([(0,-.03),(.082,-.028),(.092,-.010),(.086,.010),(.072,.016),(.066,.004),(0,.0)],'bronze',40,o=c,M=rotx(math.pi/2),w='chest',trimrows=(2,3))];P+=gem(c+A(0,0,.004),A(0,0,1),A(0,1,0),.050,.060,'gem','gold','hex',dep=.7,w='chest')
    for i in range(8):a=i/8*2*math.pi;d=A(math.cos(a),math.sin(a),0);P.append(spike([c+d*.078+A(0,0,.014),c+d*.100+A(0,0,.018),c+d*(.135 if i%2==0 else .118)],.014,.010,'gold',n=6,ref=A(0,0,1),w='chest'))
    for s in(1,-1):
        for cc in(motif('s'),):
            for q in cc:pts=q*.085*[s,1]+[s*.185,cy+.035];pts=pts[::2];X=pj(pts,.0025);P.append(tube(X,.0048,'glow',raw_=True,k=5,taper=lambda t:np.interp(t,[0,.3,1],[.5,1,.4]),w='chest'))
        for q in([(s*.10,cy-.02),(s*.07,cy-.10),(s*.11,cy-.16),(s*.06,cy-.25)],):P.append(tube(pj(cr(np.column_stack([np.array(q),[0]*4]),12)[:,:2],.0025),.0045,'glow',raw_=True,k=5,w={'chest':.5,'spine':.5}))
        P.append(tube(pj(np.stack([s*np.linspace(.075,.135,8),J['thL'][1]-np.linspace(.10,.32,8)+.012*np.sin(np.linspace(0,9,8))],1),.003),.0045,'glow',raw_=True,k=5,w={'th'+('L' if s>0 else 'R'):1.}))
    # ---- cỏ rêu mọc trên vai lưng
    r=np.random.default_rng(5);mk=[p for p in P if p.name=='rock' and (p.m=='moss').sum()>6]
    for p in mk:
        ti=np.flatnonzero(p.m=='moss');A_=np.linalg.norm(np.cross(p.v[p.t[ti,1]]-p.v[p.t[ti,0]],p.v[p.t[ti,2]]-p.v[p.t[ti,0]]),axis=1);n=int(min(34,A_.sum()/2*900))
        for i in r.choice(ti,size=n,p=A_/A_.sum()):
            c0=p.v[p.t[i]].mean(0);nn=nrm(np.cross(p.v[p.t[i,1]]-p.v[p.t[i,0]],p.v[p.t[i,2]]-p.v[p.t[i,0]]));d=nrm(nn+A(*r.uniform(-.5,.5,3))+A(0,.5,0));L=r.uniform(.025,.060);P.append(spike([c0-nn*.004,c0+d*L*.55,c0+d*L+A(r.uniform(-.012,.012),-.006,r.uniform(-.012,.012))],.0055,.002,'grass',n=5,ref=nrm(np.cross(d,A(.3,.1,1))),w=p.w,sway=0))
    # khố vải rách + đai đồng
    y=hp[1]+.03;P.append(plate(lambda u,v:np.stack([np.sin(u*2*math.pi)*(.232),y+.075*(.5-v),np.cos(u*2*math.pi)*.170],-1),'bronze','gold',tw=.010,ht=.005,th=.012,nu=48,nv=3,sides='tb',out='y',w='hips'));P+=gem(A(0,y,.192),A(0,0,1),A(0,1,0),.030,.030,'gem','gold','hex',w='hips');M['rag']=pmat('rag','#5c4630',0,.9,bump=.8,bscale=300)
    for a0,wd,L in((0,.13,.42),(180,.16,.46)):
        s=1 if a0==0 else -1;F=fold(1.4,.012,3);P.append(plate(lambda u,v:np.stack([(u-.5)*2*wd*(1-.25*v),y-.03-L*v+.05*(abs(u*2-1)**2)*v,s*(.180+.05*v)+F(u,v)],-1),'rag','bronze',tw=.010,ht=.002,th=.004,nu=16,nv=18,sides='lrb',out=A(0,0,s),back=True,backmat='rag',w=lambda v:b.skirt(v,y),sway=lambda u,v:v*.5))
    return P,M,{}
