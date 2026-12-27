import sys,importlib;sys.path.insert(0,'/home/claude/forge/lib');sys.path.insert(0,'/home/claude/forge/heroes')
from kit import *
POSE=None
IDLE=dict(hips=(0,.12,0),spine=(0,-.12,0),shR=(.1,0,-.27),elR=(-.5,0,0),shL=(.1,0,.27),elL=(-.42,0,0),thR=(-.05,0,-.09),thL=(-.05,0,.09),knR=(.12,0,0),knL=(.12,0,0),foR=(-.07,0,0),foL=(-.07,0,0))
def go(name,views,spp=24,W=600,H=800,tag=''):
    t=time.time();import common;common.HID[0]=name;m=importlib.import_module(name);b=Body(m.SEX,**getattr(m,'BODY',{}));reset();setup(W,H,spp,getattr(m,'BG',(.035,.03,.05)));D='/home/claude/forge/out/'+name;P,M,ND=m.build(b,D);common.hatfit(b,P);P=[p for p in P if not(isinstance(p.w,str) and p.w[0]=='@' and (ND or {}).get(p.w[1:],{}).get('hide'))];tb=time.time()-t;G=merge(b,P,ND);nt=sum(len(d['t']) for d in G.values());place(nodeplace(b,G,ND,POSE if POSE else None),M);print(name,'tris',nt,'build',round(tb,1),{k:len(d['t']) for k,d in G.items()})
    y=1.;hy=b.j['head'][1]+.07;L=getattr(m,'LIGHT',('#fff2e6','#a070ff','#ff5a70'))
    area([1.7,2.9,2.8],[0,1.1,0],120,1.2,L[0]);area([-2.2,2.4,-2.0],[0,1.2,0],480,1.2,L[1]);area([2.2,1.6,-2.2],[0,1.1,0],380,1.1,L[2]);area([-2.4,1.2,2.4],[0,1,0],26,2.4,'#a8b0ff');area([0,.1,2.2],[0,.8,0],12,2,'#ffd0a0')
    out=[]
    for v in views:
        s=bpy.context.scene
        if v=='full':cam([1.5,1.25,5.4],[0,.97,0],24)
        elif v=='front':cam([0,1.1,5.6],[0,.97,0],24)
        elif v=='wide':cam([1.3,1.25,6.4],[0,1.05,0],27)
        elif v=='back':cam([-1.6,1.4,-5.4],[0,.97,0],24)
        elif v=='side':cam([5.6,1.2,.2],[0,.97,0],24)
        elif v=='bust':cam([.75,hy-.02,2.4],[0,hy-.20,0],22)
        elif v=='head':cam([.62,hy+.02,1.55],[0,hy-.03,0],16)
        elif v=='legs':cam([1.1,.75,2.7],[0,.45,0],22)
        elif v=='torso':cam([.6,1.35,2.2],[0,1.22,0],22)
        p=f'/tmp/{name}_{v}{tag}.png';render(p);out.append(p)
    return out
if __name__=='__main__':
    import os;POSE=IDLE if os.environ.get('POSE') else None
    n=sys.argv[1];v=sys.argv[2].split(',');spp=int(sys.argv[3]) if len(sys.argv)>3 else 24;W=int(sys.argv[4]) if len(sys.argv)>4 else 600;ps=go(n,v,spp,W,int(W*4/3));from PIL import Image
    ims=[Image.open(p) for p in ps];c=Image.new('RGB',(sum(i.width for i in ims),ims[0].height));x=0
    for i in ims:c.paste(i,(x,0));x+=i.width
    c.save(f'/tmp/{n}.png')
