import re
from body import *
from scene import *
NF=30;NJ=len(JN)
def fingers30(b,p,W):
    """tách trọng số bàn tay ra 30 đốt ngón: da và găng lấy mượt theo đỉnh thân gần nhất, mảnh giáp nhỏ thì bám cứng trọn vào một đốt"""
    from scipy.sparse import coo_matrix
    from scipy.sparse.csgraph import connected_components
    F=np.zeros((len(W),NF));W=W.copy()
    if getattr(p,'nofing',False):return np.hstack([W,F])
    for si,S in enumerate('LR'):
        c=JN.index('ha'+S);m=np.flatnonzero(W[:,c]>1e-3)
        if not len(m):continue
        K=b.__dict__.setdefault('_fk',{})
        if S not in K:
            i=b.kd_i[b.w[b.kd_i,c]>.12];K[S]=(cKDTree(b.v[i]),b.B['wf'][i][:,15*si:15*si+15]/b.w[i,c][:,None])
        tr,fr=K[S];d,j=tr.query(p.v[m],k=5);q=1/np.maximum(d,1e-5)**3;q/=q.sum(1,keepdims=True);f=np.einsum('nk,nkj->nj',q,fr[j]);f=np.clip(f,0,1);f/=np.maximum(f.sum(1,keepdims=True),1.)
        # thành phần liên thông (hàn đỉnh trùng vị trí)
        _,wid=np.unique(np.round(p.v*2e4).astype(np.int64),axis=0,return_inverse=True);wid=wid.ravel();t=wid[p.t];n=wid.max()+1;cc=connected_components(coo_matrix((np.ones(len(t)*2),(np.r_[t[:,0],t[:,1]],np.r_[t[:,1],t[:,2]])),(n,n)),directed=False)[1][wid][m]
        for g in np.unique(cc):
            k=cc==g;x=p.v[m[k]];sz=np.linalg.norm(x.max(0)-x.min(0))
            if np.median(d[k,0])<.0012 and k.sum()>60:continue
            a=f[k].mean(0);h=1-a.sum()
            if sz<.078 or h>.55:
                o=np.zeros(15)
                if a.max()>h or (h<.5 and a.max()>.25):o[a.argmax()]=1
                f[k]=o
        w=W[m,c].copy();F[m,15*si:15*si+15]=f*w[:,None];W[m,c]=w*(1-f.sum(1))
    return np.hstack([W,F])
def merge(b,parts,nodes=None):
    """gộp theo vật liệu: trả về dict mat -> v,t,uv,w,sway,tone"""
    D={}
    for p in parts:
        if isinstance(p.w,str) and p.w[0]=='@':nd=p.w[1:];W=np.zeros((len(p.v),NJ+NF));pre=nd+'|';par=(nodes or {}).get(nd,{}).get('parent','chest');W[:,JN.index(par) if par in JN else 0]=1
        else:W=fingers30(b,p,b.weights(p));pre=''
        for m in np.unique(p.m.astype(str)):
            t=p.t[p.m.astype(str)==m];u,i=np.unique(t,return_inverse=True);uv_=p.uv[u]
            if ('hair' in m or 'beard' in m) and not getattr(p,'lk',False):uv_=np.stack([.5+.5*np.mod(uv_[:,0],1.0001),uv_[:,1]],1)
            D.setdefault(pre+m,[]).append((p.v[u],i.reshape(-1,3),uv_,W[u],p.sway[u],p.tone[u],{a:d[u] for a,d in p.mo.items()} if p.mo else None))
    out={}
    for m,L in D.items():
        o=np.cumsum([0]+[len(l[0]) for l in L[:-1]]);out[m]=dict(v=np.vstack([l[0] for l in L]),t=np.vstack([l[1]+k for l,k in zip(L,o)]),uv=np.vstack([l[2] for l in L]),w=np.vstack([l[3] for l in L]),sway=np.concatenate([l[4] for l in L]),tone=np.concatenate([l[5] for l in L]))
        if len(L)==1 and L[0][6]:out[m]['morph']=L[0][6]
    return out
REG={}
def pmat(name,c,metal=0,rough=.5,emit=0,ec=None,spec=.5,coat=0,sheen=0,tex=None,alpha=None,noise=.0,trans=0,edge=0,bump=0,bscale=60,sss=0,aniso=0,grad=None,vcol=True):
    REG[name]=dict(c=c,metal=metal,rough=rough,emit=emit,ec=ec,spec=spec,coat=coat,sheen=sheen,tex=os.path.basename(tex) if tex else None,alpha=bool(alpha),noise=noise,bump=bump,vcol=vcol,aniso=aniso,**({'hv':1} if 'hair' in name or 'beard' in name else {}))
    m,n,b=new_mat(name);L=n.links;col=n.nodes.new('ShaderNodeRGB');col.outputs[0].default_value=(*srgb(c),1);out=col.outputs[0]
    if tex:
        t=n.nodes.new('ShaderNodeTexImage');t.image=img(tex);out=t.outputs['Color']
        if alpha:L.new(t.outputs['Alpha'],b.inputs['Alpha'])
    if vcol:
        a=n.nodes.new('ShaderNodeVertexColor');a.layer_name='Col';x=n.nodes.new('ShaderNodeMix');x.data_type='RGBA';x.blend_type='MULTIPLY';x.inputs[0].default_value=1;L.new(out,x.inputs[6]);L.new(a.outputs['Color'],x.inputs[7]);out=x.outputs[2]
    L.new(out,b.inputs['Base Color']);b.inputs['Metallic'].default_value=metal;b.inputs['Roughness'].default_value=rough;b.inputs['Specular IOR Level'].default_value=spec
    if noise or bump:
        tc=n.nodes.new('ShaderNodeTexCoord');z=n.nodes.new('ShaderNodeTexNoise');z.inputs['Scale'].default_value=bscale;z.inputs['Detail'].default_value=5;L.new(tc.outputs['Object'],z.inputs['Vector'])
        if noise:
            r=n.nodes.new('ShaderNodeMapRange');r.inputs[1].default_value=.3;r.inputs[2].default_value=.7;r.inputs[3].default_value=max(.03,rough-noise);r.inputs[4].default_value=min(1,rough+noise);L.new(z.outputs[0],r.inputs[0]);L.new(r.outputs[0],b.inputs['Roughness'])
        if bump:q=n.nodes.new('ShaderNodeBump');q.inputs['Strength'].default_value=bump;q.inputs['Distance'].default_value=.001;L.new(z.outputs[0],q.inputs['Height']);L.new(q.outputs[0],b.inputs['Normal'])
    if coat:b.inputs['Coat Weight'].default_value=coat;b.inputs['Coat Roughness'].default_value=.08
    if sheen:b.inputs['Sheen Weight'].default_value=sheen;b.inputs['Sheen Roughness'].default_value=.4;b.inputs['Sheen Tint'].default_value=(*srgb(c),1)
    if emit:b.inputs['Emission Color'].default_value=(*srgb(ec or c),1);b.inputs['Emission Strength'].default_value=emit
    if trans:b.inputs['Transmission Weight'].default_value=trans;b.inputs['IOR'].default_value=1.6
    if aniso:b.inputs['Anisotropic'].default_value=aniso
    return m
def nodeplace(b,D,nodes,pose=None):
    """đưa các nút rời về vị trí trong tư thế gốc (cho ảnh tĩnh)"""
    from rig import Rig
    R=Rig(b);W=R.world(pose or {})
    out={}
    for k,d in D.items():
        d=dict(d)
        if '|' in k:
            nd=k.split('|')[0];N=nodes[nd]
            if N.get('local'):
                M=np.eye(4);r=N.get('rot',[0,0,0]);M[:3,:3]=rotx(r[0])@roty(r[1])@rotz(r[2]);M[:3,3]=N['pos'];X=W[N['parent']]@M
            elif 'pv' in N:X=np.array(N['pv'],float)
            elif N.get('anim')=='orbit':
                a=N['i']/N['n']*2*math.pi+.6;X=np.eye(4);X[:3,:3]=roty(-a+math.pi/2);X[:3,3]=[math.cos(a)*N['r'],N['y'],math.sin(a)*N['r']]
            else:
                X=W[N['parent']]@np.linalg.inv(R.B[N['parent']]) if N['parent'] in W else np.eye(4);T=np.eye(4)
                if 'at' in N:T[:3,3]=N['at']
                X=X@T
            d['v']=d['v']@X[:3,:3].T+X[:3,3]
        elif pose is not None:
            S=np.stack([W[n]@np.linalg.inv(R.B[n]) for n in JN]);v=d['v'];q=np.einsum('bij,nj->nbi',S[:,:3,:3],v)+S[None,:,:3,3];w=d['w'];w=np.hstack([w[:,:9],w[:,9:10]+w[:,NJ:NJ+15].sum(1,keepdims=True),w[:,10:11]+w[:,NJ+15:].sum(1,keepdims=True),w[:,11:NJ]]) if w.shape[1]>NJ else w;d['v']=np.einsum('nb,nbi->ni',w,q)
        out[k]=d
    return out
def place(D,mats,ang=38):
    """dựng vật thể Blender cho từng vật liệu"""
    out={}
    for k,d in D.items():
        c=np.ones((len(d['v']),4));c[:,:3]=d['tone'][:,None];f=d['t'];o=obj(k,d['v'],f,[mats[k.split('|')[-1]]],luv=d['uv'][f],cols={'Col':c});o.data.set_sharp_from_angle(angle=ang*D2);out[k]=o
    return out

def vao(D,n=20,dist=.22,seed=1):
    """AO theo đỉnh, bắn tia bán cầu"""
    V=np.vstack([d['v'] for d in D.values()]);o=np.cumsum([0]+[len(d['v']) for d in D.values()]);T=np.vstack([d['t']+k for d,k in zip(D.values(),o[:-1])]);tr=bvh(V,T);N=np.zeros_like(V);fn=np.cross(V[T[:,1]]-V[T[:,0]],V[T[:,2]]-V[T[:,0]])
    for i in range(3):np.add.at(N,T[:,i],fn)
    N=nrm(N);r=np.random.default_rng(seed);dirs=nrm(r.normal(size=(n,3)));ao=np.ones(len(V));key=np.round(V*250).astype(int);_,fi,inv=np.unique(np.concatenate([key,np.round(N*2).astype(int)],1),axis=0,return_index=True,return_inverse=True);a=np.empty(len(fi));rc=tr.ray_cast
    for q,i in enumerate(fi):
        m=N[i];p=Vector(V[i]+m*.0025);h=0.
        for d in dirs:
            e=d if d@m>0 else -d;e=e+m*.35;x=rc(p,Vector(e),dist)
            if x[0] is not None:h+=1-(x[3]/dist)**.7
        a[q]=1-h/n
    ao=a[inv.ravel()]
    for d,x,y in zip(D.values(),o[:-1],o[1:]):d['ao']=ao[x:y]
    return D
def export(b,D,mats,nodes,path,meta):
    """ghi hero.bin + hero.json cho bước nén bằng node"""
    import json
    os.makedirs(path,exist_ok=True);buf=[];off=0;G=[]
    def put(a):
        nonlocal off
        r=a.tobytes();pad=(-len(r))%4;buf.append(r+b'\0'*pad);o=off;off+=len(r)+pad;return [o,len(r)]
    for k,d in D.items():
        # tách đỉnh ở cạnh sắc rồi tính pháp tuyến
        v,t=d['v'],d['t'];fn=np.cross(v[t[:,1]]-v[t[:,0]],v[t[:,2]]-v[t[:,0]]);fu=nrm(fn);key=np.round(v*2e4).astype(np.int64);_,pid=np.unique(key,axis=0,return_inverse=True);pid=pid.ravel();c=pid[t].ravel();fi=np.repeat(np.arange(len(t)),3);od=np.argsort(c,kind='stable');c_,f_=c[od],fi[od];st=np.r_[0,np.flatnonzero(np.diff(c_))+1,len(c_)];cn=np.empty((len(c),3));hr='hair' in k or 'beard' in k;cosT=math.cos((78 if hr else 42)*D2)
        for a,z in zip(st[:-1],st[1:]):
            F=f_[a:z];U=fu[F];M=(U@U.T)>cosT;cn[od[a:z]]=M@fn[F]
        cn=nrm(cn);cv_=t.ravel()
        if k.startswith('hair'):  # pháp tuyến nghiêng theo khối đầu: tóc bắt sáng như một mái liền, hết kiểu ống nhựa
            H_=b.j['head'];pv=v[cv_];e1=nrm(pv-(H_+np.array([0,.085,.0])));e2=pv-np.array([0,0,-.01]);e2[:,1]=0;e2=nrm(e2);kh=smooth(H_[1]+.03,H_[1]-.09,pv[:,1])[:,None];ax=nrm(e1*(1-kh)+e2*kh);sg=np.sign((cn*ax).sum(1,keepdims=True));cn=np.where(sg>=0,nrm(cn*.42+ax*.72),cn)
        q=np.concatenate([cv_[:,None],np.round(cn*60).astype(int)],1);_,fi2,inv=np.unique(q,axis=0,return_index=True,return_inverse=True);vi=cv_[fi2];T2=inv.reshape(-1,3).astype(np.uint32);W=d['w'][vi];o4=np.argsort(-W,axis=1)[:,:4];w4=np.take_along_axis(W,o4,1);w4=w4/np.maximum(w4.sum(1,keepdims=True),1e-9);ak=.34 if hr else .46 if re.match(r'^(white|cloth|silk|cape|gown|ivory|kimono|satin2?|lace|robe|paper)$',k.split('|')[-1]) else .80;tn=np.clip(d['tone'][vi]*(1-ak*(1-d.get('ao',np.ones(len(v)))[vi])),0,1.6)/1.6
        g=dict(name=k,n=len(vi),nt=len(T2),pos=put(v[vi].astype(np.float32)),nrm=put(cn[fi2].astype(np.float32)),uv=put(np.clip(np.stack([d['uv'][vi][:,0],1-d['uv'][vi][:,1]],1),0,1).astype(np.float32)),jt=put(o4.astype(np.uint8)),wt=put(w4.astype(np.float32)),fx=put(np.stack([tn,np.clip(d['sway'][vi]/2,0,1)],1).astype(np.float32)),idx=put(T2))
        if 'morph' in d:g['morph']={a:put(m[vi].astype(np.float32)) for a,m in d['morph'].items()}
        G.append(g)
    open(path+'/hero.bin','wb').write(b''.join(buf));J={k:[round(float(x),5) for x in v] for k,v in b.j.items()};used={g['name'].split('|')[-1] for g in G};json.dump(dict(groups=G,joints=J,sex=b.sex,fg={S:[[[round(float(x),5) for x in p] for p in f] for f in b.h['fg'][S]] for S in 'LR'},nodes=nodes,mats={k:v for k,v in REG.items() if k in used},**meta),open(path+'/hero.json','w'),default=lambda o:o.tolist() if hasattr(o,'tolist') else str(o));return sum(g['nt'] for g in G)
