"""q16.py: Evander (vạn ảnh), Caelan (chém rách không gian), Orion (cổng dịch chuyển), Bodhi (nghìn tay nghìn mắt)"""
from q13 import *
from cut import cut
import q12 as _q;_q.HERO12={}
def dag_(W,L=.62,m='steel',e='glow',bend=.5):
    P=[tube(np.array([[0,-.09,0],[0,.0,0],[0,.09,0]]),.0130,'leather',raw_=True,k=11,w=W),ball(A(0,-.108,0),.017,'gem',W,14)]+[ring3(.0150,.0033,'gold',18,w=W,o=A(0,y,0),M=Z90) for y in(-.085,0,.085)]
    P+=[sp([A(k*.008,.095,0),A(k*.060,.098,0),A(k*.092,.140,0)],.018,.011,'gold',W,n=12) for k in(1,-1)]+[blade_(A(0,.10,0),A(0,1,0),L,.032,.0085,m,W,bend=bend)]
    P.append(tube(np.array([[bend*L*.10*(i/11)**2,.13+i*L*.052,.0060] for i in range(12)]),.0040,e,raw_=True,k=5,w=W,taper=lambda t:np.interp(t,[0,.3,1],[.7,1,.1])));return P
# ---- 1. Evander: bóng gương, nghìn phân thân
def f_evander(c):
    ch=c.Lv['chest'];sh=c.Lv['sh'];b=c.b;P=c.P;g_=np.random.default_rng(8)
    # giáp gương: ngực thép đen bóng, nẹp bạc, tà nhung xanh thẫm hai lớp
    plate_(c,4);blt(c,'metal',(.036,.040),.054);tas(c,((32,.25),(60,.30),(88,.24)));sk2(c,'velv','teal_',y1=-.05,ys=.0,fl=.60,fm='teal_');limbs(c,'metal','metal',claw=.014,heel=.028,thigh=True,ks=.030)
    pads(c,1.18,3,'metal',(0,),'mirr',L=.10,tilt=14)
    # vai: mảnh gương vỡ xếp quạt, bên trái cao hơn
    for k,n_,L0 in((1,7,.25),(-1,5,.19)):
        w_={'chest':.4,('shL' if k>0 else 'shR'):.6};o=c.T(np.array([k*78.]),np.array([sh-.005]),.075)[0]
        for i in range(n_):
            a=lerp(8,98,i/(n_-1))*D2;d=nrm(A(k*math.sin(a),math.cos(a),-.30));l=L0*(.72+.5*math.sin(i/(n_-1)*math.pi))*g_.uniform(.9,1.1);p0=o+d*.030+A(0,.006*i%.012,-.014*(i%2));P.append(sp([p0,p0+d*l*.42,p0+d*l],.031,.0060,'mirr' if i%3 else 'teag',w_,'gold',n=9,ref=A(0,.2,1),prof=PR([0,.30,.55,1],[.45,1,.80,0])))
    cp(c,'velv','teal_',y1=-.05,a0=80,flare=.92);col(c,'velv','teal_',.105,64,.08)
    for S in 'LR':P+=cuffs(b,S,'ua',((.30,.030),(.52,.044),(.76,.030)),'metal','gold',.010,gemm='gem')
    # lõi gương giữa ngực: mảnh vỡ toả ra
    q=c.T(np.array([0.]),np.array([ch-.010]),.064)[0];P+=gem(q+A(0,0,.006),A(0,0,1),A(0,1,0),.022,.034,'gem','gold','rhomb',w='chest')
    for i in range(10):
        a=(i+.5)/10*2*math.pi;d=A(math.sin(a),math.cos(a),-.12);l=.052+.030*(i%2)+.022*abs(math.sin(a));P.append(sp([q+d*.022,q+d*(.022+l*.45),q+d*(.022+l)+A(0,0,-.010)],.0140,.0045,'mirr' if i%2 else 'teag','chest','gold',n=8,prof=PR([0,.4,1],[.5,1,0])))
    # vầng gương vỡ sau lưng
    W='@halo';o=A(0,ch+.34,-.32);R=.40;P+=[ring3(R,.0085,'gold',120,w=W,o=o),ring3(R*.93,.0034,'glow',110,w=W,o=o)]
    for i in range(22):
        a=i/22*2*math.pi+g_.uniform(-.05,.05);d=A(math.sin(a),math.cos(a),0);s_=np.cross(d,A(0,0,1));l=(.27 if i%4==0 else .16 if i%2 else .11)*g_.uniform(.9,1.15);r0=R+.012;P.append(sp([o+d*r0,o+d*(r0+l*.4)+s_*g_.uniform(-.012,.012),o+d*(r0+l)],.032 if i%4==0 else .022,.0065,'mirr' if i%3 else 'teag',W,'gold' if i%4==0 else None,n=8,prof=PR([0,.35,1],[.35,1,0])))
    for i in range(6):a=i/6*2*math.pi+.26;d=A(math.sin(a),math.cos(a),0);P+=gem(o+d*R,A(0,0,1),d,.011,.018,'gem','gold','rhomb',w=W,claws=0)
    c.ND['halo']=dict(parent='chest',pivot=o.tolist(),anim='spin',sp=-.05)
    # tóc: cắt lớp, vuốt hết sang trái như có gió, ngọn bạc xanh
    cut(c,('#0a1016','#16323c','#a8f4f0'),[
        dict(n=17,az=(74,286),e0=34,e1=-18,w=.0175,out=.010,L=.060,g=.45,lift=.10,tw=8),
        dict(n=16,az=(64,296),e0=56,e1=8,w=.0190,out=.020,L=.065,g=.20,lift=.40,tw=16),
        dict(n=14,az=(58,302),e0=74,e1=32,w=.0200,out=.030,L=.075,g=.05,lift=.62,tw=24),
        dict(n=11,az=(44,316),e0=88,e1=52,w=.0200,out=.038,L=.080,g=-.05,lift=.75,tw=30)],
        [(-60,-.079,-.096,-.004,.0135),(58,.080,.102,-.034,.0145),(-46,-.066,-.078,.026,.0140),(47,.066,.096,-.008,.0150),(-33,-.050,-.050,.040,.0145),(35,.050,.086,.010,.0150),(-20,-.032,-.020,.034,.0150),(22,.030,.068,.026,.0150),(-7,-.012,.016,.026,.0150),(8,.010,.044,.032,.0145)],seed=4,streak=.30)
    for S,W in(('R','@weapon'),('L','@weapon2')):c.P+=dag_(W,.70,'steel','glow',.35);wpn(c,S,W=W[1:])
    # mảnh gương bay quanh
    def mir(W,i):
        s=.8+.35*(i%3);q=[[0,-.13*s,0],[.050*s,-.02*s,0],[.020*s,.13*s,0],[-.046*s,.04*s,0]];g=lambda u,v:np.stack([(u-.5)*.095*s*np.sin(np.clip(v,.02,.98)*math.pi)**.7+(v-.5)*.02,(v-.5)*.27*s,0*u],-1)
        return [plate(g,'mirr','gold',tw=.0028,nu=6,nv=10,sides='blr',out=A(0,0,1),back=True,backmat='mirr',w=W,name='mir')]
    orbs(c,9,mir,r=1.0,y=1.12,sp_=.42,tilt=.22)
Z('evander','M',('#f0fbff','#3ad8d0','#7a8aff'),'#4ae0d8','#c8d4ff',dict(eyeh=.75,browang=.32,browth=1.05,tilt=.010,low=1.02),dict(iris='#2ad8d0',iris2='#f0ffff',brow='#0a0c12',line='#06080c',lips='#9a6864',shad=.7,shadow='#1a4a5a',blush=.03,contour=.66,emit=3.2),'#ecd2c4',dict(main='#1c2834',mainm=.95,mainr=.18,coat=1.,gold='#d4dce6',goldr=.14,suit='#0a0d13',cloth='#101820',lining='#1a7a80',gem='#2affee',gemk=2.8,glow='#aafff8',boot='#141c26',glove='#0e131a',leather='#141a22',steel='#dcf4ff',white=SM('#e8eef2',.6,sheen=.4),teal_=SM('#0e6a70',.4,sheen=.9),mirr=dict(c='#e8faff',metal=1.,rough=.04,coat=1.,emit=.10,ec='#8af0ff'),teag=dict(c='#1ea8a8',metal=.7,rough=.10,coat=1.,emit=.45,ec='#2af0e8')),[('velv',('#14323c','#0c2028','#060f14'),'#a8c8d0','dia',dict(n=(8,12),k=.4,sheen=.9)),('vest',('#2a8a90','#145058'),'#e0f0f4','dia',dict(n=(16,22),k=.5))],f_evander,hh=1.94,uni=1.11,shoulder=1.24,armT=1.06,chestx=1.05,curlR=64,curlL=64)
# ---- 2. Caelan: thanh gươm chém rách không gian
def f_caelan(c):
    ch=c.Lv['chest'];plate_(c,4);pads(c,1.24,3,'metal',(-40,-14,14,40),'metal',L=.17,tilt=16);blt(c,'metal',(.036,.036),.054);tas(c,((34,.27),(66,.29)));sk2(c,'void_','sky',y1=-.05,ys=-.02,fl=.62,fm='void_');limbs(c,'metal','metal',claw=.018,heel=.028,thigh=True,ks=.034)
    cp(c,'void_','sky',y1=-.05,a0=76,flare=.92);col(c,'void_','sky',.22,58,.15);h=hM(c,('#b8bccf','#f0f2ff','#ffffff'),L=1.22,wave=.035,line='fem',up=.18,back=-.46,sp=.70,rings=[(17,1.,.95,78),(15,1.05,1.1,94),(11,1.05,1.15,110)],bang=curtain(1.05,.0135,.018));tiara(c,h,5,.12,'gold',60,wd=.0115)
    # vết nứt không gian sau lưng: mảnh trời vỡ xếp thành vầng
    W='@halo';o=A(0,ch+.34,-.32);g=np.random.default_rng(4)
    for j in range(18):
        a=j/18*2*math.pi+g.uniform(-.06,.06);d=A(math.sin(a),math.cos(a),0);s=np.cross(d,A(0,0,1));r0=.40+g.uniform(0,.06);L=(.34 if j%3==0 else .20)+g.uniform(0,.06)
        c.P.append(sp([o+d*r0,o+d*(r0+L*.45)+s*.014,o+d*(r0+L)],.034 if j%3==0 else .024,.010,'skyb',W,'gem',n=9,prof=PR([0,.35,1],[.25,1,0])))
    for j in range(6):
        a=j/6*2*math.pi+.3;d=A(math.sin(a),math.cos(a),0);s=np.cross(d,A(0,0,1));c.P.append(tube(np.array([o+d*.16,o+d*.24+s*.030,o+d*.30-s*.022,o+d*.40+s*.012]),.0048,'glow',raw_=True,k=5,w=W,taper=lambda t:np.interp(t,[0,.5,1],[.2,1,.4])))
    c.P+=[ring3(.40,.0060,'gold',110,w=W,o=o),ring3(.375,.0028,'glow',110,w=W,o=o)];c.ND['halo']=dict(parent='chest',pivot=o.tolist(),anim='spin',sp=.04)
    # đại kiếm: lưỡi là một mảng trời sao, sống bạc
    W='@weapon';c.P+=[tube(np.array([[0,-.20,0],[0,-.05,0],[0,.10,0]]),.0155,'leather',raw_=True,k=12,w=W),ball(A(0,-.225,0),.026,'gem',W,18)]+[ring3(.0185,.0040,'gold',20,w=W,o=A(0,y,0),M=Z90) for y in(-.19,-.10,-.01,.08)]
    c.P+=[sp([A(k*.01,.120,0),A(k*.095,.112,0),A(k*.170,.150,0),A(k*.200,.230,0)],.028,.016,'gold',W,n=18) for k in(1,-1)]+gem(A(0,.135,.020),A(0,0,1),A(0,1,0),.024,.032,'gem','gold','rhomb',w=W)
    c.P.append(blade_(A(0,.150,0),A(0,1,0),1.34,.062,.0125,'skyb',W,'silv',pf=PR([0,.06,.5,.86,1],[.75,1,.86,.72,0])));c.P.append(tube(np.array([[.010*math.sin(i*1.9),.20+.062*i,.0105] for i in range(17)]),.0052,'glow',raw_=True,k=6,w=W,taper=lambda t:np.interp(t,[0,.15,1],[.6,1,.1])));wpn(c,'R',False)
    orbs(c,4,lambda W,i:[sp([[0,-.17,0],[.03,.0,0],[-.012,.17,0]],.060,.012,'skyb',W,'gem',n=9,prof=PR([0,.4,1],[.1,1,0]))],r=1.12,y=1.25,sp_=.30,tilt=.20)
Z('caelan','M',('#f6f4ff','#7a5aff','#ff6ad8'),'#9a7aff','#f0e8ff',dict(eyeh=.74,browang=.36,browth=1.0,tilt=.011,low=1.03),dict(iris='#b08aff',iris2='#ffffff',brow='#a8a8bc',line='#0c0818',lips='#9a6670',shad=.75,shadow='#3a2a7a',blush=.02,contour=.70,emit=3.8),'#f0dcd8',dict(main='#1a1826',mainm=.95,mainr=.17,coat=1.,gold='#e8dcff',goldr=.12,suit='#0a0812',cloth='#100c1c',lining='#4a2a9a',gem='#a06aff',gemk=3.,glow='#f0e4ff',boot='#15131f',glove='#110e1a',leather='#181424',silv=MT('#eef0ff',.10),skyb=dict(c='#1a1048',metal=.6,rough=.12,coat=1.,emit=.35,ec='#5a3aff')),[('void_',('#1c1434','#100a20','#07040e'),'#b8a0ff','star',dict(n=(3,3),k=.8,sheen=.7)),('sky',('#4a2ab0','#24146a','#0c0830'),'#f0e8ff','star',dict(n=(2,2),k=1.,sheen=.8,emit=.22,ec='#7a5aff'))],f_caelan,hh=2.02,uni=1.16,shoulder=1.28,armT=1.09,chestx=1.09,curlR=66,curlL=30)
# ---- 3. Orion: người canh nghìn cánh cổng
def f_orion(c):
    suit(c,'white','coat',y1=-.02,vest='vest',fl=.54,cuff='metal');blt(c,'leather',h=.05);pads(c,1.14,2,'metal',(0,),'gold',L=.12);limbs(c,'metal','leather',claw=.0,heel=.026);col(c,'coat','lining',.17,50,.10);cp(c,'coat','orb_',y1=.02,a0=84,flare=.72);h=hM(c,('#3a1c0c','#8a4a1e','#ffc080'),L=.15,w=.0150,grav=.02,wave=.004,up=1.25,back=-.35,bk=.05,sp=.75,bang=fringe(.050,.0125,9,.066))
    # vòng cổng: vành ngoài lửa cam, vành trong xanh, vạch khắc như la bàn
    ch=c.Lv['chest'];W='@halo';o=A(0,ch+.26,-.30);R=.52
    c.P+=[ring3(R,.0120,'gold',120,w=W,o=o),ring3(R*.94,.0050,'orgl',120,w=W,o=o),ring3(R*1.10,.0060,'gold',120,w=W,o=o),ring3(R*.70,.0050,'glow',100,w=W,o=o),ring3(R*.66,.0075,'metal',100,w=W,o=o)]
    for j in range(24):
        a=j/24*2*math.pi;d=A(math.sin(a),math.cos(a),0);c.P.append(tube([o+d*R*1.0,o+d*R*(1.10 if j%2 else 1.20)],.0040,'gold',raw_=True,k=5,w=W))
        if j%4==0:c.P.append(sp([o+d*R*1.16,o+d*R*1.28,o+d*R*1.46],.022,.010,'metal',W,'orgl',n=9,prof=PR([0,.35,1],[.5,1,0])));c.P.append(ball(o+d*R*.82,.017,'gem' if j%8 else 'orgl',W,12))
    c.ND['halo']=dict(parent='chest',pivot=o.tolist(),anim='spin',sp=.14)
    for S,W,e in(('R','@weapon','orgl'),('L','@weapon2','glow')):
        c.P+=dag_(W,.56,'steel',e,.9);c.P+=[ring3(.062,.0075,'gold',40,w=W,o=A(0,.0,0),M=np.eye(3))];wpn(c,S,W=W[1:])
    orbs(c,3,lambda W,i:[ring3(.105,.0095,'gold',50,w=W,o=A(0,0,0)),ring3(.090,.0045,'orgl' if i%2 else 'glow',50,w=W,o=A(0,0,0)),ring3(.060,.0040,'gold',40,w=W,o=A(0,0,0),M=roty(.9))],r=.98,y=1.2,sp_=.55,tilt=.26)
Z('orion','M',('#fff6ea','#3a8aff','#ff9a3a'),'#ff9a3a','#5ab8ff',dict(eyeh=.80,browang=.24,browth=1.05,tilt=.008,smile=.04),dict(iris='#3a9aff',iris2='#ffe0b0',brow='#4a2410',line='#120a08',lips='#a86c5c',shad=.40,shadow='#7a3a1a',blush=.06,contour=.62,emit=2.4),'#eac6ac',dict(main='#2a3a5c',mainm=.93,mainr=.22,coat=.8,gold='#e8b060',goldr=.16,suit='#12141e',cloth='#1a2238',lining='#ff8a2a',gem='#3aa8ff',gemk=2.8,glow='#a8dcff',boot='#241a16',glove='#1c1614',leather='#3a2418',steel='#eaf2ff',white=SM('#f4ece0',.6,sheen=.4),orgl=dict(c='#ff9a3a',rough=.3,emit=2.8,ec='#ff7a1a'),orb_=SM('#b0480e',.4,sheen=.9)),[('coat',('#24406e','#16284a','#0a1428'),'#ffb860','cross',dict(n=(6,9),k=.45,sheen=.8)),('vest',('#c86a1e','#7a3a0c'),'#ffe0a0','dia',dict(n=(16,22),k=.5))],f_orion,hh=1.90,uni=1.10,shoulder=1.22,armT=1.07,chestx=1.04,curlR=64,curlL=64)
# ---- 4. Bodhi: nghìn tay nghìn mắt
def handarm(W,o,a,L,m='skg',z=.05,b=0.,ey=True):
    d=nrm(A(math.sin(a),math.cos(a),z));s=nrm(np.cross(A(0,0,1),d));f=nrm(np.cross(d,s));e=o+d*L*.52+A(0,-.030,0)+s*b*.05;w_=o+d*L;P=[]
    P.append(tube(cr([o,o+d*L*.26-A(0,.018,0),e,o+d*L*.78,w_],16),.029,m,raw_=True,k=9,w=W,taper=lambda t:np.interp(t,[0,.2,.5,.7,1],[1.,1.12,.86,.92,.56])));P+=[ring3(.0205,.0062,'gold',18,w=W,o=w_-d*.012,M=align(d)),ring3(.034,.0060,'gold',20,w=W,o=o+d*L*.20-A(0,.015,0),M=align(d))]
    P.append(tube(np.array([w_-d*.004,w_+d*.022,w_+d*.050,w_+d*.066]),.027,m,raw_=True,k=10,flat=.42,w=W,taper=lambda t:np.interp(t,[0,.4,1],[.62,1.1,.92])))
    for i,(x,l) in enumerate(((-.021,.050),(-.007,.060),(.008,.057),(.021,.044))):
        p=w_+d*.060+s*x;P.append(tube(np.array([p,p+d*l*.55+s*x*.18,p+d*l+s*x*.30+f*.010]),.0072,m,raw_=True,k=6,w=W,taper=lambda t:np.interp(t,[0,.7,1],[1,.88,.35])))
    p=w_+d*.018+s*.024;P.append(tube(np.array([p,p+d*.024+s*.022,p+d*.052+s*.026]),.0085,m,raw_=True,k=6,w=W,taper=lambda t:np.interp(t,[0,.7,1],[1,.9,.4])))
    if ey:
        q=w_+d*.040+f*.0115*(1 if f[2]>0 else -1);n=f*(1 if f[2]>0 else -1);P+=gem(q,n,s,.0215,.0125,'eyeb','gold','oval',w=W,claws=0);P.append(ball(q+n*.007,.0078,'pup',W,10))
    return P
def realhand(b,W,sc=1.,m='skg'):
    """bàn tay trái thật của mô hình người, dựng lại: ngón chỉ lên +y, lòng bàn tay hướng +z"""
    import copy
    u=under(b);best=None
    for q in (u if isinstance(u,list) else [u]):
        M_=np.asarray(q.m,object);F_=q.t if M_.ndim==0 or M_.size==1 else q.t[np.array([str(x)=='glove' for x in M_.ravel()])]
        cx=q.v[F_].mean(1)[:,0];F_=F_[cx>0]
        if len(F_)>50:best=(q,F_);break
    q,F_=best;ids=np.unique(F_);v=q.v[ids];mp=-np.ones(len(q.v),int);mp[ids]=np.arange(len(ids));F_=mp[F_];wr=np.asarray(b.j['haL'],float);far=v[np.argmax(np.linalg.norm(v-wr,axis=1))];y=nrm(far-wr);k=((v-wr)@y)>-.012;keep=k[F_].all(1);F_=F_[keep];ids=np.unique(F_);v=v[ids];mp=-np.ones(len(mp),int);mp[ids]=np.arange(len(ids));F_=mp[F_]
    C_=v.mean(0);w_,E_=np.linalg.eigh(np.cov((v-C_).T));z=E_[:,0];z=nrm(z-y*(z@y));th=v[np.argmax(np.abs((v-C_)@np.cross(y,z)))]
    # lòng bàn tay là phía các ngón cong vào
    tip=v[((v-wr)@y)>.80*((v-wr)@y).max()].mean(0);z=z if (tip-C_)@z>0 else -z;x=np.cross(y,z);R_=np.stack([x,y,z],1);nv=(v-wr)@R_;L=nv[:,1].max();nv=nv/L;P=[]
    # chia nhỏ rồi làm mịn cho hết cạnh gãy
    _,iu,iv=np.unique(np.round(nv,5),axis=0,return_index=True,return_inverse=True);nv=nv[iu];F_=iv.ravel()[F_]
    for _k in range(2):
        E1=np.sort(np.vstack([F_[:,[0,1]],F_[:,[1,2]],F_[:,[2,0]]]),1);ue,inv=np.unique(E1,axis=0,return_inverse=True);inv=inv.ravel();n0=len(nv);nv=np.vstack([nv,nv[ue].mean(1)]);k_=len(F_);a_,b_,c_=inv[:k_]+n0,inv[k_:2*k_]+n0,inv[2*k_:]+n0;F_=np.vstack([np.c_[F_[:,0],a_,c_],np.c_[a_,F_[:,1],b_],np.c_[c_,b_,F_[:,2]],np.c_[a_,b_,c_]])
        E1=np.unique(np.sort(np.vstack([F_[:,[0,1]],F_[:,[1,2]],F_[:,[2,0]]]),1),axis=0)
        for lam in(.55,-.50,.55,-.50,.4):
            S_=np.zeros_like(nv);cn=np.zeros(len(nv));np.add.at(S_,E1[:,0],nv[E1[:,1]]);np.add.at(S_,E1[:,1],nv[E1[:,0]]);np.add.at(cn,E1[:,0],1);np.add.at(cn,E1[:,1],1);nv=nv+lam*(S_/cn[:,None]-nv)
        if _k==0:pass
    r=type(q)(nv*sc,F_,m,w=W,name='hand')
    P.append(r);base=nv[nv[:,1]<.10];cr_=base[:,[0,2]].mean(0);rad=np.abs(base[:,[0,2]]-cr_).max(0)
    P+=[tube(np.array([[cr_[0]*sc+math.cos(a)*(rad[0]+.03)*sc,(.02+.055*j)*sc,cr_[1]*sc+math.sin(a)*(rad[1]+.035)*sc] for a in np.linspace(0,2*math.pi,33)]),(.030 if j%2 else .020)*sc,'gold',raw_=True,k=8,w=W) for j in range(3)]
    pc=nv[(nv[:,1]>.28)&(nv[:,1]<.42)];cz=np.percentile(pc[:,2],86);P+=gem(A(pc[:,0].mean()*sc,.36*sc,(cz+.01)*sc),A(0,0,1),A(0,1,0),.120*sc,.068*sc,'eyeb','gold','oval',w=W,claws=0);P.append(ball(A(pc[:,0].mean()*sc,.36*sc,(cz+.045)*sc),.040*sc,'pup',W,14));return P
def f_bodhi(c):
    b=c.b;sh,ch=c.Lv['sh'],c.Lv['chest'];plate_(c,6);blt(c,'gold',(.040,.040),.060);sk2(c,'saf','iv',y1=-.05,ys=-.02,fl=.56,fm='saf');tas(c,((34,.25),(66,.27)),'gold');limbs(c,'gold','gold',claw=.0,heel=.018,knee=True)
    # khăn cà sa vắt chéo và chuỗi hạt lớn
    q,_=mantle(b,L=.26,n=1,tip=.04,mat='saf',lin='iv',off=.040,flare=.12,a0=20,tw=.009,shape='flat');c.P+=q
    X=np.linspace(-1,1,27);c.P+=[ball(c.T(np.array([x*62.]),np.array([sh+.030-.215*(1-abs(x)**1.7)]),.052)[0],.0165 if i%9 else .024,'bead_' if i%9 else 'gem','chest',14) for i,x in enumerate(X)]
    h=hM(c,('#0c0a10','#2a2430','#8a7a98'),L=.085,w=.0150,grav=.02,wave=.003,up=1.2,back=-.55,bang=None);H=c.H
    # búi tóc cao cài vương miện sen
    p,d=h.scalp(180,80,.010);c.P.append(ball(p+A(0,.035,.010),.046,'hairb','head',22));c.P.append(ring3(.040,.0080,'gold',30,w='head',o=p+A(0,.006,.006),M=Z90));tiara(c,h,7,.12,'gold',74,wd=.0130)
    p,d=h.scalp(0,28,.010);c.P+=gem(H+A(0,.052,.112),A(0,.05,1),A(0,1,0),.0075,.0125,'eyeb','gold','oval',w='head',claws=0)
    # bốn mươi hai cánh tay xòe thành vầng, mỗi lòng bàn tay một con mắt
    W='@halo';o=A(0,sh-.035,-.15)
    for L,n,a0,z,sg in((.50,12,1.95,-.02,0),(.70,14,2.25,-.12,1),(.90,16,2.45,-.22,2)):
        for i in range(n):a=(i/(n-1)-.5)*2*a0;c.P+=handarm(W,o+A(math.sin(a)*.10,math.cos(a)*.03,-.028*sg),a,L,z=z,b=math.sin(a))
    c.ND['halo']=dict(parent='chest',pivot=o.tolist(),anim='spin',sp=0.)
    # hào quang tròn khắc mắt phía sau cùng
    W='@halob';o2=A(0,sh+.12,-.46);R=1.12;c.P+=[ring3(R,.0110,'gold',150,w=W,o=o2),ring3(R*.955,.0042,'glow',150,w=W,o=o2),ring3(R*1.07,.0060,'gold',150,w=W,o=o2)]
    for j in range(24):
        a=j/24*2*math.pi;d=A(math.sin(a),math.cos(a),0);c.P.append(sp([o2+d*R*1.05,o2+d*R*(1.12 if j%2 else 1.17),o2+d*R*(1.18 if j%2 else 1.30)],.030,.010,'gold',W,'glow',n=9,prof=PR([0,.4,1],[.5,1,0])))
        if j%2==0:c.P+=gem(o2+d*R+A(0,0,.012),A(0,0,1),np.cross(d,A(0,0,1)),.030,.016,'eyeb','gold','oval',w=W,claws=0);c.P.append(ball(o2+d*R+A(0,0,.026),.0095,'pup',W,12))
    c.ND['halob']=dict(parent='chest',pivot=o2.tolist(),anim='spin',sp=.05)
    # tích trượng: vòng khánh vàng, chuông nhỏ
    W='@weapon';t=pole(c,1.84,.0135,'gold')+A(0,.08,0);c.P+=[ring3(.115,.0095,'gold',60,w=W,o=t+A(0,.11,0)),ring3(.080,.0050,'glow',50,w=W,o=t+A(0,.11,0)),sp([t+A(0,.20,0),t+A(0,.28,0),t+A(0,.40,0)],.026,.014,'gold',W,n=12)]+[ring3(.030,.0045,'gold',24,w=W,o=t+A(k*.100,.045-.01*abs(k),0),M=roty(.5)) for k in(-1.05,-.55,.55,1.05)]+gem(t+A(0,.11,.004),A(0,0,1),A(1,0,0),.034,.019,'eyeb','gold','oval',w=W)+[ball(t+A(0,.11,.022),.011,'pup',W,12)];wpn(c,'R',True);orbs(c,4,lambda W,i:realhand(b,W,.24),r=1.18,y=1.35,sp_=.34,tilt=.16)
Z('bodhi','M',('#fff6dc','#ffb83a','#ff6a5a'),'#ffc850','#fff0c0',dict(eyeh=.66,browang=.12,browth=1.1,tilt=.007,low=1.05),dict(iris='#ffb020',iris2='#fff8d8',brow='#1a1418',line='#140c0a',lips='#a86a54',shad=.35,shadow='#8a4a1a',blush=.03,contour=.72,emit=3.0),'#d8a47c',dict(main='#8a5a20',mainm=.95,mainr=.20,coat=.8,gold='#ffc850',goldr=.15,suit='#1c0f0a',cloth='#5a1a10',lining='#f4e4c0',gem='#ff4a2a',gemk=2.4,glow='#fff0b0',boot='#8a5a20',glove='#d8a47c',leather='#5a2a14',skg=dict(c='#e8b45a',metal=.75,rough=.28,coat=.6),eyeb=dict(c='#fffaf0',rough=.08,coat=1.,emit=.7,ec='#ffe8b0'),pup=dict(c='#ff7a1a',rough=.1,coat=1.,emit=2.6,ec='#ff5a0a'),bead_=SM('#6a1c10',.18,coat=1.),hairb=SM('#15121a',.45,sheen=.4)),[('saf',('#e8701a','#a83c0c','#5a1a06'),'#ffd070','sun',dict(n=(6,8),k=.5,sheen=.7)),('iv',('#fff4dc','#e0c088','#a87a3c'),'#c88a2a','wave',dict(n=(7,10),k=.4,sheen=.5))],f_bodhi,hh=1.98,uni=1.15,shoulder=1.30,armT=1.16,chestx=1.10,curlR=60,curlL=14)
for k_ in _q.HERO12:open(f'/home/claude/forge/heroes/{k_}.py','w').write(f"from q16 import *\nfrom q16 import _q\nSEX,LIGHT,META,BODY,build=_q.HERO12['{k_}']\n")
