# cắt sát, tăng chiều sâu, ghép tờ ảnh cho game
import cv2,numpy as np,json,re
O='coin,coins1,coins2,coins3,dust,dust2,gift,x,r-core,r-claw,r-glass,r-boot,r-fang,r-rage,r-ward,r-pinion,r-lens,r-cell,i-atk,i-sh,i-en,i-spd,i-tp,i-horn,b-R,b-SR,b-SSR,b-UR,b-EX,h0,h1,h2,h3,h4,h5,h6,h7,k0,k1,k2,k3,k4,k5,k6,k7,k8,bag,map,soul,lock,gear,shop,b-SX,gem'.split(',')
N=192;C=8;R=-(-len(O)//C);S=np.zeros((R*N,C*N,4),np.float32)
def kuwa(c,al,r=2):
    """gộp mảng như nét cọ: chọn góc ít nhiễu nhất quanh mỗi điểm"""
    p=np.dstack([c*al,al]);k=r+1;m=cv2.boxFilter(p,-1,(k,k),normalize=True,borderType=cv2.BORDER_REPLICATE);q=cv2.boxFilter((c*al).mean(-1)**2,-1,(k,k),normalize=True,borderType=cv2.BORDER_REPLICATE);v=q-m[...,:3].mean(-1)**2+np.clip(1-m[...,3],0,1)*4;d=r/2
    B=None
    for sx in(-1,1):
        for sy in(-1,1):
            M=np.float32([[1,0,sx*d],[0,1,sy*d]]);h,w=v.shape;mm=cv2.warpAffine(m,M,(w,h),borderMode=cv2.BORDER_REPLICATE);vv=cv2.warpAffine(v,M,(w,h),borderMode=cv2.BORDER_REPLICATE)
            if B is None:B,V=mm.copy(),vv.copy()
            else:t=vv<V;B[t]=mm[t];V=np.minimum(V,vv)
    return np.where(B[...,3:]>.55,B[...,:3]/np.maximum(B[...,3:],1e-3),c)
for i,n in enumerate(O):
    a=cv2.imread(f'/home/claude/forge/ico3/{n}.png',-1).astype(np.float32)/255;al=a[...,3:];ys,xs=np.where(al[...,0]>.04);x0,x1,y0,y1=xs.min(),xs.max()+1,ys.min(),ys.max()+1;w=max(x1-x0,y1-y0);cx,cy=(x0+x1)/2,(y0+y1)/2;s=(N-14)/w
    c=a[...,:3];sl=(al>.92).astype(np.float32);g_=cv2.GaussianBlur(np.dstack([c*sl,sl]),(0,0),2.2);c=np.where(al>.92,c,g_[...,:3]/np.maximum(g_[...,3:],1e-3)*(g_[...,3:]>.02)+c*(g_[...,3:]<=.02));c=c*.45+kuwa(c,al,3)*.55
    # khối: sáng dịu từ góc trên trái, đậm dần xuống dưới; mép tối mảnh cho tách nền
    l=c.mean(-1,keepdims=True);c=l+(c-l)*1.06;c=c+(c-.42)*(1-np.abs(2*c-1))*.50;h,w_=c.shape[:2];Y,X=np.mgrid[0:h,0:w_].astype(np.float32);t=np.clip(((X-x0)/(x1-x0)*.45+(Y-y0)/(y1-y0)*.95),0,1.3)[...,None];c=c*(1.16-.30*t);e=cv2.erode(al[...,0],np.ones((5,5)));c=c*(1-.34*np.clip(al[...,0]-cv2.GaussianBlur(e,(0,0),1.4),0,1))[...,None]
    c=np.where(c>.80,.80+(c-.80)*.45,c);p=np.dstack([np.clip(c,0,1)*al,al]);M=np.float32([[s,0,N/2-cx*s],[0,s,N/2-1-cy*s]]);big=cv2.warpAffine(p,M*2,(2*N,2*N),flags=cv2.INTER_CUBIC);q=np.clip(cv2.resize(big,(N,N),interpolation=cv2.INTER_AREA),0,1);al=q[...,3:];c=np.clip(q[...,:3]/np.maximum(al,1e-3),0,1);in_=(al>.35).astype(np.float32);g2=cv2.GaussianBlur(np.dstack([c*in_,in_]).astype(np.float32),(0,0),1.6);fl=g2[...,:3]/np.maximum(g2[...,3:],1e-3);c=np.where(al>.35,c,fl);c=np.clip(c+(c-cv2.GaussianBlur(c.astype(np.float32),(0,0),1.0))*.42,0,1)
    sh=np.roll(cv2.GaussianBlur(al[...,0],(0,0),4),4,0)[...,None]*.55;A=al+sh*(1-al);rgb=c*al/np.maximum(A,1e-4);r,k=divmod(i,C);S[r*N:(r+1)*N,k*N:(k+1)*N]=np.dstack([rgb,A])
cv2.imwrite('/home/claude/game3/art/ui-ico.webp',(np.clip(S,0,1)*255+.5).astype(np.uint8),[cv2.IMWRITE_WEBP_QUALITY,90]);print(json.dumps(O),S.shape)
b=S[...,:3]*S[...,3:]+np.array([.13,.09,.06])*(1-S[...,3:]);cv2.imwrite('/tmp/ic.png',(b*255).astype(np.uint8));import os;print(os.path.getsize('/home/claude/game3/art/ui-ico.webp')//1024,'KB')
