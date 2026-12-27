import sys;sys.path.insert(0,'/home/claude/forge/lib')
from hair import *
view=sys.argv[1] if len(sys.argv)>1 else 'q';out=sys.argv[2] if len(sys.argv)>2 else '/tmp/v1.png';spp=int(sys.argv[3]) if len(sys.argv)>3 else 32
b=Body('M');f=Face(b,ear=.016,eyeh=.74,tilt=.006,browang=.5,smile=.15);reset();setup(640,760,spp,(.035,.03,.05))
D='/home/claude/forge/out/valdemar'
P,M=face_parts(f,D,skin='#efe0e2',iris='#e0203c',iris2='#ffb0a0',brow='#6a6078',line='#1c0a18',pupil='slit',emit=.6,fang=0,lips='#a04058',shad=.75,shadow='#7a3a6a',blush=.06,contour=.62,warm=[.74,.50,.60])
h=Hair(b,f);line=lambda a:np.interp(a,[0,25,45,62,78,95,120,150,180],[.138,.136,.126,.10,.062,.072,.03,-.02,-.035]);hp=[h.cap(line)]
r=h.rg
# tóc vuốt ngược: hàng chân tóc trước trán rồi các lớp trên đỉnh và hai bên
back=lambda p,t:A(0,0,-.42*(1-t)**2)
for ring,(e0,nn,L,w) in enumerate([(66,15,.50,.017),(76,13,.52,.018),(86,9,.50,.018)]):
    for i in range(nn):
        az=(i-(nn-1)/2)/((nn-1)/2)*(62 if ring==0 else 78 if ring==1 else 95);yl=line(abs(az))
        # tìm el trên đường chân tóc
        best=None
        for el in np.arange(10,88,3):
            p,d=h.scalp(az,el)
            if p[1]-h.H[1]>yl+(ring*.020):best=(p,d,el);break
        if best is None:continue
        p,d,el=best;dr=nrm(A(math.sin(az*D2)*.35,.55-.25*ring,-.9));C=h.flow(p-d*.004,dr,L*r.uniform(.85,1.12),n=26,grav=.42,style=back,off=.007+.005*(2-ring),boff=.03,stiff=.5,wave=.005,wf=1.2,stick=1.3,sl=.42,ph=r.uniform(0,6));hp+=h.clump(C,w*r.uniform(.9,1.15),2)
for s_ in(1,-1):
    for j,(az,el,L) in enumerate([(84,34,.46),(92,24,.44),(102,14,.42),(114,4,.42),(128,-6,.40),(142,-12,.40),(158,-16,.40),(172,-18,.40),(98,44,.48),(112,34,.48),(128,24,.48),(146,14,.46),(166,8,.46)]):
        p,d=h.scalp(az*s_,el);C=h.flow(p-d*.004,nrm(A(s_*.15,-.15,-.9)),L*r.uniform(.9,1.1),n=22,grav=.6,style=back,off=.007+.005*(j>7),boff=.03,stiff=.5,wave=.005,wf=1.2,stick=1.2,sl=.4,ph=r.uniform(0,6));hp+=h.clump(C,.018,2)
# vài sợi buông trước mặt
for (az,el,L,w,x) in[(10,66,.25,.0095,.9),(-13,66,.22,.008,-1.0),(18,68,.17,.006,1.3),(-22,66,.15,.005,-1.4)]:
    p,d=h.scalp(az,el);C=h.flow(p,nrm(A(x*.5,.35,1)),L,n=26,grav=.55,off=.013,stiff=.62,style=lambda p,t,x=x:A(x*.10*(1-t),0,.12*(1-t)));hp.append(h.lock(C,w,sway=False))
P+=hp;tx=hair_tex(D+'/hair.png','#9a94b4','#e4e0f0','#ffffff');M['hair']=hair_mat('hair',tx)
k=np.isin(b.B['mi'],[i for i,n in enumerate(b.B['mats']) if 'SKIN' in n]);sk=cv2.imread(tfile(b.h['src'],'Body_00'));sk=(np.clip(sk/255.*(hexf('#efe0e2')[::-1]/np.array([.79,.87,.965])),0,1)*255).astype(np.uint8);cv2.imwrite(D+'/body.png',sk)
bm=pmat('body','#fff',0,.45,tex=D+'/body.png',vcol=False);obj('body',b.v,b.t,[bm],luv=b.tuv)
place(merge(b,P),M)
y=b.j['head'][1]+.07;area([1.3,y+1.0,1.7],[0,y,0],38,.9,'#fff2e6');area([-1.5,y+.7,-1.3],[0,y,0],95,.6,'#a070ff');area([1.5,y+.2,-1.5],[0,y,0],60,.6,'#ff5a70');area([-1.6,y+.1,1.6],[0,y,0],7,1.6,'#b0b8ff')
if view=='q':cam([.80,y+.02,1.75],[.0,y-.015,-.02],14)
elif view=='f':cam([0,y,1.9],[0,y-.01,0],13)
elif view=='s':cam([1.95,y+.02,.05],[0,y-.03,-.03],15)
elif view=='b':cam([.9,y+.2,-1.9],[0,y-.12,0],24)
render(out)
