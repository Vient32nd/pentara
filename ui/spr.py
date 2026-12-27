# sprite chụp từ mô hình thật, dán vào biểu tượng chiêu
import cv2,numpy as np,functools
C='/home/claude/cards/'
@functools.lru_cache(None)
def hero(h):
    im=cv2.imread(f'/tmp/{h}_bust.png').astype(np.float32);d=np.abs(im-im[4,4]).max(-1);m=(d>13).astype(np.uint8);m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((5,5),np.uint8));cs,_=cv2.findContours(m,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE);m=np.zeros_like(m);cv2.drawContours(m,[c for c in cs if cv2.contourArea(c)>60],-1,1,-1);a=cv2.GaussianBlur(m.astype(np.float32),(0,0),.8);a=a*np.clip((a.shape[0]-np.arange(a.shape[0]))/(a.shape[0]*.22),0,1)[:,None].astype(np.float32);im=np.clip(im/255*1.2,0,1)*a[...,None];return np.dstack([im,a])
@functools.lru_cache(None)
def hand():
    im=cv2.imread('/tmp/bodhi_fronth.png').astype(np.float32);d=np.abs(im-im[4,4]).max(-1);m=(d>16).astype(np.uint8);m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((5,5),np.uint8));a=cv2.GaussianBlur(m.astype(np.float32),(3,3),0);y,x=np.where(m>0);sl=np.s_[max(0,y.min()-3):y.max()+3,max(0,x.min()-3):x.max()+3];im=np.clip(im/255*1.25,0,1)*a[...,None];return np.dstack([im,a])[sl]
def put(o,sp,x,y,h,r=0,gc='#ffffff',g=.8,cen=(.5,.5),tint=None,al=1.):
    """o: BGR 0..1 vuông; x,y -1..1; h: chiều cao theo nửa khung"""
    N=o.shape[0];H,W=sp.shape[:2];k=h*N/2/H;c,s=np.cos(r)*k,np.sin(r)*k;X=(x+1)*N/2;Y=(y+1)*N/2;cx,cy=W*cen[0],H*cen[1]
    q=cv2.GaussianBlur(sp,(0,0),max(.01,.35/k)) if k<.6 else sp
    w=cv2.warpAffine(q,np.float32([[c,-s,X-c*cx+s*cy],[s,c,Y-s*cx-c*cy]]),(N,N),flags=cv2.INTER_LINEAR);a=w[...,3:]*al;col=np.array([int(gc[i:i+2],16)/255 for i in(5,3,1)],np.float32)
    gl=cv2.GaussianBlur(w[...,3],(0,0),N*.035)[...,None]*al;o=o+(1-o)*col*gl*g
    rgb=w[...,:3]
    if tint:t=np.array([int(tint[i:i+2],16)/255 for i in(5,3,1)],np.float32);l=rgb.mean(-1,keepdims=True);rgb=np.clip(l*t*1.7,0,1)*.75+rgb*.25
    return o*(1-a)+rgb*al
