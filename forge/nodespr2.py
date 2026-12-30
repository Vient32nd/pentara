"""chụp riêng một món (vũ khí, đồ bay quanh, vầng sáng) của tướng, nền trong suốt, để dán vào biểu tượng
nodespr.py <id> <nút,nút> <tên ảnh> [xoay z độ] [xoay y độ] [mẫu]  -> /home/claude/cards/spr/<tên>.png"""
import sys,importlib,os;sys.path.insert(0,'/home/claude/forge/lib');sys.path.insert(0,'/home/claude/forge/heroes')
from kit import *
import run
def go(name,nodes,out,rz=0,ry=0,rx=0,spp=24,W=512):
    m=importlib.import_module(name);b=Body(m.SEX,**getattr(m,'BODY',{}));reset();setup(W,W,spp,(.20,.23,.30));D='/home/claude/forge/out/'+name;os.makedirs(D,exist_ok=True);P,M,ND=m.build(b,D);N=set('@'+n for n in nodes.split(','));Q=[p for p in P if isinstance(p.w,str) and p.w in N];V=np.vstack([p.v for p in Q]);R=rotz(math.radians(rz))@rotx(math.radians(rx))@roty(math.radians(ry));c=(V.min(0)+V.max(0))/2;U=(V-c)@R.T;c2=(U.min(0)+U.max(0))/2;k=1.86/max(np.ptp(U[:,0]),np.ptp(U[:,1]))
    for p in Q:p.v=((p.v-c)@R.T-c2)*k+[0,1,0];p.w='hips'
    if 'trimc' not in M:M['trimc']=asm.pmat('trimc',asm.REG['gold']['c'],.45,.50)
    G=merge(b,Q,{});place(G,M);L=getattr(m,'LIGHT',('#fff2e6','#a070ff','#ff5a70'))
    area([1.7,2.9,2.8],[0,1,0],160,1.4,L[0]);area([-2.4,2.2,-1.6],[0,1,0],420,1.4,L[1]);area([2.2,.2,-2.0],[0,1,0],320,1.2,L[2]);area([-1.8,1.4,3.],[0,1,0],70,2.4,'#e0e8ff')
    s=bpy.context.scene;s.render.film_transparent=True;s.render.image_settings.color_mode='RGBA';cam([0,1,7.2],[0,1,0],16);os.makedirs('/home/claude/cards/spr',exist_ok=True);render(f'/home/claude/cards/spr/{out}.png')
import asm
for a in [('lacviet','orb1','lvb',0,-110,52),('lacviet','orb0','lvb2',0,115,48),('lacviet','weapon','lvw',0,0,0),('auco','orb0','aue',12,0,8),('auco','lac0','aub',0,-110,52),('auco','lac1','aub2',0,115,48),('auco','weapon','auw',0,0,0),('auco','halo','auh',0,0,0),('thessaly','orb1','thf',0,0,0),('thessaly','orb0','thf2',0,0,0),('thessaly','weapon','thw',0,0,0),('thessaly','wingL','thl',0,0,0),('thessaly','wingR','thr',0,0,0),('thessaly','halo','thh',0,0,0)]:go(*a)
for a in [('lucien','weapon','luw',0,0,0),('lucien','weapon2','luc',0,20,28),('lucien','orb0','luo',0,0,28),('soren','weapon','sow',0,0,0),('soren','orb0','soo',0,0,0)]:go(*a)
for a in [('ilaria','weapon','ilw',0,0,0),('ilaria','orb0','ilo',0,0,0),('kai','weapon','kaw',0,0,0),('kai','orb1','kao',0,0,0)]:go(*a)
for a in [('bao','orb0','bao',0,0,0),('quill','weapon','quw',0,0,0),('quill','orb0','quo',0,0,0),('rowena','weapon','row',0,0,0),('rowena','orb0','roo',0,0,0)]:go(*a)
for a in [('lysander','weapon','lyw',0,0,0),('lysander','orb0','lyo',0,0,0),('selene','weapon','sew',0,0,0),('selene','orb0','seo',0,0,0),('rosalind','weapon','row5',0,0,0),('rosalind','orb1','roo5',0,0,0),('zane','weapon','zaw',0,0,0),('zane','orb0','zao',0,0,0),('nadia','weapon','naw',0,0,0),('nadia','orb0','nao',0,0,0)]:go(*a)
for a in [('emeric','weapon','emw',0,0,0),('emeric','orb0','emo',0,0,0),('amara','weapon','amw',0,0,0),('amara','orb0','amo',0,0,0),('hector','weapon','hew',0,0,0),('hector','orb0','heo',0,0,0),('odessa','weapon','odw',0,0,0),('odessa','orb0','odo',0,0,0),('linnea','weapon2','liw',0,0,0),('linnea','orb0','lio',0,0,0)]:go(*a)
for a in [('severin','weapon','svw',0,0,0),('severin','orb0','svo',0,0,0),('cassius','weapon','csw',0,0,0),('cassius','orb0','cso',0,0,0),('thalia','weapon','tlw',0,0,0),('thalia','orb1','tlo',0,0,0),('barnaby','weapon','bnw',0,0,0),('barnaby','orb1','bno',.15,.75,.55),('ottilie','weapon','otw',0,0,0),('ottilie','orb1','oto',0,0,0)]:go(*a)
for a in [('gaspard','weapon','gpw',0,0,0),('gaspard','orb2','gpo',0,.0,.25),('quentin','weapon','qtw',0,0,0),('quentin','orb1','qto',0,0,0),('ingrid','weapon','igw',0,0,0),('ingrid','orb1','igo',0,0,0),('barth','weapon','btw',0,1.2,.2),('barth','orb0','bto',0,0,0),('orsolya','weapon','osw',0,0,0),('orsolya','orb0','oso',0,0,0)]:go(*a)
for a in [('finn','weapon','fiw',0,0,0),('finn','orb0','fio',0,-82,10),('aub','weapon','aubw',0,0,0),('aub','orb0','aubo',0,0,0),('meli','weapon','mew',0,0,0),('meli','orb0','meo',0,-48,34),('lenore','weapon','lew',0,.5,.2),('lenore','orb1','leo',0,0,0),('auguste','weapon','agw',0,.25,.1),('auguste','orb0','ago',0,0,0)]:go(*a)
for a in [('thad','weapon','thw',0,0,0),('thad','orb1','tho',0,25,10),('cosima','weapon','cmw',0,0,0),('cosima','orb1','cmo',0,0,18),('phil','weapon','phw',0,0,0),('phil','orb2','pho',0,15,10),('leon','weapon','lnw',0,0,0),('leon','orb0','lno',0,-80,5),('jasper','weapon','jaw',0,0,0),('jasper','orb0','jao',0,-55,-15)]:go(*a)
