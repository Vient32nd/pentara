import sys,importlib,os;sys.path.insert(0,'/home/claude/forge/lib');sys.path.insert(0,'/home/claude/forge/heroes')
from kit import *
import json,cv2,asm
CI={'rhen':('#4db8ff','#ffe2a0'),'grumak':('#4dffa0','#c8b48a'),'thorne':('#8dff5a','#ffd1f0'),'seiran':('#5dfff0','#eafffb'),'axiom':('#2fa8ff','#ff2638'),'ignara':('#ff7a2a','#ffd05a'),'tuyet':('#8fdcff','#ffffff'),'umbra':('#2effd5','#4a7aff'),'vesper':('#b14bff','#ffd76a'),'valdemar':('#d13bff','#ff2458'),'voltar':('#ffe14a','#6fa8ff'),'tamae':('#ff9a4a','#ff4a8a'),'kairon':('#4dffe8','#ffcf6a'),'ozrath':('#ff3df2','#8a5bff'),'astraea':('#ffd76a','#8fa0ff'),'drake':('#9fc0ff','#ffffff'),'arden':('#8f5bff','#e6b0ff'),'damien':('#ff3524','#ffb06a'),'grace':('#ffe2a0','#9fd8ff'),'felix':('#dcff3d','#8a3dff'),'equinox':('#ffc24a','#7f9bff')}
def hx(h):h=h.lstrip('#');return np.array([int(h[i:i+2],16)/255 for i in(0,2,4)])
def swayf(P,w,s1,s2,s3,T=2.2):
    mx=lambda a,b,t:a+(b-a)*t;h=np.minimum(w,1.6);A1,A2,A3=s1[:3],s2[:3],s3[:3];d=np.where(h<.5,A1*h*1.55,np.where(h<1,mx(A1*.775,A2*1.02,(h-.5)*2),mx(A2*1.02,A3*1.5,np.minimum(1,(h-1)*1.7))));g=s1[3];x,y,z=P[:,0:1],P[:,1:2],P[:,2:3]
    an=np.arctan2(x,z+.02);r1=s2[3]*w;p=T*(1.7+g*2.2);d=d+np.concatenate([z*r1,0*x,-x*r1],1);a1=np.sin(p-y*5.2+an*2);a2=np.sin(p*1.63-y*9+an*5+1.3);a3=np.sin(p*2.9-y*15+an*9);l=np.hypot(x+1e-4,z+2e-4);ox,oz=(x+1e-4)/l,(z+2e-4)/l;am=(.010+.030*g)*w;tn=a1*.62+a2*.30+a3*.13*(.3+g);q=(a2*.45+a1*.25)*am
    d=d+np.concatenate([ox*tn*am+oz*q,(a1*.22+a3*.10)*am,oz*tn*am-ox*q],1);k=np.where((d[:,2:3]<0)&(y<1.06),mx(1.,.28,smooth(.03,.13,z)),1.);d[:,2:3]*=k;return d*(w>.002)
import re
CLO=re.compile(r'^(aodai|brocade|cape|cloth|coat|day|night|gown|harl2?|ivory|kimono|lime|lining|satin2?|scarf|silk|viol|white|rag|red|wing|lace)$');SLK=re.compile(r'^(aodai|gown|harl2?|lining|satin2?|silk|brocade|day|night|kimono)$')
def softmat(name,m):
    """vải trong ảnh thẻ: nhám, có lông tơ, nếp nhăn mịn, không còn bóng như nhựa"""
    if not CLO.match(name):return
    n=m.node_tree;b=next(x for x in n.nodes if x.type=='BSDF_PRINCIPLED')
    if b.inputs['Metallic'].default_value>=.8:return
    sk=bool(SLK.match(name));b.inputs['Metallic'].default_value=min(b.inputs['Metallic'].default_value,.05);b.inputs['Roughness'].default_value=.55 if sk else .86;b.inputs['Specular IOR Level'].default_value=.35 if sk else .18;b.inputs['Coat Weight'].default_value=0;b.inputs['Sheen Weight'].default_value=.30 if sk else .42;b.inputs['Sheen Roughness'].default_value=.45
    for l in list(b.inputs['Roughness'].links)+list(b.inputs['Normal'].links):n.links.remove(l)
    t=n.nodes.new('ShaderNodeTexCoord');mp=n.nodes.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(20,20,7);z=n.nodes.new('ShaderNodeTexNoise');z.inputs['Scale'].default_value=1.;z.inputs['Detail'].default_value=4.;z.inputs['Distortion'].default_value=.6;w=n.nodes.new('ShaderNodeTexNoise');w.inputs['Scale'].default_value=900.;b1=n.nodes.new('ShaderNodeBump');b1.inputs['Strength'].default_value=.55;b1.inputs['Distance'].default_value=.006 if sk else .009;b2=n.nodes.new('ShaderNodeBump');b2.inputs['Strength'].default_value=.10 if sk else .28;b2.inputs['Distance'].default_value=.0006
    L=n.links;L.new(t.outputs['Object'],mp.inputs['Vector']);L.new(mp.outputs['Vector'],z.inputs['Vector']);L.new(t.outputs['Object'],w.inputs['Vector']);L.new(z.outputs['Fac'],b1.inputs['Height']);L.new(w.outputs['Fac'],b2.inputs['Height']);L.new(b1.outputs['Normal'],b2.inputs['Normal']);L.new(b2.outputs['Normal'],b.inputs['Normal'])
def posed(b,G,dump):
    """đưa lưới về tư thế lấy từ hoạt ảnh trong game"""
    M4=lambda e:np.array(e,float).reshape(4,4).T
    S=np.stack([M4(dump['S'][n]) if n in dump['S'] else np.eye(4) for n in JN]);sw=np.array(dump['sw']);out={}
    for k,d in G.items():
        d=dict(d);v=d['v']
        if '|' in k:
            nd=k.split('|')[0]
            if nd not in dump['N']:continue
            X=M4(dump['N'][nd]);p=X[:3,3]
            if nd.startswith('orb') and abs(p[0])<.52 and p[2]>-.2:continue
            v=v@X[:3,:3].T+p
        else:
            q=np.einsum('bij,nj->nbi',S[:,:3,:3],v)+S[None,:,:3,3];v0=v;v=np.einsum('nb,nbi->ni',d['w'],q);w=d['sway'][:,None];v=v+swayf(v0,w,sw,np.array(dump['s2']),np.array(dump['s3']))
        d['v']=v;out[k]=d
    return out
def go(name,spp=24,only=None):
    t=time.time();OUT=f'/home/claude/forge/artout/{name}/';os.makedirs(OUT,exist_ok=True);dump=json.load(open(f'/home/claude/forge/out/{name}/pose.json'));m=importlib.import_module(name);b=Body(m.SEX,**getattr(m,'BODY',{}));reset();setup(600,800,spp,(.035,.03,.05),film=True);D='/home/claude/forge/out/'+name
    P,M,ND=m.build(b,D)
    if 'trimc' not in M:M['trimc']=asm.pmat('trimc',asm.REG['gold']['c'],.45,.50,bump=.45,bscale=620)
    for k_,m_ in M.items():softmat(k_,m_)
    G=merge(b,P,ND);place(posed(b,G,dump),M);bpy.context.scene.render.image_settings.color_mode='RGBA';print(name,'build',round(time.time()-t,1),flush=True)
    L=getattr(m,'LIGHT',('#fff2e6','#a070ff','#ff5a70'));H=dump['W']['head'];cx,cy,cz=H[0],dump['W']['chest'][1],dump['W']['chest'][2]
    area([cx+1.7,cy+1.7,cz+2.8],[cx,cy-.1,cz],135,1.1,L[0]);area([cx-2.2,cy+1.2,cz-2.0],[cx,cy,cz],560,1.1,L[1]);area([cx+2.3,cy+.5,cz-2.1],[cx,cy,cz],460,1.,L[2]);area([cx-2.6,cy,cz+2.2],[cx,cy-.2,cz],30,2.2,L[1]);area([cx,cy-1.5,cz+2.0],[cx,cy-.4,cz],20,1.8,L[2])
    K=dict(tuyet=.62,kairon=.82,astraea=.86,seiran=.85,grace=.72,drake=.86,equinox=.9).get(name,1.)
    for o in bpy.data.objects:
        if o.type=='LIGHT':o.data.energy*=K
    C=np.array(dump['cam']);A_=np.array(dump['at']);f=dump['fov'];s=bpy.context.scene;h=lambda n:np.array(dump['W'][n])
    def shot(tag,cam_,at,fov,W,Hh):
        if only and tag not in only:return
        s.render.resolution_x=W;s.render.resolution_y=Hh;c=cam(list(cam_),list(at),fov);render(OUT+tag+'.png');bpy.data.objects.remove(c,do_unlink=True)
    TOP=dict(vesper=.50,thorne=.56,voltar=.46,astraea=.46,ozrath=.42,tamae=.44,grumak=.44,seiran=.38,tuyet=.42,drake=.44,arden=.44,damien=.44,grace=.44,felix=.40,equinox=.54);y1=H[1]+TOP.get(name,.36);y0=(h('knL')[1]+h('knR')[1])/2*.55;at=np.array([A_[0]+cx*.6,(y0+y1)/2,A_[2]]);cp=C+[0,.02,0];dd=np.linalg.norm((cp-at)*[1,0,1]);shot('f',cp,at,math.degrees(2*math.atan((y1-y0)/2/dd))*1.03,600,800)
    hd=h('head')+[0,.085,.0];d0=nrm((C-A_)*[1,.15,1]);big=1.35 if name=='grumak' else 1.
    shot('b',hd+[0,-.12*big,0]+d0*2.4*big+[0,.03,0],hd+[0,-.12*big,0],23,330,440)
    shot('0',hd+[0,.0,0]+d0*1.7*big+[0,.02,0],hd+[0,.015,0],19 if big==1 else 21,330,440)
    ch=h('chest')+[0,-.10,0];shot('1',ch+d0*2.6*big+[0,.02,0],ch,22 if big==1 else 24,330,440)
    for tag,S in(('2','L'),('3','R')):
        c=(h('el'+S)*.46+h('ha'+S)*.42+h('sh'+S)*.12);k=1 if S=='L' else -1;dd=nrm(np.array([k*.80,.20,1.]));shot(tag,c+dd*2.3*big,c,16 if big==1 else 21,330,440)
    lg=(h('knL')+h('knR'))/2+[0,-.05,0];shot('4',lg+nrm(np.array([.45,.05,1.]))*3.2,lg,25,330,440)
    print(name,'xong',round(time.time()-t,1),'s',flush=True)
if __name__=='__main__':go(sys.argv[1],int(sys.argv[2]) if len(sys.argv)>2 else 24,sys.argv[3].split(',') if len(sys.argv)>3 else None)
