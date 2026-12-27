import sys,cv2,numpy as np,importlib,time
from paint import *
def sheet(mod,out,only=None,cols=5,z=1.):
    I=importlib.import_module(mod).I;K=[k for k in I if (I[k].__module__==mod) and (not only or any(k.startswith(o) for o in only))];n=192;r=(len(K)+cols-1)//cols;g=np.full((r*(n+8),cols*(n+8)+90,3),14,np.uint8)
    for i,k in enumerate(K):
        o=I[k]().out();y,x=divmod(i,cols);g[y*(n+8)+4:y*(n+8)+4+n,x*(n+8)+4:x*(n+8)+4+n]=o
        if x==cols-1 or 1: m=cv2.resize(o,(36,36),interpolation=cv2.INTER_AREA);yy=y*(n+8)+4+x*39;g[yy:yy+36,cols*(n+8)+20:cols*(n+8)+56]=m
    cv2.imwrite(out,g if z==1 else cv2.resize(g,None,fx=z,fy=z,interpolation=cv2.INTER_CUBIC))
if __name__=='__main__': sheet(sys.argv[1],sys.argv[2],sys.argv[3].split(',') if len(sys.argv)>3 else None)
