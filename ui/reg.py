# reg.py: đăng ký một đợt tướng. dict: id -> (hạng, giá, chỉ số, bl, sức mạnh, hoạt cảnh, tập động tác mượn, pose, face, c1, c2, gc)
import re,sys
g='/home/claude/game3/src/'
def sub(p,a,b):
    s=open(p).read();assert a in s,(p,a[:40]);open(p,'w').write(s.replace(a,b,1))
def reg(D,prev,new,seed=0):
    sub('/home/claude/game3/build.sh',prev,prev+' '+new)
    p=g+'59m_new.js';s=open(p).read();s=re.sub(r"(const ON12='[^']*)'",lambda m:m[1]+' '+' '.join(D)+"'",s,count=1);open(p,'w').write(s)
    p=g+'33b_d12.js';s=open(p).read().split('\n')
    def full(h):
        for l in s:
            i=l.find(h+":['")
            if i>=0:
                d=0
                for j in range(i+len(h)+1,len(l)):
                    d+=(l[j]=='[')-(l[j]==']')
                    if d==0:return l[i+len(h)+1:j+1]
    i=[k for k,l in enumerate(s) if l.startswith(' ilaria:')][0];s[i:i]=[f' {a}:{full(v["an"])},' for a,v in D.items()];open(p,'w').write('\n'.join(s))
    sub(g+'79d_show2.js',"const SHE={","const SHE={"+''.join(f"{a}:'{v['she']}'," for a,v in D.items()))
    P=g+'60_chars.js'
    sub(P,'balgor:[0.968,0.661],','balgor:[0.968,0.661],'+''.join(f"{a}:{v['bl']}," for a,v in D.items()));sub(P,'balgor:172,','balgor:172,'+''.join(f"{a}:{v['px']}," for a,v in D.items()));sub(P,'balgor:15500,','balgor:15500,'+''.join(f"{a}:{v['pr']}," for a,v in D.items()))
    P=g+'60c_mapbuff.js';s=open(P).read();i=s.find('const MBF_=');j=s.find('const MBF={}');blk=s[i:j]
    for k,(m,body) in enumerate(re.findall(r"(\w+):\[('[^\]]*)\]",blk)):
        L=body[1:-1].split("','")
        for o,h in enumerate(D):
            t=[0,None,1,None,2,3,None][(k*(1+(o+seed)%5)+o*2+seed)%7]
            if t is not None and t<len(L):L[t]=(L[t]+' '+h).strip()
        blk=blk.replace(f"{m}:[{body}]",f"{m}:['"+"','".join(L)+"']",1)
    open(P,'w').write(s[:i]+blk+s[j:])
    for a,v in D.items():
        if 'sig' in v:sub(g+'79e_signature.js',' caelan:{p:',' '+a+':'+v['sig']+'\n caelan:{p:');sub(g+'79e_signature.js',',soren:[6,4,0,3,-1,7,0]',',soren:[6,4,0,3,-1,7,0],%s:%s'%(a,v['cho']))
    sub('/home/claude/pentara/lib/price.js','PRG = {','PRG = {'+''.join(f'"{a}":{v["pr"]},' for a,v in D.items()));sub('/home/claude/pentara/lib/heroes.js','RAR = {','RAR = {'+''.join(f'"{a}":"{v["r"]}",' for a,v in D.items()))
    S='/home/claude/cards/splash.py';ids=list(D);s=open(S).read();i=s.index("):o.update",s.index("if i in('lacviet'"));s=s[:i]+','+','.join(repr(x) for x in ids)+s[i:];s=s.replace('lysander=.55,','lysander=.55,'+''.join(f'{x}=.52,' for x in ids),1);open(S,'w').write(s)
    with open('/home/claude/cards/cfg.mjs','a') as f:
        for a,v in D.items():f.write("CFG.%s={no:1,sx:1,ik:%s,pk:'s',ry:0,p:{},ac:[-0.10,-0.08,2.1,-0.04],face:%s,big:3,cam:{pos:[0,1.1,3],at:[0,1.6,0],fov:42,roll:0},wind:[-.04,.02,-.04,.35,.04],bg:['%s',0],g:{bgx:0.40,k:1.03,u:.45,r1:1.0,r2:1.05,c1:'%s',c2:'%s',glow:.4,gc:'%s'}};\n"%(a,v['pose'],v['face'],a,*v['g']))
