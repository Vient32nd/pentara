import sys,importlib;sys.path.insert(0,'/home/claude/forge/lib');sys.path.insert(0,'/home/claude/forge/heroes')
from kit import *
import forge,asm
def go(name,lod=.62,ao=True):
    t=time.time();forge.setlod(lod);import common;common.HID[0]=name;m=importlib.import_module(name);b=Body(m.SEX,**getattr(m,'BODY',{}));reset();D='/home/claude/forge/out/'+name;asm.REG.clear();P,M,ND=m.build(b,D);common.hatfit(b,P)
    if 'trimc' not in M:M['trimc']=asm.pmat('trimc',asm.REG['gold']['c'],.45,.50,bump=.45,bscale=620)
    G=merge(b,P,ND)
    if ao:vao(G)
    # morph cho mặt
    f=m.FACE if hasattr(m,'FACE') else None
    n=export(b,G,M,ND,D,getattr(m,'META',{}));print(name,'tris',n,round(time.time()-t,1),'s',{str(k):len(d['t']) for k,d in G.items()})
if __name__=='__main__':
    for n in sys.argv[1].split(','):go(n)
