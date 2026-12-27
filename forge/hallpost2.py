import sys,cv2,numpy as np;N=sys.argv[1]
im=cv2.imread(f'/home/claude/forge/hall/{N}/hall.png').astype(np.float32)/255;H,W=im.shape[:2];Y,X=np.mgrid[0:H,0:W].astype(np.float32);sx=W/800;cx,cy=400*sx,132*sx
lin=np.where(im<=.04045,im/12.92,((im+.055)/1.055)**2.4).astype(np.float32)
# sương xa theo độ sâu ước lượng: gần cửa sổ dày hơn
r=np.hypot((X-cx)/W,(Y-cy)/H*.8);hz=np.exp(-(r/.26)**2)*.045+np.exp(-(r/.55)**2)*.016;lin+=np.array([1.,.62,.55],np.float32)*hz[...,None]
# tia sáng toả từ cửa sổ
b=np.clip(lin-.55,0,3);q=cv2.resize(b,(W//4,H//4),interpolation=cv2.INTER_AREA);acc=np.zeros_like(q);w=1.;h_,w_=q.shape[:2];tot=0
for i in range(60):
    s=1+i*.022;M=np.float32([[s,0,cx/4*(1-s)],[0,s,cy/4*(1-s)]]);acc+=cv2.warpAffine(q,M,(w_,h_),flags=cv2.INTER_LINEAR)*w;tot+=w;w*=.955
acc=cv2.resize(cv2.GaussianBlur(acc/tot,(0,0),2),(W,H),interpolation=cv2.INTER_CUBIC);lin+=acc*np.array([1.,.86,.92],np.float32)*.50
for s,k in((6,.10),(18,.08),(60,.07)):
    q=cv2.resize(b,(W//8,H//8),interpolation=cv2.INTER_AREA);lin+=cv2.resize(cv2.GaussianBlur(q,(0,0),s*W/2400*2/2),(W,H),interpolation=cv2.INTER_CUBIC)*k
lin*=1.06;t=np.clip((lin*(2.51*lin+.03))/(lin*(2.43*lin+.59)+.14),0,1);o=np.where(t<=.0031308,t*12.92,1.055*np.maximum(t,1e-6)**(1/2.4)-.055)
o=cv2.GaussianBlur(o.astype(np.float32),(0,0),.6);cv2.imwrite(f'/home/claude/game3/art/hall-{N}.webp',(np.clip(o,0,1)*255).astype(np.uint8),[cv2.IMWRITE_WEBP_QUALITY,84]);cv2.imwrite('/tmp/hall.jpg',cv2.resize((np.clip(o,0,1)*255).astype(np.uint8),(1400,788),interpolation=cv2.INTER_AREA),[1,90])
import os;print(os.path.getsize(f'/home/claude/game3/art/hall-{N}.webp')//1024,'KB')
