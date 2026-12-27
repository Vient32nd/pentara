import cv2,numpy as np,sys
def over(f,bg=(40,24,30),sc=1.):
    a=cv2.imread('/home/claude/game3/art/'+f+'.webp',-1)
    if a.ndim==2 or a.shape[2]==3: a=np.dstack([a[...,:3],np.full(a.shape[:2],255,np.uint8)])
    if sc!=1: a=cv2.resize(a,None,fx=sc,fy=sc,interpolation=cv2.INTER_AREA if sc<1 else cv2.INTER_CUBIC)
    h,w=a.shape[:2];y,x=np.mgrid[0:h,0:w];b=np.where(((x//16+y//16)%2)[...,None],np.array(bg,np.float32),np.array(bg,np.float32)*.7);al=a[...,3:]/255.;return (a[...,:3]*al+b*(1-al)).astype(np.uint8)
def grid(rows,out,pad=8):
    R=[]
    for r in rows:
        h=max(i.shape[0] for i in r);R.append(np.hstack([np.vstack([i,np.full((h-i.shape[0],i.shape[1],3),12,np.uint8)]) if 1 else i for i in r]+[]))
    W=max(r.shape[1] for r in R);cv2.imwrite(out,np.vstack([np.hstack([r,np.full((r.shape[0],W-r.shape[1],3),12,np.uint8)]) for r in R]),[1,92])
if __name__=='__main__':
    grid([[over('fr-'+r,sc=.62) for r in('C','R','SR','SSR','UR')]+[over('cback',sc=.62)],[over('ring-s'),over('ring-u'),over('ring-p'),over('ring-m'),over('panel')],[over('btn-gold'),over('btn-blue'),over('btn-red')],[over('btn-dark'),over('plate'),over('bar')],[over('rar')]],'/tmp/k1.jpg')
    grid([[over('ui-ic')],[over('w-logo',sc=.8),over('w-ko',sc=.8)],[over('w-win',sc=.6),over('w-lose',sc=.6)],[over('w-vs',sc=.6),over('w-go',sc=.6),over('w-r1',sc=.6)],[over('w-r2',sc=.5),over('w-r3',sc=.5),over('w-time',sc=.5)]],'/tmp/k2.jpg')
