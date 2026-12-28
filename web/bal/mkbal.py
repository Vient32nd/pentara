import json,math,re
H={h['id']:h for h in json.load(open('/tmp/heroes.json'))};R={}
for i in range(4):R.update({k:v for k,v in json.load(open(f'/tmp/ba{i}.json')).items() if v})
S={i:sum(math.log((x[1]+.15)/(x[2]+.15)) for x in v)/len(v) for i,v in R.items()}
T=dict(C=-.55,R=-.5,SR=-.3,SSR=-.1,UR=.12,EX=.47,SX=.85,GX=1.2);W=dict(C=.0,R=.08,SR=.08,SSR=.1,UR=.12,EX=.13,SX=.13,GX=.05)
by={}
for i in S:by.setdefault(H[i]['rar'],[]).append(i)
B={};PI={}
for r,L in by.items():
    m=sorted(S[i] for i in L)[len(L)//2]
    for i in L:
        t=T[r]+max(-W[r],min(W[r],.3*(S[i]-m)));PI[i]=t;k=max(.55,min(1.42,math.exp((t-S[i])/2)))
        a,b=(k,k) if k>=1 else (k**.3,k**1.7);B[i]=(round(a,3),round(b,3))
import glob
for f in glob.glob('/tmp/b2/*.json'):
    for i,v in json.load(open(f)).items():
        if len(v)<3:continue
        m=sum(math.log((x[1]+.15)/(x[2]+.15)) for x in v)/len(v);d=PI[i]-m
        if abs(d)<.13:continue
        k=max(.72,min(1.3,math.exp(d*.45)));a,b=B[i];B[i]=(round(a*(k if k>1 else k**.3),3),round(b*(k if k>1 else k**1.7),3))
for f in glob.glob('/tmp/b3/*.json'):
    for i,v in json.load(open(f)).items():
        if len(v)<3:continue
        m=sum(math.log((x[1]+.15)/(x[2]+.15)) for x in v)/len(v);d=PI[i]-m
        if d<.13:continue
        k=min(1.3,math.exp(d*.45));a,b=B[i];B[i]=(round(a*k**.6,3),round(b*k**1.4,3))
P={'C':(0,0,1),'R':(40,60,5),'SR':(110,150,5),'SSR':(300,400,10),'UR':(800,1100,50),'EX':(4000,5000,100),'SX':(8000,10000,100),'GX':(0,0,1)};PR={}
for r,L in by.items():
    lo,hi,q=P[r]
    if not hi:continue
    L.sort(key=lambda i:(PI[i],S[i]))
    for i in L:
        f=(PI[i]-T[r]+W[r])/(2*W[r]);PR[i]=max(lo,min(hi,round((lo+(hi-lo)*f)/q)*q))
PR.pop('leoric',None)
# Siêu tối thượng: giá trải từ 850k tới 1,65 triệu; bốn con đầu bảng mạnh hơn hẳn phần còn lại
for i,(p,t) in dict(valen=(16500,1.10),balgor=(15500,1.08),ozrath=(15000,1.06),kestra=(13000,.98),caelan=(12000,.93),bodhi=(11000,.88),erebus=(10500,.84),helianthe=(9500,.78),lumen=(9000,.74),alaric=(8500,.72)).items():
    k=math.exp(max(0,t-PI[i])/2);a,b=B[i];B[i]=(round(a*k,3),round(b*k,3));PI[i]=t;PR[i]=p
json.dump(dict(B=B,PI=PI,PR=PR),open('/tmp/bal.json','w'))
if __name__=='__main__':
    for r in by:print(r,[(i,B[i],round(PI[i],2),PR.get(i)) for i in by[r]][:50] if r in('EX','SX','GX') else r)
