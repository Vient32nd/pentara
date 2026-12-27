import sys;sys.path.insert(0,'/home/claude/forge/lib')
from human import *;from scene import *
sex=sys.argv[1];h=human(sex);reset();setup(700,840,48,(.10,.11,.15));T='/home/claude/forge/tex_'+h['src']+'/'
if sex=='F':
    import os
    if not os.path.exists(T):os.system('python3 /home/claude/forge/tex.py '+h['src'])
import glob
def ft(k):
    g=[x for x in sorted(glob.glob(T+'*.png')) if k in x and not any(z in x for z in('_nml','_spe','_out','Matcap'))];return g[0]
F=h['m']['Face'];mats=[]
for n in F['mats']:
    if 'FaceBrow' in n:m=tex_mat(n,ft('FaceBrow'),.8,.1,True)
    elif 'Mouth' in n:m=tex_mat(n,ft('FaceMouth'),.4)
    elif 'EyeIris' in n:m=tex_mat(n,ft('EyeIris'),.05,.6,True,emit=.25,coat=1)
    elif 'EyeHighlight' in n:m=tex_mat(n,ft('EyeHighlight'),.2,.1,True,emit=2)
    elif 'EyeWhite' in n:m=tex_mat(n,ft('EyeWhite'),.3)
    elif 'Eyelash' in n:m=tex_mat(n,ft('FaceEyelash'),.8,.1,True)
    elif 'Eyeline' in n:m=tex_mat(n,ft('FaceEyeline'),.8,.1,True)
    elif 'EyeExtra' in n:m=None
    else:m=tex_mat(n,ft('Face_00_') if 0 else [x for x in sorted(glob.glob(T+'*Face_00.png'))][0],.42,.35,sss=.25)
    mats.append(m or tex_mat(n,ft('EyeHighlight'),alpha=True))
ex=[i for i,n in enumerate(F['mats']) if 'EyeExtra' in n]
k=~np.isin(F['mi'],ex)
obj('face',F['v'],F['t'][k],mats,F['mi'][k],F['tuv'][k])
B=h['m']['Body'];bm=[]
for n in B['mats']:
    if 'SKIN' in n:bm.append(tex_mat(n,[x for x in sorted(glob.glob(T+'*Body_00.png'))][0],.45,.35,sss=.2))
    else:bm.append(None)
k=np.isin(B['mi'],[i for i,x in enumerate(bm) if x]);obj('body',B['v'],B['t'][k],[x or bm[0] for x in bm],B['mi'][k],B['tuv'][k])
H=h['m']['Hair001'];hm=[tex_mat(n,[x for x in sorted(glob.glob(T+'*HAIR*.png')+glob.glob(T+'*Hair_00.png'))][0],.35,.5,True,nml=[x for x in sorted(glob.glob(T+'*Hair_00_nml.png'))][0],aniso=.7) for n in H['mats']]
obj('hair',H['v'],H['t'],hm,H['mi'],H['tuv'])
y=h['j']['head'][1]+.09
area([1.2,y+1.2,1.8],[0,y,0],60,.8,'#fff0e0');area([-1.6,y+.6,-1.2],[0,y,0],110,.6,'#8fb0ff');area([1.5,y+.3,-1.4],[0,y,0],70,.6,'#ffb070');area([-1.5,y,2],[0,y,0],10,2,'#c0d0ff')
if sys.argv[2]=='head':cam([.95,y+.06,1.75],[0,y-.02,0],13)
else:cam([1.6,1.15,5.2],[0,.95,0],22)
render(sys.argv[3])
