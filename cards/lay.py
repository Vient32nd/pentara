import numpy as np,cv2,json,sys
i=sys.argv[1];m=json.load(open(f'raw/{i}/m.json'));W,H=m['W'],m['H']
def rd(k):return np.frombuffer(open(f'raw/{i}/{k}','rb').read(),np.float16).reshape(H,W,3)[::-1].astype(np.float32)
def aces(x):return np.clip(x*(2.51*x+.03)/(x*(2.43*x+.59)+.14),0,1)
o=[]
for k in 'B E F K D R1 R2 U'.split():
    a=rd(k);print(k,a.mean(),np.percentile(a,99.5),a.max());g=(aces(a)**(1/2.2)*255)[...,::-1].astype(np.uint8);g=cv2.resize(g,(480,640),interpolation=cv2.INTER_AREA);cv2.putText(g,k,(10,30),0,1,(255,255,255),2);o.append(g)
cv2.imwrite('/tmp/v.jpg',np.vstack([np.hstack(o[:4]),np.hstack(o[4:])]),[1,90])
