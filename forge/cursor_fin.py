import numpy as np,cv2
for i in(1,2):
    a=cv2.imread(f'c{i}.png',-1).astype(np.float32)/255;h=a.shape[0];c=(int((.70+.24)/3.36*h),int((1.72+.24)/3.36*h))
    yy,xx=np.mgrid[:h,:h];d=np.hypot(xx-c[0],yy-c[1])/h;g=np.exp(-(d/.13)**2)*.20
    col=np.array([1,.85,.35] if i==1 else[.25,.6,1.],np.float32);al=a[...,3:];rgb=a[...,:3]
    rgb=np.clip(rgb+g[...,None]*col*al,0,1);out=np.dstack([rgb,al]);cv2.imwrite(f'd{i}.png',(out*255).astype(np.uint8))
