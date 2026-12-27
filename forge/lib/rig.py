from base import *
def frm(d):
    """xoay đưa -y về hướng d (cung ngắn nhất)"""
    d=np.asarray(d,float);d=d/np.linalg.norm(d);a=np.array([0,-1.,0]);v=np.cross(a,d);c=a@d;K=np.array([[0,-v[2],v[1]],[v[2],0,-v[0]],[-v[1],v[0],0]]);return np.eye(3)+K+K@K/(1+c)
def T4(R=None,p=(0,0,0)):
    M=np.eye(4)
    if R is not None:M[:3,:3]=R
    M[:3,3]=p;return M
def rotab(a,b):
    a=np.asarray(a,float);b=np.asarray(b,float);b=b/np.linalg.norm(b);v=np.cross(a,b);c=float(a@b)
    if c<-.999:return np.diag([1.,-1.,-1.])
    K=np.array([[0,-v[2],v[1]],[v[2],0,-v[0]],[-v[1],v[0],0]]);return np.eye(3)+K+K@K/(1+c)
PAR=dict(slL='elL',slR='elR',spine='hips',chest='spine',neck='chest',head='neck',shL='chest',shR='chest',elL='shL',elR='shR',haL='elL',haR='elR',thL='hips',thR='hips',knL='thL',knR='thR',foL='knL',foR='knR',hq='hips',tHL='hq',tHR='hq',kHL='tHL',kHR='tHR',fHL='kHL',fHR='kHR')
class Rig:
    """khung xương trùng với bản chạy trong game"""
    def __init__(s,b):
        J=b.j;B={n:T4(None,J[n]) for n in('hips','spine','chest','neck','head')};s.off={}
        for S in 'LR':
            q1=frm(J['el'+S]-J['sh'+S]);q2=frm(J['ha'+S]-J['el'+S]);q3=frm(J['kn'+S]-J['th'+S]);q4=frm(J['fo'+S]-J['kn'+S]);B['sh'+S]=T4(q1,J['sh'+S]);B['el'+S]=T4(q2,J['el'+S]);B['ha'+S]=T4(q2,J['ha'+S]);B['th'+S]=T4(q3,J['th'+S]);B['kn'+S]=T4(q4,J['kn'+S]);B['fo'+S]=T4(None,J['fo'+S]);B['sl'+S]=T4(q2,J['ha'+S])
        if 'hq' in J:
            B['hq']=T4(None,J['hq'])
            for S in 'LR':q1=frm(J['kH'+S]-J['tH'+S]);q2=frm(J['fH'+S]-J['kH'+S]);B['tH'+S]=T4(q1,J['tH'+S]);B['kH'+S]=T4(q2,J['kH'+S]);B['fH'+S]=T4(None,J['fH'+S])
        else:
            for n in('hq','tHL','tHR','kHL','kHR','fHL','fHR'):B[n]=np.eye(4)
        s.ex='hq' in J;s.B=B;L=lambda a,b_:np.linalg.norm(J[b_]-J[a])
        for n,p in PAR.items():
            if not s.ex and n in('hq','tHL','tHR','kHL','kHR','fHL','fHR'):s.off[n]=np.zeros(3);continue
            if n[:2] in('kH','fH'):s.off[n]=np.array([0,-L(p,n),0]);continue
            if n[:2]=='sl':s.off[n]=np.array([0,-L(p,'ha'+n[2]),0])
            elif n[:2] in('el','ha','kn','fo'):s.off[n]=np.array([0,-L(p,n),0])
            else:s.off[n]=J[n]-J[p]
        s.off['hips']=J['hips']
    def world(s,pose=None):
        """pose: tên -> (rx,ry,rz) thứ tự XYZ như three.js; None = tư thế gốc lúc bind"""
        if not pose:return {k:v.copy() for k,v in s.B.items()}
        W={}
        for n in JN:
            if not s.ex and n in('hq','tHL','tHR','kHL','kHR','fHL','fHR'):W[n]=np.eye(4);continue
            r=pose.get(n,(0,0,0));R=rotx(r[0])@roty(r[1])@rotz(r[2]);o=np.array(s.off[n],float)
            if n[:2]=='sl' and n not in pose:g=W[PAR[n]][:3,:3].T@np.array([0,-1.,0]);R=rotab((0,0,-1.),g*.9+np.array([0,0,-.42]))
            if n=='hips':o=o+np.array(pose.get('root',(0,0,0)));W[n]=T4(R,o)
            else:W[n]=W[PAR[n]]@T4(R,o)
        return W
