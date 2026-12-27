import sys,cv2,numpy as np,os;N=sys.argv[1];OUT='/home/claude/game3/art/hall'+('' if N=='hall' else '-'+N)
im=cv2.imread(f'/home/claude/forge/hall/{N}/hall3.png').astype(np.float32)/255;H,W=im.shape[:2];Y,X=np.mgrid[0:H,0:W].astype(np.float32);cx,cy=.5*W,.297*H;k_=W/2560
lin=np.where(im<=.04045,im/12.92,((im+.055)/1.055)**2.4).astype(np.float32)
# màu sương lấy từ chính cửa sổ
wc=lin[int(cy-.12*H):int(cy+.12*H),int(cx-.07*W):int(cx+.07*W)].reshape(-1,3).mean(0);wc=wc/wc.max()
r=np.hypot((X-cx)/W,(Y-cy)/H*.62);hz=np.exp(-(r/.16)**2)*.055+np.exp(-(r/.42)**2)*.020;lin+=wc*hz[...,None]
# tia sáng toả từ cửa sổ
b=np.clip(lin-.50,0,3);q=cv2.resize(b,(W//4,H//4),interpolation=cv2.INTER_AREA);acc=np.zeros_like(q);w=1.;h_,w_=q.shape[:2];tot=0
for i in range(64):
    s=1+i*.026;M=np.float32([[s,0,cx/4*(1-s)],[0,s,cy/4*(1-s)]]);acc+=cv2.warpAffine(q,M,(w_,h_),flags=cv2.INTER_LINEAR)*w;tot+=w;w*=.955
acc=cv2.resize(cv2.GaussianBlur(acc/tot,(0,0),2),(W,H),interpolation=cv2.INTER_CUBIC);lin+=acc*.62
for s,k in((5,.16),(16,.13),(52,.12)):
    q=cv2.resize(b,(W//8,H//8),interpolation=cv2.INTER_AREA);lin+=cv2.resize(cv2.GaussianBlur(q,(0,0),s*k_),(W,H),interpolation=cv2.INTER_CUBIC)*k
lin*=1.05;t=np.clip((lin*(2.51*lin+.03))/(lin*(2.43*lin+.59)+.14),0,1);o=np.where(t<=.0031308,t*12.92,1.055*np.maximum(t,1e-6)**(1/2.4)-.055).astype(np.float32)
# nét: tăng chi tiết nhỏ sau khi khử nhiễu
g=cv2.GaussianBlur(o,(0,0),1.6*k_+.4);o=np.clip(o+(o-g)*.55,0,1);u=(o*255).astype(np.uint8)
cv2.imwrite(OUT+'.webp',u,[cv2.IMWRITE_WEBP_QUALITY,83]);cv2.imwrite(OUT+'-t.webp',cv2.resize(u,(640,360),interpolation=cv2.INTER_AREA),[cv2.IMWRITE_WEBP_QUALITY,82]);cv2.imwrite(f'/tmp/hall_{N}.jpg',cv2.resize(u,(1280,720),interpolation=cv2.INTER_AREA),[1,90]);print(N,os.path.getsize(OUT+'.webp')//1024,'KB')
