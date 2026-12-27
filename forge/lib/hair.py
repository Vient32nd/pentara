from face import *
import forge as _fg
def LOD_():return _fg.LOD
HLOD=[1.]
class Hair:
    def __init__(s,b,f,cap=.003):
        s.b=b;s.f=f;s.H=b.j['head'];P=f.P['skin'];hd=b.w[:,JN.index('head')]>.5;bt=b.t[hd[b.t].all(1)];vf=P['v']+s.H;s.v=np.vstack([vf,b.v]);s.t=np.vstack([P['t'],bt+len(vf)]);s.tr=bvh(s.v,s.t);s.btr=bvh(b.v,b.t);s.rg=np.random.default_rng(5);s.c=s.H+A(0,.085,.0);s.id=0;s.obst=[]
    def obstacle(s,parts,mats=None):
        """giáp đã dựng: tóc phải trượt bên ngoài"""
        V,T_=[],[];o=0
        for p in parts:
            V.append(p.v);T_.append(p.t+o);o+=len(p.v)
        s.otr=bvh(np.vstack(V),np.vstack(T_))
    def push(s,C,off=.012,cen=None,it=5):
        """đẩy đường cong ra ngoài giáp (bắn tia từ trục thân ra)"""
        if not hasattr(s,'otr'):return C
        C=np.asarray(C,float).copy();n=len(C);R=np.zeros(n);U=np.zeros((n,3));L_=np.zeros(n)
        for i,p in enumerate(C):
            c=A(0,p[1],0);d=p-c;d[1]=0;L=np.linalg.norm(d);L_[i]=L;U[i]=d/max(L,1e-5)
            if p[1]>s.H[1]+.12 or L<1e-4:continue
            r=.6;h=s.otr.ray_cast(Vector(c+U[i]*r),Vector(-U[i]),r)
            if h[0] is not None:R[i]=(r-h[3]+off)*smooth(s.H[1]+.12,s.H[1]+.07,p[1])
        if (R>L_).any():
            for i in range(n-2,-1,-1):  # xoè dần ra từ trên miệng cổ áo, không đâm xuyên
                if C[i][1]<s.H[1]+.13:R[i]=max(R[i],R[i+1]-1.25*np.linalg.norm(C[i+1]-C[i]))
            for i in range(n):
                if R[i]>L_[i]:C[i]=C[i]+U[i]*(R[i]-L_[i])
        K=np.array([.25,.5,.25])
        for _ in range(it):C[1:-1]=C[:-2]*.25+C[1:-1]*.5+C[2:]*.25
        return C
    def scalp(s,az,el,off=0):
        """điểm trên da đầu: az 0 = trước, + = trái; el: 0 ngang mắt .. 90 đỉnh"""
        a,e=az*D2,el*D2;d=A(math.sin(a)*math.cos(e),math.sin(e),math.cos(a)*math.cos(e));o=s.H+A(0,.095,.015);h=s.tr.ray_cast(Vector(o+d*.4),Vector(-d),.5);p=np.array(h[0]) if h[0] is not None else o+d*.1;return p+d*off,d
    def flow(s,p,d,L,n=22,grav=.18,style=None,off=.007,boff=.025,stiff=.55,wave=0,wf=3,ph=0,stick=0,sl=.45):
        """lọn chảy theo hướng, trọng lực, trượt trên đầu và vai"""
        p=np.asarray(p,float).copy();d=nrm(np.asarray(d,float));ds=L/n;C=[p.copy()];Ns=[]
        for i in range(n):
            t=i/n;g=A(0,-1,0)*grav*(.35+1.3*t);x=d+g+(style(p,t) if style else 0)
            if stick and t<sl:
                h=s.tr.find_nearest(Vector(p),.2)
                if h[0] is not None:e=p-np.array(h[0]);nn=np.array(h[1]);x=x-nn*np.clip((e@nn-off)*60,-1,1.5)*stick*(1-t/sl)
            d=nrm(d*stiff+nrm(x)*(1-stiff));q=p+d*ds;h=s.tr.find_nearest(Vector(q),.12)
            if h[0] is not None:
                e=q-np.array(h[0]);nn=np.array(h[1]);dist=e@nn;m=off*(1.+.6*t)
                if dist<m and np.linalg.norm(e)<.06:q=q+nn*(m-dist);d=nrm(q-p)
            if q[1]<s.H[1]+.03:
                h=s.btr.find_nearest(Vector(q),.16)
                if h[0] is not None:
                    e=q-np.array(h[0]);nn=np.array(h[1]);dist=e@nn;m=boff*smooth(.03,-.06,q[1]-s.H[1])
                    if dist<m and np.linalg.norm(e)<.1:q=q+nn*(m-dist);d=nrm(q-p)
                for ob in s.obst:q=ob(q)
            p=q;C.append(p.copy())
        C=np.array(C)
        if wave:
            T=nrm(np.gradient(C,axis=0));o=s.normal(C);B=np.cross(T,o);t=np.linspace(0,1,len(C));C=C+B*(wave*np.sin(t*wf*2*math.pi+ph)*smooth(.1,.5,t))[:,None]+o*(wave*.6*np.cos(t*wf*2*math.pi+ph)*smooth(.1,.5,t))[:,None]
        return C
    def normal(s,C):
        a=C-s.c;b=C-A(0,0,-.01);b[:,1]=0;k=smooth(s.H[1]+.02,s.H[1]-.08,C[:,1])[:,None];return nrm(nrm(a)*(1-k)+nrm(b)*k)
    def lock(s,C,w,th=None,mat='hair',prof=None,ref=None,n=None,sway=True,tone=None,u0=None,tip=1.5,root=.5,flat=.17):
        """lọn tóc: mặt trước cong, mép mỏng, đầu nhọn"""
        C=np.asarray(C,float)
        if n:C=cr(C,n)
        if LOD_()<1 and len(C)>9:n_=max(9,int(len(C)*.62));q_=np.r_[0,1/(n_*2.6),np.linspace(0,1,n_)[1:]];ix=q_*(len(C)-1);i0=np.minimum(ix.astype(int),len(C)-2);fr=(ix-i0)[:,None];C=C[i0]*(1-fr)+C[i0+1]*fr
        N=s.normal(C) if ref is None else (ref(C) if callable(ref) else np.broadcast_to(ref,C.shape));t=np.linspace(0,1,len(C));p=prof(t) if prof else np.interp(t,[0,.12,.4],[root,.85,1.])*(1-np.clip((t-.38)/.62,0,1)**tip)**.9;p=np.maximum(p,.012);th=w*flat if th is None else th
        lo=False;sec=np.array([[1,-.12],[.5,.66],[-.3,.93],[-1,-.12],[0,-.3]]) if lo else np.array([[1,-.12],[.62,.52],[.22,.90],[-.18,.96],[-.6,.58],[-1,-.12],[-.4,-.3],[.4,-.3]]);s.id+=1;du=.12;u=int(s.rg.integers(0,4))*.125+.0025;q=sweep(C,np.stack([w*p,th*p**.8],1),sec,mat,ref=lambda c:N,caps=False);k=len(sec);q.lk=True;x=np.array([1,.75,.35,0,.5,1]) if lo else np.array([1,.81,.61,.41,.2,0,.3,.7,1]);nn=len(C);q.uv=np.stack([np.tile(u+x*du,nn),np.repeat(1-t*.98-.01,k+1)],1)
        tn=np.repeat(np.interp(t,[0,.18,.7,1],[.6,.95,1.05,1.1]),k+1)*np.tile([.84,1.0,1.04,.84,.62,.84] if lo else [.84,.98,1.04,1.04,.98,.84,.62,.62,.84],nn);q.tone=tn*(1 if tone is None else tone);L=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(C,axis=0),axis=1))]);q.sway=np.repeat(np.clip(L/.42,0,1.45)**1.35,k+1) if sway else np.zeros(len(q.v))
        W=np.zeros((nn,len(JN)));kh=smooth(s.H[1]-.16,s.H[1]+.0,C[:,1]);W[:,JN.index('head')]=kh+(1-kh)*.25;W[:,JN.index('chest')]=(1-kh)*.75;q.w=np.repeat(W,k+1,0);return q
    def clump(s,C,w,sub=2,mat='hair',spread=.7,**k):
        """một lọn chính kèm vài lọn mảnh chồng lên"""
        C=np.asarray(C,float);out=[s.lock(C,w,mat=mat,**k)];N=s.normal(C);T=nrm(np.gradient(C,axis=0));B=np.cross(T,N);t=np.linspace(0,1,len(C))[:,None]
        for i in range(sub):
            r=s.rg;a=r.uniform(-1,1)*spread;e=int(len(C)*r.uniform(.72,1.0));D=C+B*w*(a*(.4+.9*t)+r.uniform(-.5,.5)*t**2)+N*w*(.16+.12*r.random());out.append(s.lock(D[:max(6,e)],w*r.uniform(.28,.5),mat=mat,**k))
        return out
    def cap(s,line,off=.004,mat='hair',uvk=3):
        """mũ tóc sát da đầu: phần sọ phía trên đường chân tóc line(az)->y (toạ độ đầu)"""
        na,ne=(96,40) if LOD_()>=1 else (56,24);az=np.linspace(-180,180,na);el=np.linspace(-38,90,ne);V=np.full((ne,na,3),np.nan);N=np.zeros((ne,na,3));o=s.H+A(0,.095,.0)
        for i,e in enumerate(el):
            for j,a in enumerate(az):
                d=A(math.sin(a*D2)*math.cos(e*D2),math.sin(e*D2),math.cos(a*D2)*math.cos(e*D2));h=s.tr.ray_cast(Vector(o+d*.4),Vector(-d),.45)
                if h[0] is not None:
                    p=np.array(h[0]);q=p-s.H
                    if q[1]>line(abs(a))-.012:V[i,j]=p;N[i,j]=d
        # kéo đỉnh ngoài mép về đúng đường chân tóc bằng cách bỏ ô thiếu
        ok=~np.isnan(V[...,0]);I=np.arange(na*ne).reshape(ne,na);a_,b_,c_,d_=I[:-1,:-1],I[:-1,1:],I[1:,1:],I[1:,:-1];g=ok[:-1,:-1]&ok[:-1,1:]&ok[1:,1:]&ok[1:,:-1];t=np.concatenate([np.stack([a_,b_,c_],-1)[g],np.stack([a_,c_,d_],-1)[g]]);v=np.nan_to_num(V.reshape(-1,3));n=N.reshape(-1,3);u,i=np.unique(t,return_inverse=True);y=v[u][:,1]-s.H[1];A2=np.tile(az,ne)[u];edge=smooth(line(abs(A2))-.012,line(abs(A2))+.012,y);q=Part(v[u]+n[u]*(off*edge-.001)[:,None],i.reshape(-1,3),mat,np.stack([np.mod(np.tile(az,ne)[u]/360*uvk,1),np.repeat(np.linspace(.5,.97,ne),na)[u]],1),'head',tone=.6);nn=np.cross(q.v[q.t[:,1]]-q.v[q.t[:,0]],q.v[q.t[:,2]]-q.v[q.t[:,0]])
        if (nn*(q.v[q.t[:,0]]-o)).sum()<0:q.t=q.t[:,::-1]
        return q
def hair_tex(out,root='#8a86a0',mid='#dcd8ea',tip='#ffffff',N=(1024,512),seed=1,streak=.22,hi=.0):
    """ảnh sợi tóc: v=1 gốc, v=0 ngọn"""
    H,W=N;r=np.random.default_rng(seed);x=np.arange(W);a=np.zeros((H,W),np.float32)
    for f,k in((7,.9),(18,1.),(48,.55),(130,.28)):
        n=r.normal(size=(6,f*2));g=cv2.resize(n.astype(np.float32),(W,H),interpolation=cv2.INTER_CUBIC);a+=g*k
    a=(a-a.min())/(a.max()-a.min());a=np.clip((a-.5)*1.5+.5,0,1);v=np.linspace(0,1,H)[:,None];R,M,T=hexf(root),hexf(mid),hexf(tip);g=np.where(v[...,None]<.45,R+(M-R)*(v/.45)[...,None],M+(T-M)*((v-.45)/.55)[...,None])*np.ones((H,W,1));c=g*(1-streak+streak*1.55*a[...,None]);
    c=np.clip(c,0,1);cv2.imwrite(out,(c[:,:,::-1]*255).astype(np.uint8));gx=cv2.Sobel(cv2.GaussianBlur(a.astype(np.float32),(0,0),1),cv2.CV_32F,1,0)*1.6;n=np.dstack([-gx,np.zeros_like(gx),np.ones_like(gx)]);n/=np.linalg.norm(n,axis=2,keepdims=True);cv2.imwrite(out.replace('.png','_n.png'),((n[:,:,::-1]*.5+.5)*255).astype(np.uint8));return out
def hair_mat(name,tex,rough=.34,aniso=.75,spec=.6,rim=None,emit=0,ec=None):
    m=pmat(name,'#ffffff',0,rough,spec=spec,tex=tex,aniso=aniso);n=m.node_tree;b=n.nodes['Principled BSDF'];q=n.nodes.new('ShaderNodeTexImage');q.image=img(tex.replace('.png','_n.png'),'Non-Color');k=n.nodes.new('ShaderNodeNormalMap');k.inputs['Strength'].default_value=.7;n.links.new(q.outputs[0],k.inputs['Color']);n.links.new(k.outputs[0],b.inputs['Normal']);t=n.nodes.new('ShaderNodeTangent');t.direction_type='UV_MAP';n.links.new(t.outputs[0],b.inputs['Tangent']);b.inputs['Anisotropic Rotation'].default_value=.25
    if emit:b.inputs['Emission Color'].default_value=(*srgb(ec),1);b.inputs['Emission Strength'].default_value=emit
    return m
def face_parts(f,D,skin='#f3d3c0',iris='#d02840',iris2=None,brow='#2a1a1c',line='#150a10',pupil='round',emit=.35,fang=0,**k):
    """vẽ ảnh + trả về (parts, mats)"""
    os.makedirs(D,exist_ok=True);src=f.b.h['src'];T=dict(skin=paint_skin(f,D+'/skin.png',skin,**k),iris=paint_iris(f,D+'/iris.png',iris,iris2,pupil),brow=tint_alpha(f,'FaceBrow',D+'/brow.png',brow,2.4,.6),lash=tint_alpha(f,'FaceEyelash',D+'/lash.png',line,1.5,.8),line=tint_alpha(f,'FaceEyeline',D+'/line.png',line,1.25,.9))
    w=cv2.imread(tfile(src,'EyeWhite')).astype(np.float32)/255;g=w.mean(2,keepdims=True);w=np.clip(g/g.max()*np.array([.97,.93,.94])*1.02,0,1)**1.25;cv2.imwrite(D+'/white.png',(w*255).astype(np.uint8));T['white']=D+'/white.png'
    m=cv2.imread(tfile(src,'FaceMouth'));cv2.imwrite(D+'/mouth.png',m);T['mouth']=D+'/mouth.png'
    mats=dict(f_skin=pmat('f_skin','#fff',0,.42,spec=.38,tex=T['skin'],sss=.0,vcol=False),f_iris=pmat('f_iris','#fff',0,.05,spec=.6,tex=T['iris'],alpha=True,coat=1,vcol=False),f_brow=pmat('f_brow','#fff',0,.8,spec=.1,tex=T['brow'],alpha=True,vcol=False),f_lash=pmat('f_lash','#fff',0,.8,spec=.1,tex=T['lash'],alpha=True,vcol=False),f_line=pmat('f_line','#fff',0,.7,spec=.2,tex=T['line'],alpha=True,vcol=False),f_white=pmat('f_white','#fff',0,.25,spec=.5,tex=T['white'],vcol=False),f_mouth=pmat('f_mouth','#fff',0,.3,tex=T['mouth'],vcol=False))
    b=mats['f_skin'].node_tree.nodes['Principled BSDF'];b.inputs['Subsurface Weight'].default_value=.22;b.inputs['Subsurface Radius'].default_value=(1,.32,.18);b.inputs['Subsurface Scale'].default_value=.010
    q=mats['f_iris'].node_tree;b=q.nodes['Principled BSDF'];q.links.new(q.nodes['Image Texture'].outputs[0],b.inputs['Emission Color']);b.inputs['Emission Strength'].default_value=emit
    P=[]
    for k_ in('skin','iris','brow','lash','line','white','mouth'):
        q=f.P[k_];v=q['v']+(q['sk']['fang']*fang if fang and k_=='mouth' else 0);pp=Part(v+f.H,q['t'],'f_'+k_,q['uv'],'head',name='face_'+k_);pp.mo={a:q['sk'][a] for a in('blink','angry','joy','a') if a in q['sk']};P.append(pp)
    return P,mats
