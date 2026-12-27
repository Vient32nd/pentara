"""cut.py: kiểu tóc cắt lớp. Mỗi lọn chạy từ xoáy đỉnh đầu, nằm sát da đầu rồi mới tách ngọn, nên không có vòng cục ở chân tóc"""
from q12 import *
from common import obst_,tuck
def cut(c,cols,style,bang,line='peak',streak=.22,seed=7,top=None,topw=.019):
    """style: hàng từ dưới lên, mỗi hàng dict(n,az=(a0,a1),e0,e1,w,out,L,g,tw,lift): góc quanh đầu, cao độ gốc và ngọn, bản rộng, độ phồng, phần đuôi rời, trọng lực, xoắn ngang (độ), hất ngọn ra ngoài
    bang: (góc gốc, x trán, x ngọn, y ngọn, bản rộng)"""
    h=Hair(c.b,c.f);c.M['hair']=hair_mat('hair',hair_tex(c.D+'/hair.png',*cols,streak=streak));obst_(h,c.P);c.P.append(h.cap(LINE[line]));r=np.random.default_rng(seed);W_=lambda a:(a+180)%360-180
    for q in style:
        a0,a1=q['az'];n=q['n']
        for i in range(n):
            az=lerp(a0,a1,(i+.5)/n)+r.uniform(-.22,.22)*(a1-a0)/n;tw=q.get('tw',0);tw=tw(az) if callable(tw) else tw;C=[];out=q.get('out',.016)
            e0=q['e0']+r.uniform(-3,3);e1=q['e1']+r.uniform(-5,5)
            for t in np.linspace(0,1,9):
                a=W_(az*1.+tw*t**1.3);e=lerp(e0,e1,t);p,d=h.scalp(a,e);C.append(p+d*(.004+out*math.sin(min(1,.12+t*.95)*math.pi*.62)))
            C=np.array(C);T=nrm(C[-1]-C[-3]);nn=nrm(C[-1]-h.c);L=q.get('L',.05)*r.uniform(.8,1.2);lf=q.get('lift',.3);g=q.get('g',.3)
            if L>.16:
                F=h.flow(C[-1],nrm(T+nn*lf),L,n=max(14,int(L*26)),grav=g,style=lambda p,t:A(0,0,q.get('bk',-.3)*(1-t)),off=.010+out*.4,boff=.034,stiff=.6,wave=q.get('wave',.02),wf=1.5,ph=r.uniform(0,6));C=np.vstack([C[:-1],F]);n0=len(C);C=tuck(h,C);C=h.push(C,.014) if len(C)==n0 else C
            else:
                k=np.linspace(0,1,6)[1:,None];C=np.vstack([C,C[-1]+T*L*k+nn*lf*L*k**1.6-A(0,1,0)*g*L*k**2])
            c.P+=h.clump(cr(C,26 if L<=.16 else 40),q['w']*r.uniform(.92,1.2),q.get('sub',1),spread=.75,root=.55,tip=q.get('tip',1.35),sway=L>.10)
    at=facefn(c.f)
    for b_ in bang:
        az,xm,xe,ye,w=b_[:5];o=b_[5] if len(b_)>5 else .010
        P=[h.scalp(az*.55,87)[0]+A(0,.008,0)]+[h.scalp(az*k,e)[0]+h.scalp(az*k,e)[1]*q_ for k,e,q_ in((.75,76,.016),(.92,64,.022),(1.,53,.022))]
        P+=[at(np.array([xm]),np.array([.112]),o+.012)[0],at(np.array([(xm+xe*1.5)/2.5]),np.array([lerp(.112,ye,.55)]),o+.006)[0],at(np.array([xe]),np.array([ye]),o*.9)[0]]
        c.P+=h.clump(cr(P,30),w,3,spread=.65,sway=False,root=.5,tip=1.5)
    return h
