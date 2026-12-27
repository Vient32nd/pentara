# nướng chuyển động CC0 (Quaternius UAL 1-2, KayKit) sang khung xương của game: quaternion cục bộ + hông + bàn chân đã chuẩn hoá
import sys,json,struct,base64,math
import numpy as np
sys.path.insert(0,'/home/claude/forge')
from clips import rd
D='/home/claude/dl/anim/'
F={'a':D+'ual/UAL1_Standard.glb','b':D+'ual/UAL2_Standard.glb','k':D+'kay/addons/kaykit_character_pack_adventures/Characters/gltf/Knight.glb'}
UB=dict(hips='pelvis',spine='spine_02',chest='spine_03',head='Head',shR='upperarm_r',elR='lowerarm_r',haR='hand_r',shL='upperarm_l',elL='lowerarm_l',haL='hand_l',thR='thigh_r',knR='calf_r',foR='foot_r',toR='ball_r',thL='thigh_l',knL='calf_l',foL='foot_l',toL='ball_l',mR='middle_01_r',mL='middle_01_l',root='root')
KB=dict(hips='hips',spine='spine',chest='chest',head='head',shR='upperarm.r',elR='lowerarm.r',haR='hand.r',shL='upperarm.l',elL='lowerarm.l',haL='hand.l',thR='upperleg.r',knR='lowerleg.r',foR='foot.r',toR='toes.r',thL='upperleg.l',knL='lowerleg.l',foL='foot.l',toL='toes.l',mR='handslot.r',mL='handslot.l',root='root')
qm=lambda a,b:np.array([a[3]*b[0]+a[0]*b[3]+a[1]*b[2]-a[2]*b[1],a[3]*b[1]-a[0]*b[2]+a[1]*b[3]+a[2]*b[0],a[3]*b[2]+a[0]*b[1]-a[1]*b[0]+a[2]*b[3],a[3]*b[3]-a[0]*b[0]-a[1]*b[1]-a[2]*b[2]])
qi=lambda a:np.array([-a[0],-a[1],-a[2],a[3]])
def qr(q,v):
    u=q[:3];t=2*np.cross(u,v);return v+q[3]*t+np.cross(u,t)
def m2q(m):
    t=m[0,0]+m[1,1]+m[2,2]
    if t>0:
        s=math.sqrt(t+1)*2;q=[(m[2,1]-m[1,2])/s,(m[0,2]-m[2,0])/s,(m[1,0]-m[0,1])/s,s/4]
    else:
        i=int(np.argmax(np.diag(m)));j=(i+1)%3;k=(i+2)%3;s=math.sqrt(max(1e-9,1+m[i,i]-m[j,j]-m[k,k]))*2;q=[0]*4;q[i]=s/4;q[3]=(m[k,j]-m[j,k])/s;q[j]=(m[j,i]+m[i,j])/s;q[k]=(m[k,i]+m[i,k])/s
    q=np.array(q);return q/np.linalg.norm(q)
nz=lambda v:v/(np.linalg.norm(v)+1e-9)
class G:
    def __init__(s,k):
        s.k=k;s.j,s.b=rd(F[k]);j=s.j;s.N=j['nodes'];s.par={c:i for i,n in enumerate(s.N) for c in n.get('children',[])};s.B=KB if k=='k' else UB
        s.ix={n.get('name'):i for i,n in enumerate(s.N)};s.an={a['name']:a for a in j['animations']}
        o=[];
        def go(i):
            o.append(i)
            for c in s.N[i].get('children',[]):go(c)
        for i in range(len(s.N)):
            if i not in s.par:go(i)
        s.ord=o;s.ref()
    def acc(s,i):
        a=s.j['accessors'][i];v=s.j['bufferViews'][a['bufferView']];n={'SCALAR':1,'VEC3':3,'VEC4':4}[a['type']];ct=a['componentType'];dt={5126:'<f4',5122:'<i2',5120:'i1',5123:'<u2',5121:'u1'}[ct]
        x=np.frombuffer(s.b,dt,a['count']*n,v.get('byteOffset',0)+a.get('byteOffset',0)).astype(float).reshape(-1,n)
        if a.get('normalized'):x=x/{5122:32767,5120:127,5123:65535,5121:255}[ct]
        return x
    def load(s,name):
        a=s.an[name];T={}
        for c in a['channels']:
            t=c['target']
            if t['path']=='scale' :continue
            sm=a['samplers'][c['sampler']];y=s.acc(sm['output'])
            if sm.get('interpolation')=='CUBICSPLINE':y=y[1::3]
            T[(t['node'],t['path'])]=(s.acc(sm['input'])[:,0],y,sm.get('interpolation'))
        return T,max(x[0][-1] for x in T.values())
    def pose(s,T,t):
        W={}
        for i in s.ord:
            n=s.N[i];tr=np.array(n.get('translation',[0,0,0]),float);q=np.array(n.get('rotation',[0,0,0,1]),float);sc=n.get('scale',[1,1,1])[0]
            for p in('translation','rotation'):
                c=T.get((i,p)) if T else None
                if c:
                    x,y,ip=c;k=int(np.clip(np.searchsorted(x,t,side='right')-1,0,max(0,len(x)-2)));
                    if len(x)<2:v=y[0]
                    else:
                        u=float(np.clip((t-x[k])/(x[k+1]-x[k]+1e-9),0,1))
                        if ip=='STEP':u=0 if u<1 else 1
                        A,B=y[k],y[k+1]
                        if p=='rotation' and A@B<0:B=-B
                        v=A+(B-A)*u
                    if p=='rotation':q=v/np.linalg.norm(v)
                    else:tr=v
            if i in s.par:
                P,Q,S=W[s.par[i]];W[i]=(P+qr(Q,tr*S),qm(Q,q),S*sc)
            else:W[i]=(tr,q,sc)
        return {k:(W[s.ix[v]][0],W[s.ix[v]][1]) for k,v in s.B.items()}
    def ref(s):
        T,_=s.load('T-Pose' if s.k=='k' else 'A_TPose');R=s.pose(T,0);s.R=R;s.A={}
        for g,sd in((-1,'R'),(1,'L')):
            for a,b in(('sh','el'),('el','ha'),('ha','m')):
                d=nz(R[b+sd][0]-R[a+sd][0]);
                if s.k=='k' and a=='ha':d=nz(R['ha'+sd][0]-R['el'+sd][0])
                y=-d;z=nz(np.array([0,0,1.])-y*y[2]);x=np.cross(y,z);s.A[a+sd]=m2q(np.stack([x,y,z],1))
        s.leg=np.linalg.norm(R['thR'][0]-R['knR'][0])+np.linalg.norm(R['knR'][0]-R['foR'][0]);s.fy=(R['foR'][0][1]+R['foL'][0][1])/2
        print(s.k,'leg',round(s.leg,3),'hip',R['hips'][0].round(3),'foot',R['foR'][0].round(3),'toe dir',nz(R['toR'][0]-R['foR'][0]).round(2),'armR',nz(R['elR'][0]-R['shR'][0]).round(2),'root',R['root'][0].round(2))
    def bake(s,name,t0=0,t1=None,fps=24,z0=1):
        T,d=s.load(name);t1=min(d,t1 or d);n=max(2,int(round((t1-t0)*fps))+1);O=[];R=s.R
        dl=lambda W,k:qm(W[k][1],qi(R[k][1]))
        for i in range(n):
            W=s.pose(T,t0+(t1-t0)*i/(n-1));f=[];rx=W['root'][0]
            wq={'hips':dl(W,'hips'),'spine':dl(W,'spine'),'chest':dl(W,'chest'),'head':dl(W,'head')}
            for k in s.A:wq[k]=qm(dl(W,k),s.A[k])
            pr=dict(hips=None,spine='hips',chest='spine',head='chest',shR='chest',elR='shR',haR='elR',shL='chest',elL='shL',haL='elL')
            for k in pr:
                q=wq[k] if pr[k] is None else qm(qi(wq[pr[k]]),wq[k]);f.append(q)
            hp=(W['hips'][0]-R['hips'][0])/s.leg;ex=list(hp)
            for sd in'LR':
                a=(W['fo'+sd][0]-R['fo'+sd][0])/s.leg;q=dl(W,'fo'+sd);fw=qr(q,np.array([0,0,1.]));yw=math.atan2(fw[0],fw[2]) if abs(fw[1])<.95 else 0;pt=-math.asin(np.clip(fw[1],-1,1))
                th,kn,fo=(W[x+sd][0] for x in('th','kn','fo'));ax=nz(fo-th);p=(kn-th)-ax*((kn-th)@ax);l=np.linalg.norm(p)
                fz=nz(qr(dl(W,'th'+sd),np.array([0,0,1.])));p=nz(p+fz*.04*s.leg) 
                ex+=[*a,pt,yw,p[0],p[2]]
            O.append((f,ex))
        # liền mạch quaternion
        Q=np.array([[q for q in o[0]] for o in O]);
        for k in range(10):
            for i in range(1,n):
                if Q[i,k]@Q[i-1,k]<0:Q[i,k]*=-1
        return t1-t0,Q,np.array([o[1] for o in O])
if __name__=='__main__':
    S=json.load(open('/home/claude/forge/clipset.json'));gs={k:G(k) for k in'abk'};out={}
    for nm,c in S.items():
        g=gs[c[0]];d,Q,E=g.bake(c[1],*(c[2] if len(c)>2 else [0]));buf=b''
        n=len(Q);A=np.concatenate([Q.reshape(n,40)*32767,np.clip(E,-3.9,3.9)*8192],1).round().astype('<i2');out[nm]=[round(d,3),n,base64.b64encode(A.tobytes()).decode()]
    js="/* chuyển động ghi sẵn (nguồn CC0: Quaternius Universal Animation Library 1-2, KayKit) */\nconst MO="+json.dumps(out,separators=(',',':'))+";\n"
    open(sys.argv[1],'w').write(js);print(len(out),'clips',len(js)//1024,'KB')
