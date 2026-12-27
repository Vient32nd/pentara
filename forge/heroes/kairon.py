from common import *
SEX='M';LIGHT=('#fff4dc','#3fe8d8','#ffc45a');META=dict(c1='#3fe8d8',c2='#ffc45a');BODY=dict(curlR=60)
def build(b,D):
    f=Face(b,eyeh=.74,browang=.18,low=1.17,tilt=.0045);SK='#efd4c2';Lv=levels(b);T=b.torso;H=f.H
    P,M=face_parts(f,D,skin=SK,iris='#18c8b8',iris2='#c8fff4',brow='#8a7a5a',line='#1a140c',emit=1.1,lips='#b87868',shad=.2,shadow='#a07040',blush=.05,contour=.55)
    mats(M,b,D,SK,main='#f3e6c8',mainm=.55,mainr=.30,coat=.5,gold='#eeb04a',suit='#0c3a40',cloth='#0f7a7c',lining='#e8b860',cape='#f4eee0',gem='#28e8d8',glow='#5afff0',boot='#d8c8a4',glove='#103034',leather='#5a4020',teal=dict(c='#0e8a8a',metal=.85,rough=.28,coat=.5,noise=.08),glass=dict(c='#b8fff6',rough=.04,emit=.9,ec='#4dffe8',coat=1),sand=dict(c='#ffd27a',rough=.5,emit=1.6,ec='#ffb84a'))
    # ---- tóc bạch kim dài buông
    def hair():
        h=Hair(b,f);h.obstacle([q for q in P if q.name in('pec','mantle','pauldron','pauld1','cape')]);L_=LINE['fem'];out=[h.cap(L_)];bk=lambda p,t:A(0,0,-.30*(1-t)**2);out+=flows(h,L_,[(17,1.,.95,70),(15,1.05,1.1,86),(11,1.05,1.15,104)],bk,L=.56,w=.0185,d0=lambda az,r:A(math.sin(az*D2)*.9,.7-.3*r,-.55),wave=.010,wf=1.3)
        for s_ in(1,-1):
            for j,(az,el,L) in enumerate([(86,40,.52),(96,32,.52),(108,18,.50),(120,4,.48),(134,-8,.46),(150,-14,.46),(168,-18,.46),(100,48,.56),(116,36,.56),(134,22,.56),(154,10,.54),(174,4,.52)]):
                p,d=h.scalp(az*s_,el);C=h.flow(p-d*.003,nrm(A(s_*.3,-.2,-.6)),L,n=24,grav=.62,style=bk,off=.009+.006*(j>6),boff=.045,stiff=.5,wave=.010,wf=1.3,ph=j,stick=1.1,sl=.4);out+=h.clump(h.push(C,.012),.0185,2)
            for az,el,L,w,x in((16,62,.17,.013,.75),(30,58,.21,.015,1.1),(44,54,.26,.014,1.25),(6,62,.12,.009,.45)):
                p,d=h.scalp(az*s_,el);C=h.flow(p,nrm(A(s_*x*.6,.45,1)),L,n=22,grav=.62,off=.011,stiff=.58,style=lambda p,t,s_=s_,x=x:A(s_*x*.12*(1-t),0,.08*(1-t)));out+=h.clump(C,w,1)
            for az,el,L,w in((78,46,.34,.012),(68,50,.28,.0095)):
                p,d=h.scalp(az*s_,el);C=cr([p,p+A(s_*.018,-.02,.006),H+A(s_*.092,.02,.022),H+A(s_*.104,-.08,.050),H+A(s_*.112,-.17,.125),H+A(s_*.108,-L+.03,.166),H+A(s_*.118,-L-.02,.174)],26);out+=h.clump(h.push(C,.010),w,2)
        return out
    M['hair']=hair_mat('hair',hair_tex(D+'/hair.png','#b8b0a0','#f2ecdc','#ffffff'))
    # ---- kính một mắt hình đồng hồ + vương miện kim giờ
    at=facefn(f);e=at(np.array([-.043]),np.array([.0575]),.012)[0];n=nrm(e-(H+A(0,.0575,.0)));Me=align(n,(0,1,0));P+=[ring3(.0275,.0030,'gold',40,o=e,M=Me@rotx(-math.pi/2),w='head'),ring3(.0225,.0010,'glow',36,o=e+n*.002,M=Me@rotx(-math.pi/2),w='head')]
    for i in range(12):a=i/12*2*math.pi;d=Me@A(math.cos(a),0,math.sin(a));P.append(tube([e+d*.0275,e+d*(.0215 if i%3 else .0190)],.0011,'gold',n=2,k=4,w='head'))
    for a,L in((60,.052),(108,.050),(150,.044)):d=Me@A(-math.cos(a*D2),0,math.sin(a*D2))*-1;P.append(spike([e+d*.026,e+d*(.026+L*.5)+n*.003,e+d*(.026+L)],.0050,.0028,'gold',n=8,ref=n,w='head'))
    P+=crown(b,f,n=7,h=.075,y=.126,a=92,r=.101,front=1.35,tilt=-14,wid=.0065)
    P.append(nothigh(under(b),b))
    # ---- giáp ngực mặt đồng hồ
    P+=chest(b,mat='metal',ab=0,gemm=None,fil=True,pk='s');c=T(np.array([0.]),np.array([Lv['chest']+.012]),.036)[0];n=nrm(A(0,.12,1));Mx=align(n,(0,1,0))@rotx(-math.pi/2)
    P+=[lathe([(0,-.020),(.070,-.018),(.078,-.006),(.074,.004),(.066,.006),(.062,.001),(0,.001)],'teal',48,o=c,M=Mx@rotx(math.pi/2),w='chest',trimrows=(1,2,3,4)),ring3(.052,.0016,'glow',44,o=c+n*.004,M=Mx,w='chest')]
    for i in range(12):a=i/12*2*math.pi;d=Mx@A(math.cos(a),math.sin(a),0);P.append(spike([c+d*.060+n*.003,c+d*.050+n*.005,c+d*(.043 if i%3==0 else .048)+n*.003],.0042 if i%3==0 else .0026,.002,'gold',n=5,ref=n,w='chest'))
    for a,L,w_ in((60,.044,.0042),(-150,.032,.005)):d=Mx@A(math.cos(a*D2),math.sin(a*D2),0);P.append(spike([c-d*.008+n*.007,c+d*L*.5+n*.008,c+d*L+n*.007],w_,.0022,'glow',n=6,ref=n,w='chest'))
    P+=gem(c+n*.007,n,A(0,1,0),.0095,.0095,'gem','gold','oval',w='chest',claws=0)
    for i in range(4):
        y=Lv['chest']-.085-.045*i;a=44-4*i;g=T.patch([(-a,y+.030),(0,y+.014),(a,y+.030)],[(-a*.94,y-.014),(0,y-.036),(a*.94,y-.014)],off=.010-.0006*i,sharp_b=(1,),sharp_t=(1,));P.append(plate(g,'teal' if i%2 else 'metal','gold',tw=.0055,ht=.0025,nu=18,nv=4,ku=(.5,),crease=[('u',.5,.005,.16)],out='y',w='body'))
    P+=neckguard(b,'metal','gold',h=.045,gemm='gem');P+=belt(b,'leather','gold',gemm='gem',size=(.030,.028),shape='oval',studs=16)
    m,mf=mantle(b,L=.13,n=8,tip=.05,mat='cape',lin='cloth',off=.034,flare=.03,a0=46,fil=[c for i in range(8) for c in baroque((i+.5)/8,.62,.24,asp=9.,kind='pal')]);P+=m
    for S in 'LR':
        q,Sh=pauldron(b,[dict(r=(.142,.112,.118),el0=.58,el1=1.06,az=76,pt=.10,flare=.05,nv=6,mat='teal'),dict(r=(.140,.130,.136),el0=.30,el1=.82,az=84,pt=.14,flare=.06,nv=6),dict(r=(.134,.148,.152),el0=-.02,el1=.54,az=88,pt=.20,flare=.08,up=.034,nv=11,tw=.011,fil=baroque(.5,.52,.34,asp=2.1),fr=.0025)],side=S,tilt=12,off=(0,.016,0));P+=q;k=Sh.k;w={'chest':.45,'sh'+S:.55}
        p=Sh(np.array([0.]),np.array([.34]),(.134,.148,.152))[0]+Sh.X*.012+Sh.Y*.012;d=nrm(Sh.X*.8+Sh.Y*.7);P+=gearp(.050,9,.012,.62,'gold',6,w=w,o=p+d*.006,M=align(d,(0,0,1))@rotx(-math.pi/2));P+=gem(p+d*.012,d,A(0,0,1),.012,.012,'gem','gold','oval',claws=0,w=w)
        P+=bagsleeve(b,S,t0=.04,L=.245,D=.31,wd=.064,mat='cape',lin='cloth',seed=2)[0];P+=cuffs(b,S,'fa',((.90,.10),),'metal','gold',.010,gemm='gem');P+=fingers(b,S,'metal','gold',0);P+=cuffs(b,S,'ua',((.66,.08),(.86,.08)),'teal','gold',.012)
        P+=leg(b,S,mat='metal',kspike=0,knee=False,fil=True,thigh=False)
    y=Lv['hip']+.020;P+=panel(b,-20,20,y,.16,wid=1.05,tip=.12,flare=.12,nf=1.2,amp=.007,off=.030,seed=3,mat='cloth',lin='cloth',nu=16,fil=baroque(.5,.30,.10,asp=.30)+baroque(.5,.62,.13,asp=.30))
    for s_ in(1,-1):
        P+=panel(b,min(s_*18,s_*92),max(s_*18,s_*92),y+.002,.17,wid=1.12,tip=.12,flare=.30,nf=2.4,amp=.015,seed=4,off=.024,nu=24,mat='cape',lin='cloth',shape='slant',side=-s_);P+=panel(b,min(s_*88,s_*182),max(s_*88,s_*182),y,.10,wid=1.15,tip=.10,flare=.40,back=.12,nf=3,amp=.018,seed=9,off=.020,nu=26,mat='cape',lin='cloth',shape='slant',side=s_);P+=tasset(b,s_*58,y+.030,L=.22,wd=16,off=.036,gemm='gem')
    P+=hair()
    # ---- vành đồng hồ sau lưng (quay)
    P+=[ringplate(.350,.392,mat='metal',w='@clock'),ring3(.325,.0045,'glow',90,w='@clock'),ring3(.300,.0035,'gold',90,w='@clock'),ring3(.410,.0060,'gold',90,w='@clock')]
    for i in range(12):
        a=i/12*2*math.pi;d=A(math.sin(a),math.cos(a),0);n0=A(0,0,1);big=i%3==0
        P.append(spike([d*.405,d*(.440 if big else .425)+n0*.0,d*(.505 if big else .455)],.020 if big else .011,.008,'gold',n=8,ref=n0,w='@clock'));P+= [_bar(d,.330,.290 if big else .305,.0075 if big else .0045,.007,'glow' if big else 'gold','@clock')]
        if big:P+=gem(d*.371+n0*.014,n0,d,.012,.016,'gem','gold','rhomb',w='@clock')
    for i in range(6):a=(i+.5)/6*2*math.pi;d=A(math.sin(a),math.cos(a),0);P.append(tube([d*.30,d*.18+A(0,0,-.01),d*.05],.0050,'gold',n=8,k=6,w='@clock'))
    P+=[spike([[0,-.05,.012],[0,.10,.014],[0,.27,.012]],.012,.004,'gold',n=10,ref=A(0,0,1),w='@hmin'),spike([[0,-.04,.018],[0,.07,.020],[0,.175,.018]],.016,.004,'glow',n=10,ref=A(0,0,1),w='@hhour')]
    P+=gearp(.115,12,.022,.62,'gold',6,w='@gearA');P+=gearp(.085,10,.020,.58,'teal',5,w='@gearB');P+=gearp(.070,9,.018,.55,'gold',5,w='@gearC')
    zc=Lv['chest']+.20
    # ---- trượng đồng hồ cát
    st,y1=staff(1.72,.0125,'metal','gold',base=.44,rings=5);P+=st;W='@weapon'
    P+=[lathe([(0,.0),(.052,.0),(.060,.008),(.052,.016),(0,.016)],'gold',32,o=(0,y1,0),w=W),lathe([(0,.0),(.052,.0),(.060,.008),(.052,.016),(0,.016)],'gold',32,o=(0,y1+.166,0),w=W),lathe([(.046,.016),(.044,.040),(.028,.068),(.008,.091),(.028,.114),(.044,.142),(.046,.166)],'glass',28,o=(0,y1,0),w=W),lathe([(.0,.018),(.038,.020),(.030,.040),(.0,.056)],'sand',24,o=(0,y1,0),w=W),lathe([(.0,.112),(.022,.120),(.036,.138),(.0,.140)],'sand',24,o=(0,y1,0),w=W)]
    for i in range(4):a=i/4*2*math.pi+.785;d=A(math.cos(a),0,math.sin(a));P.append(tube([d*.054+A(0,y1+.012,0),d*.064+A(0,y1+.091,0),d*.054+A(0,y1+.170,0)],.0045,'gold',n=8,k=6,w=W))
    P.append(ring3(.115,.0055,'gold',60,o=(0,y1+.091,0),w=W,flat=1.4))
    for i in range(12):a=i/12*2*math.pi;d=A(math.cos(a),math.sin(a),0);P.append(spike([d*.112+A(0,y1+.091,0),d*.130+A(0,y1+.091,0),d*(.165 if i%3==0 else .142)+A(0,y1+.091,0)],.010 if i%3==0 else .006,.005,'gold',n=6,ref=A(0,0,1),w=W))
    P.append(spike([[0,y1+.18,0],[0,y1+.24,0],[0,y1+.36,0]],.018,.010,'gold',edge='glow',n=10,ref=A(0,0,1),w=W))
    pv=[0,zc,-.175];ND=dict(clock=dict(parent='chest',pivot=[0,0,0],at=pv,anim='spin',sp=.10),hmin=dict(parent='chest',pivot=[0,0,0],at=pv,anim='spin',sp=-.9),hhour=dict(parent='chest',pivot=[0,0,0],at=pv,anim='spin',sp=-.25),gearA=dict(parent='chest',pivot=[0,0,0],at=[-.40,zc-.30,-.16],anim='spin',sp=.8),gearB=dict(parent='chest',pivot=[0,0,0],at=[.40,zc-.28,-.16],anim='spin',sp=-1.1),gearC=dict(parent='chest',pivot=[0,0,0],at=[.31,zc+.36,-.19],anim='spin',sp=1.3),weapon=wnode('R',True));return P,M,ND
def _bar(d,r0,r1,w,t,m,W):
    s=A(d[1],-d[0],0);n=A(0,0,1);v=[]
    for z in(-t/2,t/2):
        for r,q in((r0,-w),(r0,w),(r1,w),(r1,-w)):v.append(d*r+s*q+n*z)
    f=[[4,5,6],[4,6,7],[0,2,1],[0,3,2]]+[x for i in range(4) for x in([i,(i+1)%4,4+(i+1)%4],[i,4+(i+1)%4,4+i])];v=np.array(v);f=np.array(f);c=v.mean(0);nn=np.cross(v[f[:,1]]-v[f[:,0]],v[f[:,2]]-v[f[:,0]]);fl=(nn*(v[f].mean(1)-c)).sum(1)<0;f[fl]=f[fl][:,::-1];return Part(v,f,m,None,W)
