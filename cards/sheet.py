# sheet.py out.jpg cột id,id... : ghép thẻ hoàn chỉnh (nền + khung + tướng) để xem
import cv2,numpy as np,sys,json,os
RAR=dict(rhen='C',grumak='R',thorne='R',seiran='R',axiom='SR',ignara='SR',tuyet='SR',umbra='SR',arden='SR',vesper='SSR',valdemar='SSR',voltar='SSR',tamae='SSR',damien='SSR',grace='SSR',felix='SSR',kairon='UR',ozrath='UR',astraea='UR',equinox='UR',drake='UR')
FD='/home/claude/game3/art/fr-%s.webp' if os.path.exists('/home/claude/frames/done') else '/home/claude/frames/%s.png'
L=lambda p:cv2.imread(p,-1).astype(np.float32)
def over(b,a,x,y):
    h,w=a.shape[:2];y0,x0=max(0,y),max(0,x);A=a[y0-y:,x0-x:][:b.shape[0]-y0,:b.shape[1]-x0];al=A[...,3:]/255;b[y0:y0+A.shape[0],x0:x0+A.shape[1]]=b[y0:y0+A.shape[0],x0:x0+A.shape[1]]*(1-al)+A[...,:3]*al
def card(i,cw=380):
    ch=cw*4//3;W,H=int(cw*1.17),int(ch*1.15);b=np.zeros((H,W,3),np.float32)+np.array([58,38,30.]);cx,cy=(W-cw)//2,(H-ch)//2;k=L(f'out/{i}-k.webp');wx,wy=cw*.084,ch*.064;ww,wh=cw-2*wx,ch-2*wy;K=cv2.resize(k,(int(ww*1.08),int(wh*1.08)),interpolation=cv2.INTER_AREA);ox,oy=int(ww*.04),int(wh*.04);x0,y0=int(cx+wx),int(cy+wy);b[y0:y0+int(wh),x0:x0+int(ww)]=K[oy:oy+int(wh),ox:ox+int(ww),:3]
    sz=(int(cw*1.13636),int(ch*1.13636));of=(cx-int(cw*.0682),cy-int(ch*.0682));f=cv2.resize(L(FD%RAR[i]),sz,interpolation=cv2.INTER_AREA);over(b,f,*of);h=cv2.resize(L(f'out/{i}-h.webp'),sz,interpolation=cv2.INTER_AREA);over(b,h,*of);return b
n=int(sys.argv[2]);O=[card(i) for i in sys.argv[3].split(',')];O+=[O[0]*0+45]*((-len(O))%n);cv2.imwrite(sys.argv[1],np.vstack([np.hstack(O[k:k+n]) for k in range(0,len(O),n)]).clip(0,255).astype(np.uint8),[1,91])
