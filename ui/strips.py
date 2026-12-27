import cv2,numpy as np,sys,os,glob,importlib
IC=lambda:[importlib.import_module(m) for m in sorted((os.path.basename(f)[:-3] for f in glob.glob('/home/claude/ui/ic*.py')),key=lambda m:int(m[2:])) if m not in('ic1','ic3','ic4')] and importlib.import_module('ic6')
from concurrent.futures import ProcessPoolExecutor
def job(a):
    ic6=IC();return a,ic6.I[a]().out()
if __name__=='__main__':
    only=sys.argv[1:];ic6=IC();L=list(ic6.I)
    if only: L=[x for x in L if any(x.startswith(o) for o in only)]
    os.makedirs('/home/claude/game3/art/sk',exist_ok=True)
    with ProcessPoolExecutor(2) as ex: R=dict(ex.map(job,L,chunksize=4))
    H=sorted({k.split('_')[0] for k in R});tot=0
    for h in H:
        ks=['b','q','e','r','u']+[q for q in('q2','r2','q3','r3','x3','x4','x5') if f'{h}_{q}' in ic6.I];im=np.hstack([R[f'{h}_{k}'] for k in ks]);f=f'/home/claude/game3/art/sk-{h}.webp';cv2.imwrite(f,im,[cv2.IMWRITE_WEBP_QUALITY,86]);tot+=os.path.getsize(f)
    print(len(R),'icons',tot//1024,'KB')
