"""Mặt người thật cách điệu: hình khối từ đầu người CC0 của MakeHuman, chỉnh theo từng tướng, đặt khít vào khung đầu cũ
để tóc, mũ trùm, mặt nạ, hình xăm dựng trước đây vẫn vừa. Có mắt cầu xoay được và bộ biểu cảm theo nhóm cơ."""
from face import *
import sys;sys.path.insert(0,'/home/claude/forge/face')
from mhload import load as mhl,target as tg
from mathutils.bvhtree import BVHTree
def both_(n):return tg(n)+tg(n.replace('/l-','/r-').replace('-left','-right'))
MO=dict(blink=['expression/units/caucasian/eye-left-closure'],wide=['expression/units/caucasian/eye-left-opened-up'],squint=['expression/units/caucasian/eye-left-slit'],brd=['expression/units/caucasian/eyebrows-left-down'],bru=['expression/units/caucasian/eyebrows-left-up'],bri=['expression/units/caucasian/eyebrows-left-inner-up'],
 smile=['expression/units/caucasian/mouth-corner-puller'],sad=['expression/units/caucasian/mouth-depression'],open=['expression/units/caucasian/mouth-open'],purse=['expression/units/caucasian/mouth-pursing'],part=['expression/units/caucasian/mouth-parling'],snarl=['expression/units/caucasian/mouth-elevation','expression/units/caucasian/nose-left-elevation'])
ONE={'smirk':('expression/units/caucasian/mouth-corner-puller',1),'browl':('expression/units/caucasian/eyebrows-left-extern-up',0)}
def smp(P,q):
    """cộng dồn các biến dạng: q = {đường dẫn: hệ số}; đường dẫn có l- hoặc -left tự áp cho cả hai bên"""
    d=np.zeros((19158,3))
    for k,w in q.items():
        if not w:continue
        d+=w*(both_(k) if('/l-' in k or '-left' in k) else tg(k))
    return P+d
def pm(k,w):
    """cặp incr/decr theo dấu"""
    a,b=(k if isinstance(k,tuple) else (k+'-incr',k+'-decr'));return {a:w} if w>=0 else {b:-w}
class HFace(Face):
    def __init__(s,b,**o):
        hv=o.pop('hv',{});Face.__init__(s,b,**o);s.P0=s.P;O=s.o;M=b.sex=='M';s.M=M;B=mhl();x=B['v'].copy();rg=np.random.default_rng(abs(hash_(hv.get('seed','x')))%2**31);R=lambda a:float(rg.uniform(-a,a))
        q={}
        def add(d):
            for k,w in d.items():q[k]=q.get(k,0)+w
        s_='male' if M else 'female';add({f'macrodetails/universal-{s_}-young-averagemuscle-averageweight':1.});asi=hv.get('asian',.42);add({f'macrodetails/caucasian-{s_}-young':1-asi,f'macrodetails/asian-{s_}-young':asi})
        op=(O['eyeh']-.76)/.18
        # nét chung của tướng: mắt lớn và sắc, mũi thẳng, gò má cao, hàm rõ
        add(pm('eyes/l-eye-scale',.95 if M else 1.0));add(pm('eyes/l-eye-height2',.30+.45*op));add(pm('eyes/l-eye-height1',.10+.25*op));add(pm('eyes/l-eye-height3',.10+.2*op))
        add(pm(('eyes/l-eye-corner1-up','eyes/l-eye-corner1-down'),.15+O['tilt']*50));add(pm(('eyes/l-eye-corner2-up','eyes/l-eye-corner2-down'),-.25));add({'eyes/l-eye-bag-decr':.9,'eyes/l-eye-bag-in':.4})
        add(pm('nose/nose-width1',-.45));add(pm('nose/nose-width2',-.40));add(pm('nose/nose-width3',-.55 if M else -.8));add(pm('nose/nose-point-width',-.35 if M else -.55));add(pm('nose/nose-scale-horiz',-.15));add(pm('nose/nose-hump',-.35 if not M else -.05));add(pm('nose/nose-volume',-.25 if not M else 0))
        add(pm(('nose/nose-point-up','nose/nose-point-down'),.05 if M else .22));add(pm('nose/nose-flaring',-.3));add(pm('nose/nose-scale-depth',.05))
        add(pm('cheek/l-cheek-bones',.42 if M else .38));add(pm('cheek/l-cheek-inner',-.30));add(pm('cheek/l-cheek-volume',-.45 if M else -.18));add({'head/head-fat-decr':.35 if M else .12})
        add(pm('mouth/mouth-scale-horiz',-.12 if M else -.25));add(pm('mouth/mouth-upperlip-volume',.05 if M else .45));add(pm('mouth/mouth-lowerlip-volume',.15 if M else .55));add(pm('mouth/mouth-upperlip-height',.0 if M else .25));add(pm('mouth/mouth-lowerlip-height',.1 if M else .30));add(pm('mouth/mouth-cupidsbow',.3 if not M else .1))
        if M:add(pm('chin/chin-width',-.05));add(pm('chin/chin-prominent',.30));add(pm('chin/chin-bones',.10));add({'head/head-invertedtriangular':.18})
        else:add(pm('chin/chin-width',-.25));add(pm('chin/chin-prominent',.12));add({'chin/chin-triangle':.35,'head/head-oval':.55});add(pm('chin/chin-jaw-drop',-.2))
        add(pm(('eyebrows/eyebrows-trans-down','eyebrows/eyebrows-trans-up'),.55 if M else .10));add(pm(('eyebrows/eyebrows-angle-down','eyebrows/eyebrows-angle-up'),0));add(pm('forehead/forehead-temple',.1))
        # khác nhau giữa từng tướng
        add(pm('nose/nose-hump',R(.35)));add(pm('nose/nose-scale-vert',R(.25)));add(pm('nose/nose-width3',R(.25)));add(pm('nose/nose-point-width',R(.25)));add(pm(('nose/nose-curve-convex','nose/nose-curve-concave'),R(.3)));add(pm('mouth/mouth-scale-horiz',R(.22)));add(pm('mouth/mouth-lowerlip-volume',R(.25)));add(pm('mouth/mouth-upperlip-volume',R(.2)));add(pm('chin/chin-height',R(.25)));add(pm('chin/chin-cleft',max(0,R(.6)) if M else 0));add(pm('cheek/l-cheek-bones',R(.25)));add(pm('chin/chin-width',R(.2)));add(pm(('eyes/l-eye-epicanthus-in','eyes/l-eye-epicanthus-out'),R(.3)));add(pm(('eyes/l-eye-eyefold-up','eyes/l-eye-eyefold-down'),R(.35)));k=['head/head-oval','head/head-square','head/head-diamond','head/head-rectangular','head/head-invertedtriangular'] if M else ['head/head-oval','head/head-diamond','head/head-invertedtriangular','head/head-triangular'];add({k[int(rg.integers(len(k)))]:float(rg.uniform(.1,.4))})
        # tuỳ chọn cũ của từng tướng
        add(pm('chin/chin-width',O['jaw']*70));add(pm('chin/chin-bones',O['jaw']*60));add(pm('cheek/l-cheek-bones',(O['cheek']-.0012)*120));add(pm('chin/chin-height',(O['low']-1.12)*3.));bw=O['browang'];add({'expression/units/caucasian/eyebrows-left-down':np.clip((bw-.12)*.75,0,.55)})
        if bw<.1:add({'expression/units/caucasian/eyebrows-left-inner-up':min(.4,(.1-bw)*1.4)})
        if O['smile']>0:add({'expression/units/caucasian/mouth-corner-puller':min(.35,O['smile']*.38)})
        if O['ear']>.006:add({'ears/l-ear-shape-pointed':min(1.2,.4+O['ear']*30)});add(pm('ears/l-ear-scale-vert',min(1.6,O['ear']*45)))
        else:add(pm('ears/l-ear-wing',-.6))
        for k,w in hv.get('t',{}).items():
            q[k]=q.get(k,0)+w
        s.q=q;x=smp(x,q)/10
        eyL=np.unique(B['f']['helper-l-eye'][0]);eyR=np.unique(B['f']['helper-r-eye'][0]);cL=x[eyL].mean(0);cR=x[eyR].mean(0);x[:,0]-=(cL[0]+cR[0])/2;er=float((x[eyL].max(0)-x[eyL].min(0)).max()/2);cL=x[eyL].mean(0)
        # đưa vào khung đầu cũ
        S0=float(hv.get('scale',1.205 if M else 1.20));s.S0=S0;ey0=s.ey-.0015;fit=lambda p:np.stack([p[:,0]*S0,(p[:,1]-cL[1])*S0+ey0,(p[:,2]-cL[2])*S0],1)
        Y=fit(x);bodyv=np.unique(B['f']['body'][0]);md=Y[bodyv];md=md[(abs(md[:,0])<.004)&(md[:,2]>0)];brow=md[(md[:,1]>ey0+.012)&(md[:,1]<ey0+.035)][:,2].max();oz=s.P0['skin']['v'];oc=oz[(abs(oz[:,0])<.004)&(abs(oz[:,1]-(ey0+.030))<.010)][:,2].max();s.dz=oc-brow+.0005;Y[:,2]+=s.dz
        # mặt dưới co lại cho cằm không dài quá khung cũ
        sl=float(hv.get('slim',1.));s.sy=[-.09,-.062,-.035,-.005,.030,.070,.110];s.sk_=1-sl*(1-np.array([.84,.84,.865,.895,.935,.965,1.] if M else [.82,.82,.865,.905,.955,.985,1.]));lw=float(hv.get('low',.955 if M else .93));s.lw=lw
        def wy(p):
            p=p.copy();y=p[:,1];p[:,1]=np.where(y<ey0,ey0+(y-ey0)*(1-(1-lw)*smooth(ey0,ey0-.05,y)),y);bk=smooth(-.03,-.085,p[:,1])*.006+smooth(.045,.0,p[:,1])*.003;p[:,2]-=bk
            # thon mặt: gò má giữ, hàm và cằm vuốt vào
            k=np.interp(p[:,1],s.sy,s.sk_);fr=smooth(-.045,.03,p[:,2]);p[:,0]*=1-(1-k)*(.35+.65*fr);return p
        s.fit=lambda p:wy(fit(p)+[0,0,s.dz]);Y0=s.fit(x);s.c=np.stack([Y0[eyL].mean(0),Y0[eyR].mean(0)]);s.er=er*S0;s.x=x
        # vùng lấy: mặt trước, tai, dưới hàm
        F=B['f']['body'][0];c=Y0[F].mean(1);keep=(c[:,1]>-.112)&(c[:,1]<.30)&(abs(c[:,0])<.14)
        zc=np.interp(c[:,1],[-.112,-.07,-.02,.05,.10,.15,.21],[-.005,-.02,-.040,-.040,-.030,-.012,.0]);keep&=(c[:,2]>zc)
        F=F[keep];u,iv=np.unique(F,return_inverse=True);F=iv.reshape(-1,4);s.u=u;T=np.concatenate([F[:,[0,1,2]],F[:,[0,2,3]]]);V0=Y0[u]
        # sọ trên và viền: áp sát hình đầu cũ để tóc khít
        ov,ot=oz,s.P0['skin']['t'];cc=ov[ot].mean(1);ear=(abs(cc[:,0])>.084)&(cc[:,1]>.005)&(cc[:,1]<.104)&(cc[:,2]<.05);ot=ot[~ear];hd=b.w[:,JN.index('head')]>.3;bt=b.t[(hd[b.t]).all(1)];bv=b.v-s.H;av=np.vstack([ov,bv]);at=np.vstack([ot,bt+len(ov)]);tr=BVHTree.FromPolygons(av.tolist(),at.tolist());btr=BVHTree.FromPolygons(bv.tolist(),b.t[((b.w[:,JN.index('head')]+b.w[:,JN.index('neck')]+b.w[:,JN.index('chest')])[b.t]>.5).all(1)].tolist())
        V1=V0.copy();o_=np.array([0,.085,.0]);isE=s.earmask(u)
        for i,p in enumerate(V0):
            w=max(smooth(.088,.118,p[1]),smooth(.058,.088,p[1])*smooth(.055,.074,abs(p[0]))*smooth(.075,.045,p[2]))
            if w<=0 or isE[i]:continue
            d=p-o_;L=np.linalg.norm(d);d/=L;h=tr.ray_cast(Vector(o_+d*.4),Vector(-d),.38)
            if h[0] is not None:V1[i]=p*(1-w)+(np.array(h[0])+d*.0004)*w
        # viền sau và cổ: chui vào trong thân cũ
        for i,p in enumerate(V1):
            if isE[i]:continue
            zc=np.interp(p[1],[-.112,-.07,-.02,.05,.10,.15,.21],[-.005,-.02,-.040,-.040,-.030,-.012,.0]);w=smooth(zc+.022,zc+.004,p[2])*smooth(.118,.095,p[1]);w=max(w,smooth(-.080,-.100,p[1]))
            if w<=0:continue
            h=btr.find_nearest(Vector(p),.08)
            if h[0] is not None:V1[i]=p*(1-w)+(np.array(h[0])-np.array(h[1])*.0022)*w
        s.V=V1;s.T=T;s.F4=F;s.conf=V1-V0
        s.build_parts(B,x)
    def earmask(s,u):
        m=(abs(both_('ears/l-ear-scale-incr'))+abs(both_('ears/l-ear-shape-pointed'))).sum(1)>1e-4;return m[u]
    def morphs(s,B,x,ids):
        out={}
        def dl(q):
            a=s.fit(x);d=np.zeros((19158,3))
            for k in q:d+=both_(k) if '-left' in k else tg(k)
            return s.fit(x+d/10)-a
        for n,q in MO.items():out[n]=dl(q)[ids]
        a=s.fit(x)
        for n,(k,side) in ONE.items():
            d=dl([k]) if side else s.fit(x+tg(k)/10)-a
            if side:d=d*smooth(-.004,.014,a[:,0])[:,None]
            out[n]=d[ids]
        return out
    def uvmap(s,p):
        an=np.arctan2(p[:,0],np.maximum(p[:,2]+.012,1e-4)*1.0);an=np.where(p[:,2]+.012<1e-4,np.sign(p[:,0])*(math.pi/2+np.arctan2(-(p[:,2]+.012),abs(p[:,0]))),an);t=np.clip(an/2.25,-1,1);h=lambda t,a:t*(1+a)/(1+a*abs(t));return np.stack([.5+.5*h(t,1.5),.5+.5*h(np.clip((p[:,1]-.020)/.185,-1,1),.75)],1)
    def build_parts(s,B,x):
        s.P={};m=s.morphs(B,x,s.u);uv=s.uvmap(s.V)
        s.P['skin']=dict(v=s.V,t=s.T,uv=uv,sk=m,v0=s.V)
        # răng, lưỡi
        L=[];o=0;vs=[];ts=[];uvs=[];ids=[]
        for g,k in(('helper-upper-teeth',0),('helper-lower-teeth',0),('helper-tongue',1)):
            f,ft=B['f'][g];u,iv=np.unique(f,return_inverse=True);f=iv.reshape(-1,4);c=s.fit(x)[u];r=c.copy();lo,hi=r.min(0),r.max(0);q=np.stack([(r[:,0]-lo[0])/(hi[0]-lo[0]),(r[:,1]-lo[1])/(hi[1]-lo[1])],1)
            if g=='helper-upper-teeth':q=np.stack([q[:,0]*.96+.02,.98-q[:,1]*0+0*q[:,1],],1);q[:,1]=.52+.46*(1-(r[:,1]-lo[1])/(hi[1]-lo[1]))
            elif g=='helper-lower-teeth':q[:,0]=q[:,0]*.96+.02;q[:,1]=.52+.46*((r[:,1]-lo[1])/(hi[1]-lo[1]))
            else:q=q*[.4,.4]+[.05,.03]
            vs.append(c);ts.append(np.concatenate([f[:,[0,1,2]],f[:,[0,2,3]]])+o);uvs.append(q);ids.append(u);o+=len(u)
        ids=np.concatenate(ids);mm=s.morphs(B,x,ids);s.P['mouth']=dict(v=np.concatenate(vs),t=np.concatenate(ts),uv=np.concatenate(uvs),sk=mm)
        # mi mắt: dải lưới phụ bám theo mí
        vs=[];ts=[];uvs=[];ids=[];o=0
        for sd in 'lr':
            for k in(1,2):
                f,ft=B['f'][f'helper-{sd}-eyelashes-{k}'];u,iv=np.unique(f,return_inverse=True);f4=iv.reshape(-1,4);vt=np.zeros((len(u),2));vt[iv.ravel()]=B['vt'][ft].reshape(-1,2);lo,hi=vt.min(0),vt.max(0);w=(vt-lo)/(hi-lo);vs.append(s.fit(x)[u]);ts.append(np.concatenate([f4[:,[0,1,2]],f4[:,[0,2,3]]])+o);uvs.append(np.stack([w[:,0],w[:,1]*.5+(.5 if k==2 else 0)],1));ids.append(u);o+=len(u)
        ids=np.concatenate(ids);s.P['lash']=dict(v=np.concatenate(vs),t=np.concatenate(ts),uv=np.concatenate(uvs),sk=s.morphs(B,x,ids))
        # hai cầu mắt: cực ở giữa tròng
        for n,c in zip(('eyL','eyR'),s.c):
            ne,na=15,28;e=np.linspace(0,1.95,ne)**1.0;a=np.arange(na+1)/na*2*math.pi;r=s.er*1.0;V=[];U=[]
            for t in e:
                bul=1+.055*np.exp(-(t/.36)**2);V.append(np.stack([np.sin(t)*np.cos(a)*r,np.sin(t)*np.sin(a)*r,np.full(na+1,np.cos(t)*r*bul)],1));k=t/1.95;U.append(np.stack([.5+.5*k*np.cos(a),.5+.5*k*np.sin(a)],1))
            V=np.concatenate(V)+c;U=np.concatenate(U);I=np.arange(ne*(na+1)).reshape(ne,na+1);a_,b_,c_,d_=I[:-1,:-1],I[:-1,1:],I[1:,1:],I[1:,:-1];T=np.concatenate([np.stack([a_,d_,c_],-1).reshape(-1,3),np.stack([a_,c_,b_],-1).reshape(-1,3)]);s.P[n]=dict(v=V,t=T,uv=U,sk={})
def hash_(k):
    import zlib;return zlib.crc32(str(k).encode())
