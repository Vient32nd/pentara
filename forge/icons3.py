# Vật phẩm chất liệu nhám, kiểu vẽ tay: kim loại cổ, đá mài mờ, da, gỗ, giấy.  python3 icons3.py [tên,tên|all] [cỡ] [mẫu]
import sys;A3=sys.argv[:];sys.argv=['x']
import icons2 as Z
from icons2 import *
import icons as K
J=Z.J
def node(m,t,**k):
    n=m.node_tree.nodes.new(t)
    for a,b in k.items():setattr(n,a,b)
    return n
def craft(m,c,edge=.55,dark=.34,er=.030,grain=26,gb=.10,mott=.16,ao=.22,ec=None):
    """lớp vẽ tay: khe tối, cạnh mòn sáng, mặt loang nhẹ, hạt nhám mịn"""
    n=m.node_tree;L=n.links;b=n.nodes['Principled BSDF'];c=np.array(srgb(c));dk=c*dark*np.array([.92,.88,1.0]);hi=np.clip(c+(np.array(srgb(ec)) if ec is not None else (c*.35+.55)-c)*edge,0,1) if ec is None else np.clip(c*(1-edge)+np.array(srgb(ec))*edge,0,1)
    tc=node(m,'ShaderNodeTexCoord');x=node(m,'ShaderNodeTexNoise');x.inputs['Scale'].default_value=3.4;x.inputs['Detail'].default_value=5;L.new(tc.outputs['Object'],x.inputs['Vector'])
    mo=node(m,'ShaderNodeMapRange');mo.inputs[1].default_value=.3;mo.inputs[2].default_value=.7;mo.inputs[3].default_value=1-mott;mo.inputs[4].default_value=1+mott*.6;L.new(x.outputs['Fac'],mo.inputs[0])
    a=node(m,'ShaderNodeAmbientOcclusion');a.inputs['Distance'].default_value=ao;pw=node(m,'ShaderNodeMath',operation='POWER');pw.inputs[1].default_value=1.5;L.new(a.outputs['AO'],pw.inputs[0])
    m1=node(m,'ShaderNodeMix',data_type='RGBA');m1.inputs[6].default_value=(*dk,1);m1.inputs[7].default_value=(*c,1);L.new(pw.outputs[0],m1.inputs[0])
    bv=node(m,'ShaderNodeBevel',samples=6);bv.inputs['Radius'].default_value=er;ge=node(m,'ShaderNodeNewGeometry');dt=node(m,'ShaderNodeVectorMath',operation='DOT_PRODUCT');L.new(bv.outputs[0],dt.inputs[0]);L.new(ge.outputs['Normal'],dt.inputs[1]);ed=node(m,'ShaderNodeMapRange');ed.inputs[1].default_value=.995;ed.inputs[2].default_value=.86;ed.inputs[3].default_value=0;ed.inputs[4].default_value=1;L.new(dt.outputs['Value'],ed.inputs[0])
    me=node(m,'ShaderNodeMath',operation='MULTIPLY');L.new(ed.outputs[0],me.inputs[0]);L.new(pw.outputs[0],me.inputs[1])
    m2=node(m,'ShaderNodeMix',data_type='RGBA');m2.inputs[7].default_value=(*hi,1);L.new(m1.outputs[2],m2.inputs[6]);L.new(me.outputs[0],m2.inputs[0])
    hs=node(m,'ShaderNodeHueSaturation');L.new(m2.outputs[2],hs.inputs['Color']);L.new(mo.outputs[0],hs.inputs['Value']);L.new(hs.outputs[0],b.inputs['Base Color'])
    if gb:
        y=node(m,'ShaderNodeTexNoise');y.inputs['Scale'].default_value=grain;y.inputs['Detail'].default_value=4;L.new(tc.outputs['Object'],y.inputs['Vector']);q=node(m,'ShaderNodeBump');q.inputs['Strength'].default_value=gb;q.inputs['Distance'].default_value=.03;L.new(y.outputs['Fac'],q.inputs['Height']);L.new(q.outputs[0],b.inputs['Normal']);r=b.inputs['Roughness'].default_value;rr=node(m,'ShaderNodeMapRange');rr.inputs[1].default_value=.35;rr.inputs[2].default_value=.65;rr.inputs[3].default_value=max(.2,r-.07);rr.inputs[4].default_value=min(1,r+.08);L.new(y.outputs['Fac'],rr.inputs[0]);L.new(rr.outputs[0],b.inputs['Roughness'])
    return m
_c={}
def once(k,f):
    m=_c.get(k)
    try:
        if m is not None and m.name:return m
    except ReferenceError:pass
    _c[k]=f();return _c[k]
def met(c='#a8834a',r=.46,mt=.72,**k):return once('m'+c+str(r),lambda:craft(M('m'+c+str(r),c,r,mt),c,**{'edge':.60,'dark':.26,'gb':.09,**k}))
def stn(c,r=.86,**k):return once('s'+c,lambda:craft(M('s'+c,c,r,0,0,0,None,.3),c,**{'edge':.42,'dark':.36,'gb':.42,'grain':13,'mott':.24,**k}))
def lth(c,r=.62,**k):return once('l'+c,lambda:craft(M('l'+c,c,r,0,0,0,None,.35),c,**{'edge':.40,'dark':.34,'gb':.20,'grain':34,'mott':.22,**k}))
def wd(c,r=.66):
    def f():
        m=craft(M('w'+c,c,r,0,0,0,None,.3),c,edge=.42,dark=.34,gb=.0,mott=.12);n=m.node_tree;b=n.nodes['Principled BSDF'];tc=node(m,'ShaderNodeTexCoord');mp=node(m,'ShaderNodeMapping');mp.inputs['Scale'].default_value=(9,9,1.1);x=node(m,'ShaderNodeTexNoise');x.inputs['Scale'].default_value=2.2;x.inputs['Detail'].default_value=6;x.inputs['Distortion'].default_value=1.2;n.links.new(tc.outputs['Object'],mp.inputs[0]);n.links.new(mp.outputs[0],x.inputs['Vector']);q=node(m,'ShaderNodeBump');q.inputs['Strength'].default_value=.35;q.inputs['Distance'].default_value=.03;n.links.new(x.outputs['Fac'],q.inputs['Height']);n.links.new(q.outputs[0],b.inputs['Normal'])
        hs=[z for z in n.nodes if z.type=='HUE_SAT'][0];o=hs.inputs['Value'].links[0].from_socket;v=node(m,'ShaderNodeMapRange');v.inputs[1].default_value=.3;v.inputs[2].default_value=.7;v.inputs[3].default_value=.72;v.inputs[4].default_value=1.18;n.links.new(x.outputs['Fac'],v.inputs[0]);n.links.new(v.outputs[0],hs.inputs['Value']);return m
    return once('w'+c,f)
def clt(c):
    def f():m=craft(M('c'+c,c,.88,0,0,0,None,.2),c,edge=.25,dark=.42,gb=.16,grain=60,mott=.12);m.node_tree.nodes['Principled BSDF'].inputs['Sheen Weight'].default_value=.25;return m
    return once('c'+c,f)
def ivy(c='#d9c8a4'):return once('i'+c,lambda:craft(M('i'+c,c,.48,0,0,0,None,.4),c,edge=.35,dark=.40,gb=.12,grain=18,mott=.20))
def gm(c,e=.10,r=.27,t=.0):
    """đá mài mờ: màu trầm, trong lòng sáng dần, không chói"""
    def f():
        m=M('g'+c+str(e),c,r,0,0,0,None,.45);n=m.node_tree;b=n.nodes['Principled BSDF'];a=np.array(srgb(c));lw=node(m,'ShaderNodeLayerWeight');lw.inputs['Blend'].default_value=.46;rp=node(m,'ShaderNodeValToRGB');q=rp.color_ramp.elements;q[0].position=0;q[0].color=(*np.clip(a*1.15+.05,0,1),1);q[1].position=.9;q[1].color=(*(a*.20),1);z=q.new(.45);z.color=(*(a*.72),1);n.links.new(lw.outputs['Facing'],rp.inputs[0])
        tc=node(m,'ShaderNodeTexCoord');x=node(m,'ShaderNodeTexNoise');x.inputs['Scale'].default_value=2.6;x.inputs['Detail'].default_value=3;x.inputs['Distortion'].default_value=1.5;n.links.new(tc.outputs['Object'],x.inputs['Vector']);v=node(m,'ShaderNodeMapRange');v.inputs[1].default_value=.3;v.inputs[2].default_value=.7;v.inputs[3].default_value=.72;v.inputs[4].default_value=1.22;n.links.new(x.outputs['Fac'],v.inputs[0]);h=node(m,'ShaderNodeHueSaturation');n.links.new(rp.outputs[0],h.inputs['Color']);n.links.new(v.outputs[0],h.inputs['Value']);n.links.new(h.outputs[0],b.inputs['Base Color'])
        if e:n.links.new(h.outputs[0],b.inputs['Emission Color']);b.inputs['Emission Strength'].default_value=e
        if t:b.inputs['Transmission Weight'].default_value=t;b.inputs['IOR'].default_value=1.4
        return m
    return once('g'+c+str(e)+str(t),f)
def soft(c,k=.9):return once('e'+c+str(k),lambda:M('e'+c+str(k),c,.6,0,0,k,c))
MUTE={'#38a8ff':'#4f86b8','#ff3a7a':'#a8455c','#ff3a6a':'#a8455c','#ff5ad0':'#96587e','#8a5aff':'#6d58a4','#3affa0':'#4f9a7c','#ffb52a':'#b98a3c','#ff5ae0':'#8d5a94','#7ac8ff':'#86a9c4','#ff3a2a':'#a43c30','#ff2a5a':'#9c3446','#ff1a4a':'#8e2536','#ff3ad0':'#94508a'}
def mute(c):
    if c in MUTE:return MUTE[c]
    h=c.lstrip('#');a=np.array([int(h[i:i+2],16) for i in(0,2,4)],float)/255;l=a@[.3,.59,.11];a=l+(a-l)*.56;a=a*.80;return '#%02x%02x%02x'%tuple(int(round(np.clip(v,0,1)*255)) for v in a)
# thay chất liệu cho mọi hình cũ
Z.pol=lambda c='#ffcf73',r=.13,m=1.,dk=.3,bp=0.:met({'#ffcf73':'#a8834a','#e6edf8':'#99a2ac','#8a6cc8':'#6c6488','#e59a30':'#7d5c30','#e09a34':'#7d5c30','#ffdf9a':'#b8945a','#ffe09a':'#b8945a','#f2f6ff':'#a3aab2','#f4f8ff':'#a3aab2'}.get(c,mute(c)))
Z.Gd=lambda:met();Z.Gs=lambda:met('#99a2ac');Z.Gk=lambda:met('#6c6488');K.G=Z.G=lambda c='#e8a63a',r=.2:met('#a8834a' if c in('#e8a63a','#ffcf73') else '#7d5c30')
Z.jem=lambda c,e=.55,r=.015,t=.55,c2=None:gm(mute(c));K.gem=Z.gem=lambda c,e=.35,r=.05:gm(mute(c))
def _en(c):
    h=c.lstrip('#');a=np.array([int(h[i:i+2],16) for i in(0,2,4)],float)/255;l=a@[.3,.59,.11];a=l+(a-l)*.62;return '#%02x%02x%02x'%tuple(int(round(np.clip(v,0,1)*255)) for v in a)
Z.enm=lambda c,r=.12:once('n'+c,lambda:craft(M('n'+c,_en(c),.60,.10,0,0,None,.35),_en(c),edge=.22,dark=.40,gb=.12,grain=30,mott=.22))
Z.lum=lambda c,k=5:soft(mute(c),min(.62,.22+k*.05))
Gd=lambda:met();BR=lambda:met('#7d5c30');SI=lambda:met('#99a2ac')
# ---------------------------------------------------------------- khối dựng
def loft(S,mat,m=28,cap=True,name='lf'):
    """nối các mặt cắt kín (n x m x 3)"""
    S=np.asarray(S,float);n,m=S.shape[:2];v=S.reshape(-1,3);f=[(i*m+j,(i+1)*m+j,(i+1)*m+(j+1)%m,i*m+(j+1)%m) for i in range(n-1) for j in range(m)]
    if cap:f+=[tuple(range(m-1,-1,-1)),tuple(range((n-1)*m,n*m))]
    return obj(name,v,f,[mat])
def cord(P,r,mat,tw=5.,n=70):
    """dây bện hai sợi"""
    C=np.asarray(spl(P,n),float);T=np.gradient(C,axis=0);T/=np.linalg.norm(T,axis=1)[:,None]+1e-9;U=np.cross(T,[0,0,1.]);U/=np.linalg.norm(U,axis=1)[:,None]+1e-9;Vv=np.cross(T,U);s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(C,axis=0),axis=1))]
    for k in(0,PI):a=s/r*tw*.16*PI+k;tube(C+(np.cos(a)[:,None]*U+np.sin(a)[:,None]*Vv)*r*.52,r*.62,mat)
def tassel(p,h,c,cap=None,w=.10):
    cap=cap or Gd();x,y,z=p;lathe([(0,.10),(w*.45,.09),(w*.75,.03),(w*.80,-.02),(w*.62,-.05),(0,-.05)],(x,y,z),24,cap);m=72;a=np.arange(m)/m*TAU;S=[]
    for t in np.linspace(0,1,12):r=w*(.55+.42*t**.6);S.append(np.stack([x+r*(1+.10*np.cos(a*18))*np.cos(a)+.02*math.sin(t*3),np.full(m,y-.05-h*t),z+r*(1+.10*np.cos(a*18))*np.sin(a)],1))
    loft(S,clt(c));lathe([(w*.60,-.012),(w*.70,0),(w*.60,.012)],(x,y-.10,z),24,cap)
def knot(p,r,mat):
    for a,b in((0,0),(PI/2,0),(0,PI/2)):o=rot(grp(lambda:ringZ((0,0,0),r*.62,r*.36,mat,n=28)),a,b,.4);o.location=b2(np.array([p]))[0]
def relief(P,z,r,mat,close=False):tube(np.c_[np.asarray(P,float),np.full(len(P),z)],r,mat,close)
def scroll(c,r,a0,d,z,t,mat,k=1.05):vol((c[0],c[1],z),r,a0,d,mat,t,k)
def hug(C,R,i,k,ex,mat,n=44):
    a,b=max(0,i-k),min(len(C)-1,i+k);q=np.linspace(a,b,7).round().astype(int);r=R[q]+np.array([-.012,ex,ex*.62,ex*.62,ex*.62,ex,-.012]);v=[];T=np.gradient(C,axis=0);T/=np.linalg.norm(T,axis=1)[:,None];an=np.arange(n)/n*TAU
    for j,rr in zip(q,r):A_=np.cross(T[j],[0,0,1.]);A_/=np.linalg.norm(A_)+1e-9;B_=np.cross(T[j],A_);v.append(C[j]+rr*(np.cos(an)[:,None]*A_+np.sin(an)[:,None]*B_))
    return loft(v,mat,cap=False)
def flameP(s=1,c=(0,0)):return (np.array(spl([(0,.62),(.10,.40),(.30,.22),(.27,.02),(.36,.10),(.40,-.16),(.26,-.40),(0,-.50),(-.26,-.40),(-.40,-.14),(-.33,.06),(-.22,-.02),(-.20,.20),(-.06,.34)],70,True))*s+c)
def flameIn(s=1,c=(0,0)):return (np.array(spl([(0,.18),(.12,.0),(.13,-.18),(0,-.32),(-.13,-.18),(-.10,-.02)],40,True))*s+c)
# ---------------------------------------------------------------- từng món
def coin3():
    g=Gd();d=.17;R=.92;lathe([(0,-d*.30),(R*.80,-d*.30),(R*.84,-d*.52),(R*.95,-d*.52),(R,-d*.36),(R,d*.36),(R*.95,d*.52),(R*.84,d*.52),(R*.80,d*.30),(0,d*.30)],(0,0,0),96,g).rotation_euler=(-PI/2,0,0)
    z=d*.32
    for k in range(40):a=k*TAU/40;lathe([(0,-.020),(.020,0),(0,.020)],(R*.735*math.cos(a),R*.735*math.sin(a),z),8,g)
    ringZ((0,0,z),R*.64,.016,g);P=[(R*.60*math.cos(PI/2+i*4*PI/5),R*.60*math.sin(PI/2+i*4*PI/5)) for i in range(5)]
    for i in range(5):a,b=np.array(P[i]),np.array(P[(i+1)%5]);t=(b-a)/np.linalg.norm(b-a);n_=np.array([-t[1],t[0]])*.040;ext([a-n_*.2,a+n_*.2,b+n_*.2,b-n_*.2] if 0 else [a+n_,b+n_,b-n_,a-n_],.05,g,.014,z+.012)
    lathe([(0,.055),(.075,.040),(.11,.0),(0,0)],(0,0,0),24,g).rotation_euler=(-PI/2,0,0)
    for i in range(5):a=PI/2+PI/5+i*TAU/5;lathe([(0,-.030),(.030,0),(0,.030)],(R*.42*math.cos(a),R*.42*math.sin(a),z),4,g,smooth=False)
Z.coinN=lambda R=.92,full=True,d=.16:coin3() if R>.5 else Z.coinS(R,d)
J['coin']=lambda:rot(grp(coin3),.10,-.40,0)
def shards(big=0):
    A_,B_,C_=gm('#7a5fa6',.12,.34),gm('#54749c',.12,.34),gm('#9a6a9e',.12,.34);L=[((0,-.80,0),1.70,.29,A_,(0,.04)),((.40,-.78,.10),1.06,.21,B_,(.10,.40)),((-.40,-.78,.08),1.20,.22,C_,(.08,-.36)),((.20,-.78,.36),.66,.15,C_,(.42,.20)),((-.18,-.78,.38),.60,.14,B_,(.46,-.16))]
    if big:L+=[((.78,-.78,.05),.80,.17,A_,(.1,.72)),((-.80,-.78,.02),.74,.16,B_,(.1,-.74)),((.50,-.78,.44),.46,.12,A_,(.6,.5)),((-.52,-.78,.42),.48,.12,A_,(.6,-.5))]
    for x in L:crystal(*x)
J['dust']=lambda:shards();J['dust2']=lambda:shards(1)
def coffer(op=.0,wc='#5a3a26',mc=None,gmc='#8e3a44'):
    g=mc or Gd();w=wd(wc);W_,D_=1.46,.98
    for i in range(4):box((0,-.70+.19*i,0),(W_,.182,D_),w,.018)
    for s in(-1,1):
        for q in(-1,1):box((s*W_*.5,-.42,q*D_*.5),(.13,.80,.13),g,.03);lathe([(0,-.10),(.10,-.07),(.105,0),(.06,.07),(0,.08)],(s*W_*.5,-.86,q*D_*.5),14,g)
        box((s*W_*.26,-.42,D_*.5+.012),(.11,.80,.045),g,.015)
        for y in(-.70,-.42,-.14):lathe([(0,.030),(.022,.022),(.034,0),(0,0)],(0,0,0),12,g).location=b2(np.array([(s*W_*.26,y,D_*.5+.035)]))[0]
    box((0,-.035,0),(W_+.08,.07,D_+.08),g,.02)
    def lid():
        n=24;a=np.linspace(0,PI,n);R_=D_*.52;P=np.stack([np.cos(a)*R_,np.sin(a)*.44],1)
        def shell(x0,x1,k,mt):v=np.concatenate([np.c_[np.full(n,x),P[:,1]*k,P[:,0]*k] for x in(x0,x1)]);obj('l',v,[(i,i+1,n+i+1,n+i) for i in range(n-1)]+[tuple(range(n)),tuple(range(2*n-1,n-1,-1)),(0,n,2*n-1,n-1)],[mt],smooth=False)
        shell(-W_/2,W_/2,1.,w)
        for x in(-W_*.5,-W_*.26,W_*.26,W_*.5):shell(x-.055,x+.055,1.045,g)
        box((0,.0,0),(W_+.09,.07,D_+.10),g,.02)
    e=rot(grp(lid),-op,0,0);e.location=b2(np.array([(0,.045,0)]))[0]
    ext(np.array(spl([(0,.17),(.17,.10),(.15,-.10),(0,-.22),(-.15,-.10),(-.17,.10)],40,True))+[0,-.10],.08,g,.02,D_*.5+.06);ext(np.array(ng(20,.045))+[0,-.06],.10,M('kh','#0a0806',.9),0,D_*.5+.06);ext([(-.018,-.07),(.018,-.07),(.032,-.18),(-.032,-.18)],.10,M('kh2','#0a0806',.9),0,D_*.5+.06)
J['gift']=lambda:rot(grp(lambda:coffer()),.20,.46,0)
def seerN():
    g=Gd();lathe([(0,-.98),(.56,-.98),(.60,-.90),(.50,-.84),(.40,-.80),(.20,-.72),(.15,-.62),(.24,-.54),(.34,-.50),(0,-.46)],(0,0,0),56,g)
    o=lathe([(.60*math.cos(a),.60*math.sin(a)) for a in np.linspace(-PI/2,PI/2,30)],(0,.14,0),64,cloud('#3d4668','#8c93b4',.20))
    for k in range(3):a=k*TAU/3+PI/2;horn([(.22*math.cos(a),-.54,.22*math.sin(a)),(.50*math.cos(a),-.42,.50*math.sin(a)),(.66*math.cos(a),-.14,.66*math.sin(a)),(.64*math.cos(a),.12,.64*math.sin(a)),(.72*math.cos(a),.28,.72*math.sin(a))],[.075,.075,.06,.04,.010],g,20,10)
    r=rot(grp(lambda:(ringZ((0,0,0),.74,.022,g),[lathe([(0,-.045),(.045,0),(0,.045)],(.74*math.cos(t),.74*math.sin(t),0),10,g) for t in np.arange(6)*TAU/6])),1.25,0,.32);r.location=b2(np.array([(0,.14,0)]))[0]
def cloud(c,c2,e=.0,sc=1.7,vein_=None):
    """ngọc mây cuộn"""
    def f():
        m=M('cl'+c,c,.34,0,0,0,None,.45);n=m.node_tree;b=n.nodes['Principled BSDF'];tc=node(m,'ShaderNodeTexCoord');w=node(m,'ShaderNodeTexNoise');w.inputs['Scale'].default_value=sc;w.inputs['Detail'].default_value=7;w.inputs['Distortion'].default_value=2.6;n.links.new(tc.outputs['Object'],w.inputs['Vector']);rp=node(m,'ShaderNodeValToRGB');q=rp.color_ramp.elements;q[0].position=.34;q[0].color=(*(np.array(srgb(c))*.42),1);q[1].position=.72;q[1].color=(*srgb(c2),1);z=q.new(.52);z.color=(*srgb(c),1);n.links.new(w.outputs['Fac'],rp.inputs[0]);out=rp.outputs[0]
        lw=node(m,'ShaderNodeLayerWeight');lw.inputs['Blend'].default_value=.4;mx=node(m,'ShaderNodeMix',data_type='RGBA');mx.inputs[7].default_value=(*(np.array(srgb(c))*.16),1);n.links.new(lw.outputs['Facing'],mx.inputs[0]);n.links.new(out,mx.inputs[6]);n.links.new(mx.outputs[2],b.inputs['Base Color'])
        if e:n.links.new(mx.outputs[2],b.inputs['Emission Color']);b.inputs['Emission Strength'].default_value=e
        return m
    return once('cl'+c,f)
J['x']=seerN
def rockP(R,seed,mat,sq=(1,1,1),amp=.16,cr=None):
    import bmesh;bm=bmesh.new();bmesh.ops.create_icosphere(bm,subdivisions=5,radius=1);r=np.random.default_rng(seed);Dv=r.normal(size=(26,3));Dv/=np.linalg.norm(Dv,axis=1)[:,None];h=r.uniform(.74,.96,26);me=bpy.data.meshes.new('rk')
    for v in bm.verts:
        p=np.array(v.co);p/=np.linalg.norm(p);k=np.min(np.where(Dv@p>.05,h/np.maximum(Dv@p,.05),9));k=min(k,1.);p=p*k*R;v.co=(p[0]*sq[0],p[1]*sq[2],p[2]*sq[1])
    bm.to_mesh(me);bm.free();o=bpy.data.objects.new('rk',me);bpy.context.collection.objects.link(o);me.materials.append(mat);return o
def crackM(c,g,k=1.0):
    m=stn(c);n=m.node_tree;b=n.nodes['Principled BSDF']
    if 'ck' in m:return m
    m['ck']=1;tc=node(m,'ShaderNodeTexCoord');v=node(m,'ShaderNodeTexVoronoi',feature='DISTANCE_TO_EDGE');v.inputs['Scale'].default_value=1.9;x=node(m,'ShaderNodeTexNoise');x.inputs['Scale'].default_value=3;ad=node(m,'ShaderNodeMix',data_type='VECTOR') if 0 else node(m,'ShaderNodeVectorMath',operation='ADD');sc=node(m,'ShaderNodeVectorMath',operation='SCALE');sc.inputs['Scale'].default_value=.22;n.links.new(tc.outputs['Object'],x.inputs['Vector']);n.links.new(x.outputs['Color'],sc.inputs[0]);n.links.new(tc.outputs['Object'],ad.inputs[0]);n.links.new(sc.outputs[0],ad.inputs[1]);n.links.new(ad.outputs[0],v.inputs['Vector']);r=node(m,'ShaderNodeMapRange');r.inputs[1].default_value=.055;r.inputs[2].default_value=.0;r.inputs[3].default_value=0;r.inputs[4].default_value=k;n.links.new(v.outputs['Distance'],r.inputs[0]);b.inputs['Emission Color'].default_value=(*srgb(g),1);n.links.new(r.outputs[0],b.inputs['Emission Strength']);return m
def core3():
    g=Gd();rockP(.74,5,crackM('#5a5f60','#5fa896',.62),(1,1.04,.95))
    for x,z,s in((1.18,.34,1.),(1.24,-.66,1.)):rot(grp(lambda:(lathe([(.86,-.060),(.92,-.050),(.92,.050),(.86,.060)],(0,0,0),88,g),[lathe([(0,.030),(.03,.02),(.040,-.01),(0,-.02)],(.93*math.cos(t),0,.93*math.sin(t)),10,BR()) for t in np.arange(10)*TAU/10])),x-PI/2+.18,0,z)
J['r-core']=core3
def claw3():
    g=Gd();iv=ivy();P=[(-.34,.44,0),(.16,.42,.08),(.50,.04,.10),(.46,-.46,.06),(.14,-.98,.0)];Rr=[.25,.235,.175,.10,.008];horn(P,Rr,iv,46,24);C=np.asarray(spl(P,200));R=np.asarray(spl([(q,i_*.25,0) for i_,q in enumerate(Rr)],200))[:,0];T=np.gradient(C,axis=0);T/=np.linalg.norm(T,axis=1)[:,None]
    def band(i,w,ex,mt,pr=None):
        r=R[i];o=lathe(pr or [(r*.96,-w),(r+ex,-w*.8),(r+ex,w*.8),(r*.96,w)],(0,0,0),48,mt);d=T[i];o.rotation_euler=(0,math.atan2(d[0],d[1]),0);o.location=b2(np.array([C[i]]))[0];return o
    band(2,.20,.03,g,[(0,-.26),(.08,-.25),(.20,-.19),(.275,-.08),(.285,.02),(.27,.07),(.30,.11),(.295,.16),(.255,.18)]);R=np.interp(np.linspace(0,1,len(C)),np.linspace(0,1,5),Rr);hug(C,R,58,5,.020,g);hug(C,R,72,2,.010,g)
    x,y=C[2][:2];ringZ((x-.33,y+.005,0),.085,.027,g)
    for s in(-1,1):scroll((x+.02,y+s*.115),.066,0,s,.270,.014,g)
    o=lathe([(0,.08),(.05,.065),(.075,.02),(.08,0),(0,0)],(0,0,0),20,gm('#8c3a30'));o.rotation_euler=(-PI/2,0,0);o.location=b2(np.array([(x+.07,y,.262)]))[0]
    L=lth('#4a2e22');cord([(x-.36,y+.07,.03),(x-.46,y+.36,.0),(x-.16,y+.60,-.04),(x+.22,y+.56,-.05),(x+.40,y+.34,-.06),(x+.30,y+.18,-.10)],.034,L);cord([(x-.36,y-.06,.02),(x-.42,y-.26,.04),(x-.36,y-.44,.05)],.030,L);tassel((x-.36,y-.50,.05),.40,'#7c2e2a',g,.085)
J['r-claw']=claw3
def seeM(c='#c4d2d0'):
    gl,n,b=new_mat('hg3');t=node(gl,'ShaderNodeBsdfTransparent');g=node(gl,'ShaderNodeBsdfPrincipled');g.inputs['Base Color'].default_value=(*srgb(c),1);g.inputs['Roughness'].default_value=.32;lw=node(gl,'ShaderNodeLayerWeight');lw.inputs['Blend'].default_value=.28;mr=node(gl,'ShaderNodeMapRange');mr.inputs[3].default_value=.10;mr.inputs[4].default_value=.62;mx=node(gl,'ShaderNodeMixShader');L=gl.node_tree.links;L.new(lw.outputs['Facing'],mr.inputs[0]);L.new(mr.outputs[0],mx.inputs[0]);L.new(t.outputs[0],mx.inputs[1]);L.new(g.outputs[0],mx.inputs[2]);o=[z for z in gl.node_tree.nodes if z.type=='OUTPUT_MATERIAL'][0];L.new(mx.outputs[0],o.inputs[0]);return gl
def glass3():
    g=Gd();w=wd('#4a3022');gl=seeM()
    lathe([(0,-.60),(.34,-.58),(.42,-.44),(.38,-.26),(.15,-.07),(.05,0),(.15,.07),(.38,.26),(.42,.44),(.34,.58),(0,.60)],(0,0,0),60,gl);s=once('sand',lambda:craft(M('sand','#c9ab74',.92,0),'#c9ab74',edge=.1,dark=.6,gb=.5,grain=60));lathe([(0,-.575),(.33,-.56),(.38,-.45),(.24,-.34),(0,-.20)],(0,0,0),48,s);lathe([(.015,.04),(.20,.17),(.33,.29),(0,.25)],(0,0,0),48,s);lathe([(.012,-.24),(.012,.06)],(0,0,0),10,s)
    for q in(1,-1):
        lathe([(0,q*.60),(.60,q*.60),(.64,q*.65),(.62,q*.72),(.56,q*.74),(.54,q*.80),(0,q*.80)],(0,0,0),6,w,smooth=False);lathe([(.38,q*.60),(.46,q*.585),(.48,q*.55),(.40,q*.54)],(0,0,0),48,g);lathe([(0,q*.98),(.05,q*.95),(.09,q*.88),(.20,q*.83),(.24,q*.80),(0,q*.80)],(0,0,0),32,g)
    for k in range(6):
        if k%2:continue
        a=k*TAU/6+PI/6;x,z=.54*math.cos(a),.54*math.sin(a);lathe([(.030,-.60),(.055,-.54),(.030,-.46),(.036,-.22),(.062,-.06),(.070,0),(.062,.06),(.036,.22),(.030,.46),(.055,.54),(.030,.60)],(x,0,z),18,g)
J['r-glass']=lambda:rot(grp(glass3),.16,.22,.0)
def boot3(c,hi=1.,fin=1,trim_='#7d5c30'):
    L_=lth(c);g=met(trim_) if trim_!='#a8834a' else Gd();m=40;a=np.arange(m)/m*TAU;dk=lth('#2c2320')
    # thân ủng
    Y_=np.linspace(-.42,.30+.62*hi,16);S=[]
    for y in Y_:
        t=(y+.42)/(.72+.62*hi);rx=np.interp(t,[0,.18,.45,1],[.31,.245,.255,.315]);rz=np.interp(t,[0,.2,.5,1],[.225,.195,.215,.265]);cx=np.interp(t,[0,.3,1],[-.20,-.25,-.30]);S.append(np.stack([cx+rx*np.cos(a),np.full(m,y)+.012*np.sin(3*a+y*7)*t,rz*np.sin(a)],1))
    loft(S,L_,cap=True)
    # bàn chân
    X_=np.linspace(-.50,.80,24);S=[]
    for x in X_:
        t=(x+.50)/1.30;tp=np.interp(x,[-.50,-.40,-.20,.02,.22,.45,.66,.80],[-.40,-.22,-.10,-.24,-.40,-.51,-.60,-.72]);bt=np.interp(x,[-.50,-.3,.45,.70,.80],[-.76,-.78,-.78,-.755,-.73]);w_=np.interp(t,[0,.06,.18,.40,.68,.88,.97,1],[.05,.15,.205,.20,.245,.19,.10,.015]);cy=(tp+bt)/2;ry=max(.004,(tp-bt)/2);ca,sa=np.cos(a),np.sin(a);S.append(np.stack([np.full(m,x),cy+ry*np.sign(sa)*np.abs(sa)**.78,w_*np.sign(ca)*np.abs(ca)**.85],1))
    loft(S,L_)
    ol=[(x,np.interp((x+.50)/1.30,[0,.06,.18,.40,.68,.88,.97,1],[.05,.15,.205,.20,.245,.19,.10,.015])*1.12+.012) for x in np.linspace(-.53,.83,40)];P=[(x,z) for x,z in ol]+[(x,-z) for x,z in ol[::-1]];v=np.array([(x,-.775+.03*max(0,(x-.5)/.33)**2,z) for x,z in P]+[(x,-.835+.03*max(0,(x-.5)/.33)**2,z) for x,z in P]);n=len(P);obj('sole',v,[tuple(range(n)),tuple(range(2*n-1,n-1,-1))]+[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)],[dk],smooth=False);box((-.33,-.895,0),(.34,.13,.36),dk,.03)
    # cổ ủng gập, đai, khoá, chỉ may
    yt=Y_[-1];f=lth('#6a5440');S=[]
    for y,k in((yt+.02,1.00),(yt+.045,1.08),(yt+.02,1.16),(yt-.10,1.17),(yt-.20,1.20),(yt-.215,1.16),(yt-.20,1.06)):S.append(np.stack([-.295+.315*k*np.cos(a),y+.022*np.cos(a*2)*(y<yt),.265*k*np.sin(a)],1))
    loft(S,f,cap=False)
    def strap(y0,t0,rx,rz,cx,tl=0.,w=.075,bk=1):
        S=[]
        for dy,k in((-w/2,1.0),(-w/2,1.075),(w/2,1.075),(w/2,1.0)):S.append(np.stack([cx+rx*k*np.cos(a),y0+dy+tl*np.cos(a),rz*k*np.sin(a)],1))
        loft(S,dk,cap=False)
        if bk:
            for o in grp(lambda:(ext(ng(4,.085,45,1.0,1.0),.035,g,.012),ext(ng(4,.050,45),.045,dk,.0))):o.location=b2(np.array([(cx+.05,y0+tl*.2,rz*1.10)]))[0]
    strap(.12,0,.262,.222,-.255);strap(-.16,0,.262,.205,-.235,-.05)
    if hi>.8:strap(.42,0,.275,.235,-.27)
    # mũi bọc kim loại mỏng
    S=[]
    for x in np.linspace(.50,.815,10):
        t=(x+.50)/1.30;tp=np.interp(x,[.45,.66,.815],[-.51,-.60,-.735])+.014;w_=np.interp(t,[.68,.88,.97,1.02],[.245,.19,.10,.01])+.012;bt=-.775;cy=(tp+bt)/2;ry=max(.004,(tp-bt)/2);ca,sa=np.cos(a),np.sin(a);S.append(np.stack([np.full(m,x),cy+ry*np.sign(sa)*np.abs(sa)**.78,w_*np.sign(ca)*np.abs(ca)**.85],1))
    loft(S,g)
    if fin:
        for i,(l,an) in enumerate(((.60,2.25),(.50,2.55),(.38,2.86))):
            d=np.array([math.cos(an),math.sin(an)]);p=np.array([-.36,.06-.075*i]);q=np.array([-d[1],d[0]]);o=ext(np.array(spl([p,p+d*l*.45+q*.085,p+d*l,p+d*l*.45-q*.035],36,True)),.035,g,.010,.235-.02*i)
        lathe([(0,.05),(.05,.035),(.075,0),(0,0)],(0,0,0),20,g).location=b2(np.array([(-.34,.03,.255)]))[0]
J['r-boot']=lambda:rot(grp(lambda:boot3('#3d4a63',1.,1,'#a8834a')),.10,-.34,0);J['i-spd']=lambda:rot(grp(lambda:boot3('#4f6550',.42,1,'#99a2ac')),.10,-.34,0)
def fang3():
    g=Gd();a=np.linspace(-2.05,-1.09,30);horn(np.stack([1.30*np.cos(a)*.62,1.62+1.30*np.sin(a),0*a],1)[::3],[.05,.075,.085,.09,.092,.092,.09,.085,.075,.05],g,30,12)
    for s in(-1,1):
        horn([(s*.24,.24,0),(s*.33,-.06,.08),(s*.30,-.46,.08),(s*.15,-.92,.0)],[.145,.135,.085,.006],ivy(),36,18);o=lathe([(0,.13),(.09,.12),(.145,.06),(.165,-.03),(.15,-.09),(.175,-.13),(.15,-.16)],(s*.24,.30,0),32,g);ringZ((s*.24,.46,0),.050,.020,g);cord([(s*.42,.50,0),(s*.62,.74,-.02),(s*.72,1.02,-.05)],.036,lth('#4a2e22'))
    ext(np.array(spl([(0,.20),(.15,.10),(.13,-.08),(0,-.20),(-.13,-.08),(-.15,.10)],50,True))+[0,.42],.13,g,.04,.06);o=lathe([(0,.09),(.05,.075),(.09,.03),(.10,0),(0,0)],(0,0,0),22,gm('#7c2a34'));o.rotation_euler=(-PI/2,0,0);o.location=b2(np.array([(0,.42,.13)]))[0];o.scale=(1.15,1.5,1);tassel((0,.12,.05),.36,'#6e2a30',g,.07)
J['r-fang']=fang3
def stamp(stone,trimc,knob,face):
    """ấn triện: thân đá khắc viền, tay cầm chạm, mặt trước có ấn ký"""
    s=stone;g=trimc;box((0,-.58,0),(1.02,.56,1.02),s,.05);box((0,-.90,0),(1.08,.09,1.08),g,.03);box((0,-.285,0),(.90,.06,.90),g,.02);lathe([(.46,-.27),(.44,-.20),(.34,-.14),(.30,-.08),(0,-.06)],(0,0,0),4,s,smooth=False).rotation_euler=(0,0,PI/4)
    for r_ in(0,-1):
        def side():
            for q in(((-.40,-.76),(.40,-.76)),((-.40,-.40),(.40,-.40)),((-.40,-.76),(-.40,-.40)),((.40,-.76),(.40,-.40))):relief([q[0],q[1]],.515,.013,g)
            face(g)
        e=rot(grp(side),0,r_*PI/2,0)
    knob(s,g)
def faceFlame(g):P=flameP(.30,(0,-.585));relief(P,.515,.014,g,True);relief(flameIn(.34,(0,-.585)),.515,.011,g,True);[scroll((s*.27,-.60),.07,PI/2,s,.512,.012,g) for s in(-1,1)]
def facePhx(g):
    for s in(-1,1):
        for k in range(3):a=1.05-.42*k;l=.27-.04*k;relief(spl([(s*.02,-.62),(s*(.10+.02*k),-.60+.05*(1-k)),(s*l*math.cos(a)*1.1,-.62+l*math.sin(a))],16),.515,.012,g)
    relief(spl([(0,-.70),(0,-.60),(.01,-.50),(.045,-.46)],14),.515,.015,g)
def knobFlame(s,g):
    for x,h,w_,l,c_ in((-.20,.52,.13,-.10,1),(.20,.56,.13,.12,-1),(-.08,.78,.16,-.04,-1),(.10,.72,.15,.08,1),(0,.98,.17,.0,1)):Z.tongue((x,-.12),h,w_,l,s,.10*(abs(x)<.12)-.02,.32*c_)
    lathe([(.0,-.02),(.34,-.03),(.36,-.08),(.30,-.12)],(0,0,0),40,g)
def knobPhx(s,g):
    lathe([(.0,-.02),(.34,-.03),(.36,-.08),(.30,-.12)],(0,0,0),40,g);horn([(0,-.10,.02),(0,.14,.08),(.02,.38,.05),(.03,.56,.10),(.02,.62,.18)],[.13,.17,.10,.07,.05],g,26,14);horn([(.02,.62,.16),(.02,.60,.27),(.02,.55,.32)],[.045,.028,.004],g,12,8)
    for k in range(3):horn([(.02,.66,.12),(.02+.03*(k-1),.76+.05*(k==1),.05),(.02+.09*(k-1),.88+.05*(k==1),.0)],[.02,.024,.004],g,12,6)
    for sd in(-1,1):
        for i in range(5):
            a=1.22-.30*i;l=.82-.10*i;d=np.array([math.cos(a)*sd,math.sin(a)]);q=np.array([-d[1]*sd,d[0]*sd]);p=np.array([sd*.10,.12-.05*i]);ext(np.array(spl([p-q*.03,p+d*l*.5-q*.09,p+d*l,p+d*l*.55+q*.05,p+q*.04],34,True)),.045,g,.014,.02-.045*i)
J['r-rage']=lambda:rot(grp(lambda:stamp(stn('#7a332a',.72),Gd(),knobFlame,faceFlame)),.24,.52,0);J['r-pinion']=lambda:rot(grp(lambda:stamp(stn('#6a4632',.72),Gd(),knobPhx,facePhx)),.24,.40,0)
def ward3():
    g=SI();a=np.linspace(-2.55,2.55,46);R_=.62;C=np.stack([R_*np.sin(a),-.12-R_*np.cos(a),0*a],1);w_=np.interp(np.linspace(0,1,12),[0,.12,.5,.88,1],[.012,.07,.175,.07,.012]);horn(C[np.linspace(0,45,12).astype(int)],w_,g,60,18)
    for k in(-1,1):t=np.linspace(-1.5,1.5,40);relief(np.stack([(R_+.075*k)*np.sin(t)*1,-.12-(R_+.075*k)*np.cos(t)],1),.150,.012,g)
    for t in np.linspace(-1.1,1.1,7):lathe([(0,-.028),(.028,0),(0,.028)],(R_*math.sin(t),-.12-R_*math.cos(t),.170),10,g)
    o=lathe([(0,.13),(.09,.11),(.17,.05),(.19,0),(0,0)],(0,0,0),32,cloud('#8fa0b0','#dfe6ea',.05,2.2));o.rotation_euler=(-PI/2,0,0);o.location=b2(np.array([(0,.02,.0)]))[0];lathe([(.185,-.05),(.235,-.04),(.235,.04),(.185,.05)],(0,.02,0),40,g).rotation_euler=(-PI/2,0,0)
    lathe([(0,.10),(.06,.08),(.075,.02),(.05,-.03),(0,-.03)],(0,.30,0),20,g);ringZ((0,.44,0),.07,.022,g);tube([(0,.24,0),(0,.42,0)],.02,g)
    for s in(-1,1):cord([(s*.03,.50,0),(s*.20,.66,0),(s*.44,.84,-.02),(s*.70,.94,-.06)],.030,g,7.)
    for x,l in((-.24,.16),(0,.24),(.24,.16)):y=-.12-math.sqrt(max(0,(R_+.16)**2-x*x));tube([(x,y+.06,0),(x,y-l,0)],.010,g);lathe([(0,.07),(.035,.05),(.055,-.02),(.065,-.06),(0,-.05)],(x,y-l,0),18,g)
J['r-ward']=ward3
def mir3():
    g=Gd();c=(0,.30);lathe([(0,-.05),(.56,-.05),(.62,-.03),(.64,.02),(.60,.06),(.53,.05),(.50,.02),(0,.02)],(0,0,0),84,g).rotation_euler=(-PI/2,0,0);bpy.context.view_layer.update()
    for o in list(bpy.context.collection.objects)[-1:]:o.location=b2(np.array([(c[0],c[1],0)]))[0]
    ext(np.array(ng(72,.50))+c,.06,cloud('#3a3a54','#7c7ca0',.0,1.2),.02,.02);ringZ((c[0],c[1],.055),.44,.009,g)
    e1=np.array(spl([(-.33,0),(-.15,.145),(.0,.18),(.15,.145),(.33,0),(.15,-.145),(0,-.18),(-.15,-.145)],70,True))+c;relief(e1,.056,.014,g,True);ringZ((c[0],c[1],.056),.120,.013,g);ext(np.array(ng(20,.035,sy=2.6))+c,.07,g,.01,.04)
    for k in range(8):a=k*TAU/8+PI/8;relief([(c[0]+.215*math.cos(a),c[1]+.215*math.sin(a)),(c[0]+.30*math.cos(a),c[1]+.30*math.sin(a))],.056,.009,g) if abs(math.sin(a))>.5 else None
    for k in range(24):a=k*TAU/24;lathe([(0,-.024),(.024,0),(0,.024)],(c[0]+.575*math.cos(a),c[1]+.575*math.sin(a),.062),10,g)
    for s in(-1,1):scroll((c[0]+s*.20,c[1]-.72),.13,PI*.5,-s,.0,.034,g,1.0);scroll((c[0]+s*.15,c[1]+.655),.085,-PI*.5,s,.0,.028,g,1.0)
    o=lathe([(0,.08),(.06,.05),(.08,0),(0,0)],(0,0,0),20,gm('#5f4a80'));o.rotation_euler=(-PI/2,0,0);o.location=b2(np.array([(c[0],c[1]+.665,.03)]))[0];lathe([(.0,-.34),(.10,-.36),(.13,-.42),(.085,-.48),(.075,-.50),(.0,-.50)],(0,0,0),28,g);w=lth('#4a332a')
    for i in range(9):lathe([(.0,-.024),(.078,-.024),(.092,0),(.078,.024),(0,.024)],(0,-.535-.047*i,0),24,w)
    lathe([(0,-.94),(.085,-.94),(.11,-.98),(.10,-1.04),(.05,-1.09),(0,-1.10)],(0,0,0),28,g)
J['r-lens']=lambda:rot(grp(mir3),.05,-.30,-.40)
def pearl3():
    g=Gd();lathe([(.54*math.cos(a),.54*math.sin(a)) for a in np.linspace(-PI/2,PI/2,30)],(0,.14,0),64,cloud('#3c4c66','#9fb2c8',.10,1.5));q=soft('#a9c6dc',.55)
    for i,(P,w_) in enumerate((([(-.30,.42),(-.12,.30),(-.18,.20),(.04,.10),(-.02,-.02),(.20,-.14),(.16,-.24)],.009),([(.04,.10),(.18,.16),(.24,.28),(.36,.30)],.006),([(-.02,-.02),(-.16,-.08),(-.20,-.20)],.006))):
        P=np.array(P);z=np.sqrt(np.maximum(.02,.552**2-P[:,0]**2-(P[:,1]-.14)**2));tube(np.c_[P,z],w_,q)
    for k in range(4):
        a=k*PI/2+PI/4;f=lambda r_,y:(r_*math.cos(a),y,r_*math.sin(a));horn([f(.16,-.58),f(.44,-.50),f(.60,-.24),f(.60,.06),f(.48,.30),f(.40,.36)],[.085,.085,.075,.058,.042,.006],g,30,12)
        for t,y in((.605,-.12),(.60,.06)):lathe([(0,-.045),(.05,0),(0,.045)],f(t,y),10,g)
    lathe([(0,-1.0),(.42,-1.0),(.45,-.94),(.36,-.88),(.18,-.80),(.14,-.70),(.22,-.62),(.20,-.54),(0,-.52)],(0,0,0),48,g)
J['r-cell']=pearl3
def charm(c,sig,tc,mc=None):
    """bùa thẻ gỗ sơn mờ, ấn ký thếp vàng, dây bện và tua"""
    g=mc or Gd();P=np.array([(-.40,-.60),(-.40,.46),(-.20,.70),(.20,.70),(.40,.46),(.40,-.60),(.30,-.70),(-.30,-.70)],float);b=once('ch'+c,lambda:craft(M('ch'+c,c,.62,0,0,0,None,.35),c,edge=.34,dark=.38,gb=.16,grain=22,mott=.24));ext(P,.15,b,.030);relief(P*[.84,.90],.080,.013,g,True);ringZ((0,.57,.0),.075,.024,g);ext(np.array(ng(28,.050))+[0,.57],.16,M('hl','#0c0a08',.9),0);sig(g);cord([(0,.60,.06),(-.10,.86,.05),(-.02,1.08,.0),(.08,.88,-.02),(.01,.62,-.05)],.030,clt(tc),6.);knot((0,.80,.04),.070,clt(tc));tube([(0,-.66,0),(0,-.76,0)],.018,g);tassel((0,-.80,0),.36,tc,g,.095)
def sgA(g):relief(flameP(.62,(0,-.04)),.080,.024,g,True);relief(flameIn(.72,(0,-.06)),.080,.018,g,True)
def sgS(g):
    S=np.array(spl([(0,.36),(.27,.25),(.27,-.06),(0,-.42),(-.27,-.06),(-.27,.25)],70,True))+[0,-.04];relief(S,.080,.022,g,True);relief((S-[0,-.04])*.70+[0,-.04],.080,.012,g,True);ext(np.array(star(4,.17,.05))+[0,-.02],.04,g,.01,.08)
J['i-atk']=lambda:rot(grp(lambda:charm('#6e2a24',sgA,'#8c3a30')),.0,-.36,.10);J['i-sh']=lambda:rot(grp(lambda:charm('#2c4358',sgS,'#46698a',SI())),.0,-.36,.10)
def clus():
    rk=stn('#4c4a50');o=rockP(.62,9,rk,(1.15,.52,1.),.2);o.location=b2(np.array([(0,-.76,0)]))[0];a,b=gm('#6f54a0',.12,.32),gm('#8a62a0',.12,.32)
    for x in(((0,-.66,0),1.62,.27,a,(0,.03)),((.34,-.66,.08),1.02,.19,b,(.08,.34)),((-.34,-.66,.06),1.12,.20,a,(.06,-.32)),((.16,-.62,.34),.62,.13,b,(.40,.16)),((-.18,-.62,.34),.70,.14,a,(.38,-.16)),((.56,-.70,.10),.56,.12,a,(.1,.66)),((-.56,-.70,.08),.52,.11,b,(.1,-.68))):crystal(*x)
J['i-en']=clus
def scr3(mp=0):
    pa=once('pap',lambda:craft(M('pap','#cdb68a',.90,0,0,0,None,.2),'#cdb68a',edge=.30,dark=.52,gb=.25,grain=16,mott=.24));g=Gd();w=wd('#4a3022');n=30;t=np.linspace(-1,1,n);v=np.concatenate([np.c_[np.full(n,x)+.008*np.sin(t*9+x*3),t*.60,.05+.05*np.sin(t*PI)] for x in(-.55,.55)]);o=obj('pg',v,[(i,n+i,n+i+1,i+1) for i in range(n-1)],[pa]);s=o.modifiers.new('s','SOLIDIFY');s.thickness=.025
    for y in(.68,-.68):
        o=lathe([(0,-.60),(.12,-.60),(.135,-.58),(.135,.58),(.12,.60),(0,.60)],(0,0,0),34,pa);o.rotation_euler=(0,PI/2,0);o.location=b2(np.array([(0,y,.0)]))[0]
        for q in(-1,1):o=lathe([(0,0),(.075,0),(.085,.03),(.06,.07),(.055,.13),(.085,.17),(.075,.23),(.03,.27),(0,.275)],(0,0,0),24,g if 0 else w);o.rotation_euler=(0,q*PI/2,0);o.location=b2(np.array([(q*.60,y,.0)]))[0];o=lathe([(.076,-.02),(.10,-.012),(.10,.012),(.076,.02)],(0,0,0),24,g);o.rotation_euler=(0,PI/2,0);o.location=b2(np.array([(q*.615,y,.0)]))[0]
    ink=M('ik1','#2c4a56' if not mp else '#4a3626',.9);z=.105
    if mp:
        rr=M('rd','#8a3226',.9);P=np.asarray(spl([(-.38,-.40,z),(-.20,-.12,z),(.02,-.24,z),(.24,.04,z)],44))
        for i in range(0,len(P)-3,6):tube(P[i:i+4],.013,rr)
        for a in(45,-45):c,s_=math.cos(math.radians(a)),math.sin(math.radians(a));tube([(.30-.085*c,.20-.085*s_,z),(.30+.085*c,.20+.085*s_,z)],.020,rr)
        for x,y,q in((-.32,-.02,.10),(-.22,.03,.13),(-.42,.02,.08)):tube([(x-q*.8,y-q*.5,z),(x,y+q*.6,z),(x+q*.8,y-q*.5,z)],.009,ink)
        ringZ((-.27,.33,z),.115,.009,ink);ext(np.array(star(4,.17,.035))+[-.27,.33],.02,ink,0,z);[tube([(x-.05,-.42,z),(x,-.39,z),(x+.05,-.42,z)],.007,ink) for x in(.14,.28,.42)]
    else:
        ringZ((0,.10,z),.33,.013,ink);ringZ((0,.10,z),.27,.007,ink)
        for i in range(5):a=PI/2+i*TAU/5;b=a+2*TAU/5;tube([(.27*math.cos(a),.10+.27*math.sin(a),z),(.27*math.cos(b),.10+.27*math.sin(b),z)],.009,ink)
        for i,l in enumerate((.36,.42,.30)):tube([(-l*.8,-.32-.065*i,z),(l*.8,-.32-.065*i,z)],.006,ink)
        o=lathe([(0,.05),(.08,.045),(.12,.02),(.125,0),(0,0)],(0,0,0),22,stn('#7a2c28',.6));o.rotation_euler=(-PI/2,0,0);o.location=b2(np.array([(.34,-.42,z)]))[0];ext(np.array(star(5,.065,.03))+[.34,-.42],.03,stn('#7a2c28',.6),.008,z+.05)
J['i-tp']=lambda:rot(grp(scr3),.05,-.30,.10);J['map']=lambda:rot(grp(lambda:scr3(1)),.05,-.26,.08)
def horn3():
    g=Gd();P=[(.84,.62,0),(.76,.04,.05),(.28,-.44,.08),(-.36,-.44,.05),(-.86,-.02,0)];hm=once('hrn',lambda:craft(M('hrn','#5c4130',.50,0,0,0,None,.4),'#5c4130',edge=.35,dark=.34,gb=.22,grain=9,mott=.42));horn(P,[.37,.275,.19,.125,.07],hm,60,28);C=np.asarray(spl(P,200));T=np.gradient(C,axis=0);T/=np.linalg.norm(T,axis=1)[:,None];R=np.asarray(spl([(q,i_*.25,0) for i_,q in enumerate([.37,.275,.19,.125,.07])],200))[:,0]
    R=np.interp(np.linspace(0,1,len(C)),np.linspace(0,1,5),[.37,.275,.19,.125,.07])
    for i,k,ex in((11,11,.034),(62,8,.026),(128,7,.022),(194,6,.020)):hug(C,R,i,k,ex,g)
    for f_ in(.30,.64):i=int(f_*len(C));ringZ((C[i][0]-T[i][1]*0,C[i][1]+R[i]+.05,0),.045,.016,g)
    i,j=int(.30*len(C)),int(.64*len(C));cord([(C[i][0],C[i][1]+R[i]+.06,0),(.30,.40,.06),(-.12,.50,.05),(C[j][0],C[j][1]+R[j]+.05,0)],.036,lth('#4a2e22'));tassel((C[j][0],C[j][1]-R[j]-.06,.02),.34,'#7c3a2c',g,.075)
J['i-horn']=horn3
def pouch3(c,gc,tc='#7c5a34'):
    g=Gd();l=lth(c,.70);n=120;a=np.arange(n)/n*TAU;pr=np.array([(0,-.84),(.40,-.84),(.64,-.74),(.78,-.50),(.78,-.22),(.64,.06),(.42,.28),(.30,.38),(.265,.44),(.32,.54),(.44,.68),(.50,.78),(.41,.75),(.25,.64),(0,.60)]);Y_=np.asarray(spl(np.c_[pr,np.zeros(len(pr))],80))[:,:2];S=[]
    for r,y in Y_:k=np.clip((y+.70)/1.1,0,1)*(1 if y<.45 else 1.3);w_=r*(1+.085*k*np.cos(a*11+.6*np.sin(y*5)));S.append(np.stack([w_*np.cos(a),y+.02*k*np.sin(a*11),w_*.92*np.sin(a)],1))
    loft(S,l,cap=False);cord([(.31*math.cos(t),.42,.29*math.sin(t)) for t in np.linspace(0,TAU*.98,26)],.036,clt(tc),6.);cord([(.10,.42,.30),(.20,.22,.52),(.14,-.02,.68)],.026,clt(tc));cord([(.10,.42,.30),(.30,.26,.46),(.36,.04,.60)],.026,clt(tc));knot((.11,.42,.32),.060,clt(tc));tassel((.14,-.06,.70),.18,tc,g,.045);tassel((.37,.0,.62),.18,tc,g,.045)
    ext(np.array(ng(40,.20))+[-.14,-.30],.05,g,.02,.735);ringZ((-.14,-.30,.765),.155,.012,g);ext(np.array(star(5,.115,.048))+[-.14,-.30],.05,g,.012,.755)
    for p,x,y in(((.60,-.80,.52),-1.3,.3),((.84,-.80,.20),-1.35,.9),((-.64,-.80,.54),-1.3,-.4)):o=rot(grp(lambda:Z.coinS(.20,.05)),x,y,0);o.location=b2(np.array([p]))[0]
J['bag']=lambda:pouch3('#6e4a30','#4f86b8');J['shop']=lambda:pouch3('#4c3a62','#b98a3c','#a8834a')
def lant():
    g=Gd();lathe([(0,-.94),(.44,-.94),(.48,-.88),(.42,-.80),(.38,-.76),(0,-.76)],(0,0,0),6,g,smooth=False);lathe([(0,.86),(.05,.84),(.10,.74),(.22,.64),(.42,.52),(.46,.46),(.38,.44),(0,.44)],(0,0,0),6,g,smooth=False);ringZ((0,.95,0),.10,.028,g)
    for k in range(6):a=k*TAU/6;tube([(.40*math.cos(a),-.78,.40*math.sin(a)),(.40*math.cos(a),.46,.40*math.sin(a))],.028,g);tube([(.40*math.cos(a),-.16,.40*math.sin(a)),(.40*math.cos(a+TAU/6),-.16,.40*math.sin(a+TAU/6))],.012,g)
    A_=once('fA',lambda:flame_m('#1f4468','#3f7099','#86b2cc',.30));B_=soft('#b4d2e2',.42)
    for x,h,w_,l,q in((-.12,.62,.13,-.05,1),(.13,.66,.13,.06,-1),(0,.98,.18,.0,1)):Z.tongue((x,-.70),h,w_,l,A_,.0,.25*q)
    Z.tongue((0,-.68),.44,.085,.0,B_,.12,.12)
def flame_m(c0,c1,c2,k):
    m=M('fm'+c0,c1,.6);n=m.node_tree;b=n.nodes['Principled BSDF'];lw=node(m,'ShaderNodeLayerWeight');lw.inputs['Blend'].default_value=.5;rp=node(m,'ShaderNodeValToRGB');q=rp.color_ramp.elements;q[0].position=0;q[0].color=(*srgb(c2),1);q[1].position=.95;q[1].color=(*(np.array(srgb(c0))*.6),1);z=q.new(.48);z.color=(*srgb(c1),1);n.links.new(lw.outputs['Facing'],rp.inputs[0]);n.links.new(rp.outputs[0],b.inputs['Emission Color']);n.links.new(rp.outputs[0],b.inputs['Base Color']);b.inputs['Emission Strength'].default_value=k;return m
J['soul']=lambda:rot(grp(lant),.12,.26,0)
def lock3():
    g=Gd();b=once('lkb',lambda:craft(M('lkb','#8a6c3e',.50,.75),'#8a6c3e',edge=.55,dark=.26,gb=.14,grain=20));P=np.array(spl([(-.58,.10),(-.62,-.40),(-.40,-.82),(0,-.94),(.40,-.82),(.62,-.40),(.58,.10),(0,.18)],80,True));ext(P,.36,b,.07);relief((P-[0,-.38])*.84+[0,-.38],.190,.016,g,True);t=np.linspace(0,PI,30);horn(np.concatenate([[(.36,.06,0)],np.stack([.36*np.cos(t),.40+.40*np.sin(t),0*t],1)[::4],[(-.36,.06,0)]]),[.080]*4,SI(),30,14);ext(np.array(ng(36,.17))+[0,-.30],.42,g,.02);k=M('kh3','#0a0806',.9);ext(np.array(ng(22,.062))+[0,-.27],.45,k,0);ext([(-.024,-.29),(.024,-.29),(.048,-.44),(-.048,-.44)],.45,k,0)
    for s in(-1,1):scroll((s*.38,-.12),.10,PI/2,s,.190,.018,g);scroll((s*.28,-.62),.085,-PI/2,-s,.190,.015,g)
J['lock']=lambda:rot(grp(lock3),.04,-.30,0)
def gear3():
    g=Gd();b=BR();P=[]
    for k in range(10):
        for d,r in((-13,.70),(-9,.94),(9,.94),(13,.70)):a=math.radians(k*36+d);P.append((r*math.cos(a),r*math.sin(a)))
    ext(P,.20,b,.04);lathe([(.40,-.13),(.62,-.13),(.64,-.10),(.64,.10),(.62,.13),(.40,.13)],(0,0,0),72,g).rotation_euler=(-PI/2,0,0);ringZ((0,0,.13),.52,.014,g)
    for k in range(5):a=k*TAU/5+PI/2;ext([(.10*math.cos(a)-.055*math.sin(a),.10*math.sin(a)+.055*math.cos(a)),(.10*math.cos(a)+.055*math.sin(a),.10*math.sin(a)-.055*math.cos(a)),(.44*math.cos(a)+.040*math.sin(a),.44*math.sin(a)-.040*math.cos(a)),(.44*math.cos(a)-.040*math.sin(a),.44*math.sin(a)+.040*math.cos(a))],.13,g,.02)
    lathe([(0,-.15),(.16,-.15),(.19,-.10),(.19,.10),(.16,.16),(.08,.19),(0,.19)],(0,0,0),40,g).rotation_euler=(-PI/2,0,0)
    for k in range(10):a=k*TAU/10;lathe([(0,.022),(.022,.012),(.026,0),(0,0)],(.80*math.cos(a),.80*math.sin(a),.10),10,g)
J['gear']=lambda:rot(grp(gear3),.05,-.34,0)
def sealSX():
    Z.seal('SX')
    for o in list(bpy.context.scene.objects):
        if o.type=='MESH' and o.data.materials and o.data.materials[0] and o.data.materials[0].name.startswith('bk'):o.data.materials[0]=cloud('#1a1428','#463a68',.0,1.6)
J['b-SX']=sealSX
J['coins3']=lambda:(K.pile(54,8),brl((.40,-.14,.66),.17,Z.jem('#38a8ff')),brl((-.50,-.24,.62),.15,Z.jem('#ff3a6a')))
def lowrank(i):
    # hai hạng đầu: huy hiệu đúc nổi hình sao, cùng một chất kim loại, không có mặt đen
    g=met(['#7f8894','#9a6440'][i],.50);f=met(['#565e69','#6e4630'][i],.62,edge=.30);R=.92;d=.18
    lathe([(0,-d*.4),(R,-d*.4),(R,d*.10),(R*.97,d*.52),(R*.86,d*.52),(R*.82,d*.18),(R*.80,d*.10),(0,d*.10)],(0,0,0),96,g).rotation_euler=(-PI/2,0,0);ext(np.array(ng(80,R*.80)),d*.30,f,.005,.0)
    for k in range(24 if i else 12):a_=k*TAU/(24 if i else 12);lathe([(0,.030),(.026,.016),(.032,0),(0,0)],(0,0,0),12,g).location=b2(np.array([(R*.915*math.cos(a_),R*.915*math.sin(a_),d*.50)]))[0]
    P=np.array(star(5,.62,.262));V_=np.concatenate([np.c_[P,np.full(10,.045)],[[0,0,.20]]]);obj('st',V_,[(k,(k+1)%10,10) for k in range(10)]+[tuple(range(9,-1,-1))],[g],smooth=False);ringZ((0,0,.05),.70,.016,g)
    if i:
        for k in range(5):a_=PI/2+PI/5+k*TAU/5;o=lathe([(0,.055),(.045,.035),(.062,0),(0,0)],(0,0,0),14,gm('#b0683a'));o.rotation_euler=(-PI/2,0,0);o.location=b2(np.array([(.50*math.cos(a_),.50*math.sin(a_),.05)]))[0]
for _i in range(2):J[f'h{_i}']=lambda i=_i:lowrank(i)
def gem3():
    # viên thạch anh tím mài giác, đặt trong ổ vàng bốn chấu, cùng chất với xu
    g=Gd();v=gm('#8a22e0',.10,.42);w=gm('#c060ff',.08,.50);n=8
    R=.80;S=[]
    a0=PI/n
    def rg(r,z,o=0):return [(r*math.cos(a0*o+k*TAU/n),r*math.sin(a0*o+k*TAU/n),z) for k in range(n)]
    T,C,Gi,Cu=rg(.40,.40,1),rg(.63,.25,0),rg(R,.02,1),[(0,0,-.62)]
    V_=np.array(T+C+Gi+Cu,float);F=[tuple(range(n))]
    fa=[];fb=[]
    for k in range(n):
        j=(k+1)%n;fa.append((k,n+j,j));fb.append((k,n+k,n+j)) if 0 else None
        fa+=[(k,n+k,2*n+k),(k,2*n+k,n+j)] if 0 else [(k,n+j,j) if 0 else (n+k,2*n+k,k)]
        fb+=[(k,2*n+k,n+j)];fb+=[(2*n+k,2*n+j,n+j)];fb+=[(2*n+k,3*n,2*n+j)]
    obj('gm0',V_,F+fa[1::2],[w],smooth=False);obj('gm1',V_,fa[0::2]+fb,[v],smooth=False)
    ringZ((0,0,.0),.845,.050,g);ringZ((0,0,-.10),.80,.040,g)
    for k in range(4):
        a_=PI/4+k*TAU/4;c,s_=math.cos(a_),math.sin(a_);tube(np.array(spl([(.80*c,.80*s_,-.16),(.93*c,.93*s_,.02),(.84*c,.84*s_,.17),(.70*c,.70*s_,.24)],20)),.055,g);o=lathe([(0,.055),(.045,.035),(.066,0),(0,0)],(0,0,0),14,g);o.rotation_euler=(-PI/2,0,0);o.location=b2(np.array([(.70*c,.70*s_,.25)]))[0]
J['gem']=lambda:rot(grp(gem3),.16,-.34,0)
def go3(n,px,spp):
    reset();_c.clear();s=setup(px,px,spp,(.16,.165,.19),film=True);J[n]();s.cycles.max_bounces=7;s.cycles.sample_clamp_indirect=3;s.cycles.sample_clamp_direct=6
    area((-3.0,4.2,3.6),(0,0,0),330,3.4,'#fff1dd');area((4.0,1.0,3.0),(0,0,0),70,3.2,'#cfdcf0');area((-1.0,-3.0,2.6),(0,0,0),26,3.0,'#c8b8d8');area((-3.2,1.6,-2.8),(0,0,0),190,2.2,'#a9bfe0');area((3.0,2.6,-2.6),(0,0,0),190,2.0,'#e8cfae')
    cam((0,.42,6.2),(0,0,0),24.5);s.render.image_settings.color_mode='RGBA';os.makedirs('/home/claude/forge/ico3',exist_ok=True);render(f'/home/claude/forge/ico3/{n}.png')
if __name__=="__main__":
    L=list(J) if len(A3)<2 or A3[1]=='all' else A3[1].split(',');px=int(A3[2]) if len(A3)>2 else 256;sp=int(A3[3]) if len(A3)>3 else 64
    for n in L:
        try:go3(n,px,sp)
        except Exception as e:import traceback;print('LOI',n);traceback.print_exc()
