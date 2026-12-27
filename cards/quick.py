import numpy as np,cv2,json,sys,base64
Q=json.load(open('raw/q.json'));W,H=Q['W'],Q['H']
def rd(p):
    a=np.frombuffer(open(p,'rb').read(),np.float16).reshape(H,W,4)[::-1].astype(np.float32);return np.clip(np.nan_to_num(a,nan=0,posinf=60,neginf=0),0,60)
def aces(x):
    return np.clip(x*(2.51*x+.03)/(x*(2.43*x+.59)+.14),0,1)
BG={}
def bg(m,k):
    if m=='ink':m,k=0,0
    if m not in BG:BG[m]=json.load(open(f'raw/bg{m}.json'))
    a=np.frombuffer(base64.b64decode(BG[m][k]),np.float16).reshape(320,240,4)[::-1,:,:3].astype(np.float32);a=np.clip(np.nan_to_num(a),0,20);return cv2.GaussianBlur(cv2.resize(a,(W,H),interpolation=cv2.INTER_CUBIC),(0,0),W/110)
out=[]
for i in Q['ids']:
    try:h=rd(f'raw/q-{i}.h');f=rd(f'raw/q-{i}.f')
    except Exception as e:print(i,e);continue
    b=bg(*Q['bg'][i])*.8;al=np.clip(h[...,3:],0,1);c=b*(1-al)+h[...,:3]+f[...,:3]
    g=cv2.GaussianBlur(np.maximum(c-.9,0),(0,0),W/40);c=c+g*.35
    o=(aces(c*1.0)**(1/2.2)*255)[...,::-1].astype(np.uint8).copy();cv2.putText(o,i,(6,H-8),0,.5,(255,255,255),1,cv2.LINE_AA);out.append(o)
n=min(7,max(3,int(np.ceil(np.sqrt(len(out)*1.9)))))
while len(out)%n:out.append(np.zeros((H,W,3),np.uint8))
cv2.imwrite(sys.argv[1],np.vstack([np.hstack(out[k:k+n]) for k in range(0,len(out),n)]),[1,90])
