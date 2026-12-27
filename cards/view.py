# ghép thử: view.py id... -> xem nhanh lớp tướng + hiệu ứng trên nền
import numpy as np,cv2,json,sys,os
def rd(p,W,H):
    a=np.frombuffer(open(p,'rb').read(),np.float16).reshape(H,W,4)[::-1].astype(np.float32);a=np.nan_to_num(a,nan=0,posinf=60,neginf=0);return np.clip(a,0,60)
def aces(x):
    a=x*(2.51*x+.03);b=x*(2.43*x+.59)+.14;return np.clip(a/b,0,1)
out=[]
for i in sys.argv[1:]:
    m=json.load(open(f'raw/{i}.json'));W,H=m['W'],m['H'];h=rd(f'raw/{i}.h',W,H);f=rd(f'raw/{i}.f',W,H) if os.path.exists(f'raw/{i}.f') else np.zeros_like(h)
    print(i,'h max',h[...,:3].max(),'a',h[...,3].min(),h[...,3].max(),'f',f[...,:3].max(),f[...,3].max(),'head',m['head'])
    al=np.clip(h[...,3:],0,1);bg=np.zeros((H,W,3),np.float32)+np.array([.03,.035,.06])
    c=bg*(1-al)+h[...,:3]
    fx=f[...,:3];c2=c*(1-np.clip(f[...,3:],0,1)*0)+fx
    for z in(c,fx,c2):out.append((aces(z*1.1)[...,::-1]**(1/2.2)*255).astype(np.uint8))
R=[np.hstack(out[k:k+3]) for k in range(0,len(out),3)];cv2.imwrite('/tmp/v.jpg',np.vstack(R),[1,90])
