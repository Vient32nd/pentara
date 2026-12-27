"""Xuất thẻ: <id>-k.webp nền trong khung, <id>-h.webp tướng cắt rời (vượt khung), <id>-b/0..4 cận từng mảnh.  python3 fin.py id,id|all [out]"""
import sys,os,json,numpy as np,cv2
sys.path.insert(0,'/home/claude/cards');import comp
from PIL import Image
OUT=os.environ.get('OUT','/home/claude/cards/out/');os.makedirs(OUT,exist_ok=True)
MG=.06;IX,IY=.084,.064;OV=.04
def save(p,a,q=84):
    a=(np.clip(a,0,1)*255+.5).astype(np.uint8);im=Image.fromarray(a,'RGBA' if a.shape[2]==4 else 'RGB');im.save(p,'WEBP',quality=q,method=6,alpha_quality=88)
def sm(a,b,x):t=np.clip((x-a)/(b-a),0,1);return t*t*(3-2*t)
# đặt lại khung hình: phóng quanh đầu, đưa đầu về đúng tầm mắt (z phóng, y đầu trong thẻ, x)
# (cỡ đầu so với thẻ, y đầu, x đầu, độ cân giữa)
FRM=dict(rhen=(.104,.33,.44),grumak=(.082,.34,None),thorne=(.092,.37,None),seiran=(.098,.36,.47),axiom=(.102,.33,None),ignara=(.100,.36,None),tuyet=(.098,.34,None),umbra=(.108,.34,None),arden=(.086,.35,.42),vesper=(.092,.385,None),valdemar=(.092,.35,None),voltar=(.088,.37,None),tamae=(.092,.37,None),damien=(.092,.36,None),grace=(.088,.36,None),felix=(.090,.38,None),kairon=(.094,.35,None),ozrath=(.088,.36,None),astraea=(.098,.36,None),equinox=(.090,.35,None),drake=(.086,.40,.42))
def main_(i,g=None):
    C,G,a,m=comp.compose(i,g);W,H=m['W'],m['H'];T,ty,tx=FRM.get(i,(.092,.35,None));z=T/m['hs'];hx,hy=m['head'][0]*.5+.5,.5-m['head'][1]*.5;c=1-2*MG;X0=(MG+c*tx) if tx is not None else hx+(.5-hx)*.45;Y0=MG+c*ty;Mx=np.float32([[z,0,(X0-hx*z)*W],[0,z,(Y0-hy*z)*H]])
    C=cv2.warpAffine(C,Mx,(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE);G=cv2.warpAffine(G,Mx,(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE);a=cv2.warpAffine(a,Mx,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE).reshape(H,W,1);
    Y,X=np.mgrid[0:H,0:W].astype(np.float32);c=1-2*MG;x0,x1=W*(MG+IX*c),W*(1-MG-IX*c);y0,y1=H*(MG+IY*c),H*(1-MG-IY*c)
    cy=(Y/H-MG)/c                       # toạ độ dọc trong thẻ 0..1
    r1=sm(.60,.67,cy)[...,None];r2=sm(.68,.745,cy)[...,None]
    bg=G*(1-r1)+C*r1
    # phần tướng nằm ngoài cửa sổ: chỉ giữ mảnh không chạm mép ảnh
    A=a[...,0];ins=(X>=x0)&(X<=x1)&(Y>=y0)&(Y<=y1);out=(A>.12)&~ins&(cy<.70);n,lb,st,_=cv2.connectedComponentsWithStats(out.astype(np.uint8),connectivity=8);keep=np.zeros((H,W),np.float32);e=3
    for q in range(1,n):
        x,y,w,h,s=st[q]
        if s<40:continue
        if x<=e or y<=e or x+w>=W-e or y+h>=H-e or (y+h)/H>=MG+c*.695:continue
        keep[lb==q]=1
    keep=cv2.GaussianBlur(cv2.dilate(keep,np.ones((5,5))),(0,0),1.0)
    d=np.minimum(np.minimum(X-x0,x1-X),np.minimum(Y-y0,y1-Y));win=np.clip(d/2.2+.5,0,1)     # mép cửa sổ mịn
    M=np.maximum(win,keep);ha=A*M*(1-r2[...,0])
    # màu tướng tách khỏi nền
    k=np.maximum(a,.02);hc=np.clip((C-(1-a)*G)/k,0,1);hc=np.where(a>.02,hc,C)
    # bóng đổ của phần vượt khung lên khung
    sh=cv2.warpAffine(ha*keep,np.float32([[1,0,W*.006],[0,1,H*.008]]),(W,H));sh=cv2.GaussianBlur(sh,(0,0),W*.008)*.62*(1-win)*(1-ha);oa=ha+sh;col=np.where(oa[...,None]>1e-4,hc*(ha/np.maximum(oa,1e-4))[...,None],hc)
    # loang màu ra ngoài mép cho khỏi viền đen khi thu nhỏ
    w_,h_=648,864;pm=cv2.resize(np.dstack([col*oa[...,None],oa]),(w_,h_),interpolation=cv2.INTER_AREA);al=pm[...,3:];cl=np.where(al>1e-3,pm[...,:3]/np.maximum(al,1e-3),0);bl=cv2.GaussianBlur(pm,(0,0),3);cl=np.where(al>.02,cl,bl[...,:3]/np.maximum(bl[...,3:],1e-3))
    save(OUT+f'{i}-h.webp',np.dstack([cl,al]),86)
    ww,wh=x1-x0,y1-y0;bx0,by0=int(round(x0-OV*ww)),int(round(y0-OV*wh));bx1,by1=int(round(x1+OV*ww)),int(round(y1+OV*wh));B=bg[by0:by1,bx0:bx1];save(OUT+f'{i}-k.webp',cv2.resize(B,(560,783),interpolation=cv2.INTER_AREA),84)
    return dict(kept=float(keep.sum()/(W*H)))
SG={'b':dict(pr=8,emb=20,gp=(.5,.40),gr=.55,bgb=14,vig=.5),'0':dict(pr=8,emb=24,gp=(.5,.40),gr=.50,bgb=12)}
def sub_(i,k,g=None):
    q={**SG.get(k,dict(pr=8,emb=24,gp=(.5,.45),gr=.50,bgb=11)),**(g or {})};C,G,a,m=comp.compose(f'{i}/{k}',q);save(OUT+f'{i}-{k}.webp',cv2.resize(C,(330,440),interpolation=cv2.INTER_AREA),82)
if __name__=='__main__':
    ids=[d for d in sorted(os.listdir(comp.D)) if os.path.isdir(comp.D+d) and os.path.exists(comp.D+d+'/m.json')] if sys.argv[1]=='all' else sys.argv[1].split(',');ks=sys.argv[2] if len(sys.argv)>2 else 'fb01234'
    for i in ids:
        r=''
        if 'f' in ks:r=main_(i)
        for k in ks:
            if k!='f' and os.path.exists(comp.D+f'{i}/{k}/m.json'):sub_(i,k)
        print(i,r,flush=True)
