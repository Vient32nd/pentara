"""Tranh thẻ kiểu splash: nền tối có chiều sâu, tướng nổi bật.  python3 splash.py id,id|all [sb01234]"""
import sys,os,json,numpy as np,cv2
sys.path.insert(0,'/home/claude/cards');import comp,fin
from PIL import Image
OUT=os.environ.get('OUT','/home/claude/cards/sp/');os.makedirs(OUT,exist_ok=True)
hx=lambda h:np.array([int(h[i:i+2],16) for i in(1,3,5)],float)
def mix(a,b,k):v=hx(a)*(1-k)+hx(b)*k;return '#%02x%02x%02x'%tuple(int(round(x)) for x in v)
def mood(i,extra=None):
    m=json.load(open(comp.D+f'{i}/m.json'));g={**comp.G0,**m.get('g',{})};c1,c2=m['c1'],m['c2'];o={}
    o['bgx']=min(g['bgx']*.44,.20);o['bgs']=.42;o['bgt']=mix('#33496e',c1,.22);o['bgk']=.62;o['bgb']=max(g['bgb'],7)
    o['glow']=g['glow']*.42;o['gc']=mix(g['gc'] or c1,'#9fb2cc',.45);o['gr']=.36
    o['ray']=g['ray']*.7;o['fog']=.16;o['fc']=mix(c1,'#1a2436',.5);o['vig']=.95;o['emb']=26
    o['c1']=mix(g['c1'] or c1,'#ffffff',.22);o['c2']=mix(g['c2'] or c2,'#dfe8ff',.25);o['r1']=g['r1']*.92;o['r2']=g['r2']*.92;o['u']=g['u']*.55
    o['k']=g['k']*1.04;o['d']=g['d']*.82;o['e']=g['e']*.92;o['fx']=g['fx']*.62;o['fq']=g['fq']*.55;o['sat']=.94;o['con']=1.12;o['paint']=.62
    if i.split('/')[0] in V2 and '/' not in i:o.update(bgx=.17,bgs=.70,bgt=c1,bgk=.42,bgb=8,glow=g['glow']*.55,gc=mix(c1,'#ffffff',.05),r1=g['r1']*.80,r2=g['r2']*.80,k=g['k']*.98,fx=.80,fq=g['fq']*.8,sat=1.04,con=1.12,fog=.10,vig=1.05,emb=40,u=g['u']*.8)
    if i in V2:
        q=float(hx(c1)@np.array([.3,.6,.1])/255);v=float(np.clip((q-.45)/.35,0,1));o['fx']*=1-.42*v;o['glow']*=1-.45*v;o['bgx']*=1-.35*v;o['fq']*=1-.4*v
    if i in('theron','paradox','auren','helianthe','erebus','lumen'):o['bgx']*=.8;o['fx']=min(1.,o['fx']*1.15)
    if i=='alaric':o.update(bgx=.78,bgs=1.,bgt=None,bgk=0,bgb=1.2,glow=.05,ray=0,fog=0,vig=.55,emb=18,sat=1.02,con=1.10,paint=.7)
    if i in('evander','caelan','orion','bodhi'):o.update(bgx=dict(evander=.42,caelan=.42,orion=.36,bodhi=.34)[i],bgs=1.05,bgt=None,bgk=0,bgb=2.2,glow=.12,ray=.05,fog=.05,vig=.8,emb=26,sat=1.06,con=1.12,paint=.6)
    if i in('lacviet','auco','thessaly','lucien','soren','ilaria','kai','bao','quill','rowena','lysander','selene','rosalind','zane','nadia','emeric','amara','hector','odessa','linnea','severin','cassius','thalia','barnaby','ottilie','gaspard','quentin','ingrid','barth','orsolya','finn','aub','meli','lenore','auguste','thad','cosima','phil','leon','jasper','corne','horatio','rosalba','tamsin','octavio','everard','winifred','noelle','desmond','rainer'):o.update(bgx=dict(lacviet=.62,auco=.46,thessaly=.55,lucien=.5,soren=.6,ilaria=.55,kai=.6,bao=.55,quill=.55,rowena=.5,lysander=.55,everard=.52,winifred=.52,noelle=.52,desmond=.52,rainer=.52,corne=.52,horatio=.52,rosalba=.52,tamsin=.52,octavio=.52,thad=.52,cosima=.52,phil=.52,leon=.52,jasper=.52,finn=.52,aub=.52,meli=.52,lenore=.52,auguste=.52,gaspard=.52,quentin=.52,ingrid=.52,barth=.52,orsolya=.52,severin=.52,cassius=.52,thalia=.52,barnaby=.52,ottilie=.52,emeric=.52,amara=.52,hector=.52,odessa=.52,linnea=.52,selene=.5,rosalind=.5,zane=.55,nadia=.5)[i],bgs=1.05,bgt=None,bgk=0,bgb=1.6,glow=.10,ray=.04,fog=.04,vig=.75,emb=26,sat=1.06,con=1.10,paint=.6)
    o.update(TH.get(i.split('/')[0],{}).get('mood',{}));o.update(extra or {});return o
V2=set('theron paradox auren helianthe erebus lumen alaric bram wren hugo ivy dorian odile zephyra caspian isadora leopold vivienne alistair lucinda ragnar eleanora cornelius brynhild malachai ondine rowan bastian juno nerissa regina vesta edmund ravenna archer silvan lorelei marisol ezra jaxon brannoc ambrose kane cassian astoria cordelia lucan odette maren celestine gideon sabine cyrus scarlett dunmore ethan cerberus medusa wukong isolde yama'.split())
def grade(x):
    x=np.clip(x,0,1).astype(np.float32);l=(x@np.array([.30,.59,.11],np.float32))[...,None]
    sh=np.clip(1-l*2.2,0,1);hi=np.clip(l*1.8-.9,0,1);x=x+sh*np.array([-.012,.000,.016],np.float32)+hi*np.array([.020,.010,-.014],np.float32)
    x=x*(.90+.10*np.clip(l*3,0,1));return np.clip(x,0,1)
def save(p,a,q=86):Image.fromarray((np.clip(a,0,1)*255+.5).astype(np.uint8),'RGB').save(p,'WEBP',quality=q,method=6)
# (cỡ đầu, y đầu, x đầu) trong thẻ 2:3
S=dict(rowan=(0.08, 0.42, 0.52),bastian=(0.082, 0.38, 0.5),juno=(0.076, 0.4, 0.5),nerissa=(0.08, 0.36, 0.5),regina=(0.078, 0.36, 0.5),vesta=(0.076, 0.4, 0.52),edmund=(0.078, 0.38, 0.52),ravenna=(0.076, 0.4, 0.5),archer=(0.08, 0.42, 0.52),silvan=(0.078, 0.38, 0.52),lorelei=(0.064, 0.42, 0.5),marisol=(0.064, 0.42, 0.5),auren=(0.056, 0.42, 0.5),bram=(0.078, 0.38, 0.52),nell=(0.084, 0.36, 0.5),piers=(0.08, 0.42, 0.52),wren=(0.076, 0.4, 0.52),hugo=(0.082, 0.38, 0.5),ivy=(0.08, 0.36, 0.5),dorian=(0.08, 0.42, 0.52),odile=(0.078, 0.36, 0.5),magnus=(0.082, 0.38, 0.5),zephyra=(0.088, 0.36, 0.5),caspian=(0.082, 0.38, 0.5),isadora=(0.076, 0.4, 0.5),leopold=(0.082, 0.38, 0.5),vivienne=(0.076, 0.4, 0.5),alistair=(0.078, 0.38, 0.5),lucinda=(0.064, 0.42, 0.5),ragnar=(0.082, 0.38, 0.5),eleanora=(0.08, 0.36, 0.5),cornelius=(0.078, 0.38, 0.52),brynhild=(0.064, 0.42, 0.5),malachai=(0.066, 0.42, 0.5),ondine=(0.064, 0.42, 0.5),lumen=(0.058, 0.44, 0.5),paradox=(0.056, 0.42, 0.5),tobias=(.080,.42,.52),odette=(.088,.36,.50),julian=(.080,.42,.52),maren=(.084,.36,.50),celestine=(.076,.40,.52),gideon=(.082,.38,.50),sabine=(.070,.42,.52),cyrus=(.078,.38,.52),evangeline=(.068,.38,.50),helianthe=(.062,.42,.50),theron=(.056,.42,.50),erebus=(.066,.42,.50),ambrose=(.076,.38,.50),kane=(.074,.40,.50),cassian=(.080,.35,.50),octavia=(.076,.40,.50),vermilia=(.080,.36,.50),astoria=(.078,.36,.50),phaedra=(.070,.38,.50),mirelle=(.080,.36,.50),cordelia=(.082,.35,.50),lucan=(.078,.35,.50),silas=(.078,.36,.50),torrin=(.072,.38,.50),scarlett=(.084,.34,.50),dunmore=(.078,.36,.50),ethan=(.092,.36,.52),cerberus=(.090,.36,.50),aurelius=(.070,.42,.50),medusa=(.076,.42,.50),wukong=(.074,.35,None),isolde=(.076,.35,None),mortimer=(.074,.43,.50),yama=(.076,.33,None),varek=(.074,.33,None),ezra=(.080,.33,None),jaxon=(.084,.33,None),brannoc=(.076,.35,None),rhen=(.094,.31,.44),grumak=(.076,.31,None),thorne=(.086,.34,None),seiran=(.090,.32,.47),axiom=(.094,.30,None),ignara=(.092,.33,None),tuyet=(.090,.31,None),umbra=(.098,.31,None),arden=(.078,.32,.40),vesper=(.086,.36,None),valdemar=(.084,.32,None),voltar=(.080,.34,None),tamae=(.084,.34,None),damien=(.084,.34,None),grace=(.080,.33,None),felix=(.083,.35,None),kairon=(.086,.32,None),ozrath=(.080,.33,None),astraea=(.090,.33,None),equinox=(.082,.33,None),drake=(.080,.40,.44),cupid=(.082,.34,None),ophaniel=(.070,.40,None),elowen=(.084,.33,None),arachne=(.062,.32,None),nezha=(.084,.33,None),blaise=(.080,.36,None),wuchang=(.066,.43,.335))
for _i in V2-set('scarlett dunmore ethan cerberus medusa wukong isolde yama astoria ambrose kane cassian jaxon brannoc ezra'.split()):
    _q=S.get(_i,(.08,.38,.5));S[_i]=(min(.103,max(_q[0]*1.18,.090)),min(.37,max(.32,_q[1]-.04)),.5)
for _i in('theron','paradox','auren','helianthe','erebus','lumen'):S[_i]=(.092,.36,.5)
S['alaric']=(.082,.47,.40);S['leoric']=(.051,.48,.5);S['evander']=(.104,.34,.5);S['caelan']=(.094,.36,.52);S['orion']=(.104,.34,.5);S['bodhi']=(.086,.40,.5)
TH=json.load(open('/home/claude/cards/the.json'));S.update({k:tuple(v['S']) for k,v in TH.items() if 'S' in v})
def splash(i,ex=None,size=(520,780)):
    C,G,a,m=comp.compose(i,mood(i,ex));H,W=C.shape[:2];T,ty,tx=S.get(i,(.086,.33,None));z=T/m['hs'];hx_,hy=m['head'][0]*.5+.5,.5-m['head'][1]*.5
    w,h=size;s=h/(H/1.)*z;X=(tx if tx is not None else hx_+(.5-hx_)*.5)*w;Y=ty*h;M=np.float32([[s,0,X-hx_*W*s],[0,s,Y-hy*H*s]])
    # luôn phủ kín khung
    x0,y0=M[0,2],M[1,2];x1,y1=x0+W*s,y0+H*s;M[0,2]+=-max(x0,0) if x0>0 else max(w-x1,0);M[1,2]+=-max(y0,0) if y0>0 else max(h-y1,0)
    I=cv2.warpAffine(C,M,(w,h),flags=cv2.INTER_AREA if s<1 else cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
    if s<.8:I=cv2.resize(cv2.warpAffine(C,M*2,(w*2,h*2),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE),(w,h),interpolation=cv2.INTER_AREA)
    I=grade(I);y=np.linspace(0,1,h,dtype=np.float32)[:,None,None];I=I*(1-.35*np.clip((y-.72)/.28,0,1));save(OUT+f'{i}-s.webp',I);return I
def sub(i,k):
    q={**fin.SG.get(k,dict(pr=8,emb=14,gp=(.5,.45),gr=.50,bgb=11)),**{a:b for a,b in mood(i).items() if a not in('gr',)}};q['emb']=12;C,G,a,m=comp.compose(f'{i}/{k}',q);I=cv2.resize(C,(330,440),interpolation=cv2.INTER_AREA);save(OUT+f'{i}-{k}.webp',grade(I),82)
if __name__=='__main__':
    ids=[d for d in sorted(os.listdir(comp.D)) if os.path.exists(comp.D+d+'/m.json')] if sys.argv[1]=='all' else sys.argv[1].split(',');ks=sys.argv[2] if len(sys.argv)>2 else 'sb01234'
    for i in ids:
        for k in ks:
            if k=='s':splash(i)
            elif os.path.exists(comp.D+f'{i}/{k}/m.json'):sub(i,k)
        print(i,end=' ',flush=True)
