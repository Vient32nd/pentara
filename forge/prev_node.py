import sys,importlib;sys.path.insert(0,'/home/claude/forge/lib');sys.path.insert(0,'/home/claude/forge/heroes')
from kit import *
name,nodes,W=sys.argv[1],sys.argv[2].split(','),int(sys.argv[3]) if len(sys.argv)>3 else 520
import time;m=importlib.import_module(name);b=Body(m.SEX,**getattr(m,'BODY',{}));reset();setup(W,W,10,(.035,.03,.05));D='/home/claude/forge/out/'+name;P,M,ND=m.build(b,D)
Q=[];off=0
for i,n in enumerate(nodes):
    q=[p for p in P if isinstance(p.w,str) and p.w=='@'+n]
    lo=np.min([p.v.min(0) for p in q],0);hi=np.max([p.v.max(0) for p in q],0);s=1.7/max(hi-lo);c=(lo+hi)/2
    for p in q:p.v=(p.v-c)*s+np.array([off,1.0,0]);p.w='chest'
    off+=2.0;Q+=q;print(n,'tris',sum(len(p.t) for p in q),lo.round(2),hi.round(2))
G=merge(b,Q,{});place(G,M);k=(off-2)/2
area([1.7+k,2.9,2.8],[k,1.1,0],160,1.2,'#fff2e6');area([-2.2,2.4,-2.0],[k,1.2,0],380,1.2,'#ff8a3a');area([2.2+2*k,1.6,-2.2],[k,1.1,0],300,1.1,'#6a8aff');area([k,.6,3.4],[k,.9,0],40,2,'#ffffff')
ims=[]
for v,(e,) in dict(a=([1.0,.35,1.0],),b=([.12,.12,1.],)).items():
    e=np.array(e);e=e/np.linalg.norm(e)*(4.6+off*.9);cam([k+e[0],1.0+e[1],e[2]],[k,1.0,0],24);p=f'/tmp/pn_{v}.png';render(p);ims.append(p)
from PIL import Image
I=[Image.open(p) for p in ims];c=Image.new('RGB',(sum(i.width for i in I),I[0].height));x=0
for i in I:c.paste(i,(x,0));x+=i.width
c.save('/tmp/pn.png')
