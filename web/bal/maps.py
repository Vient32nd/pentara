# Bảng hợp khắc giữa tướng và đấu trường. Sinh ra MBF trong game3/src/60c_mapbuff.js
import json,collections
T="""rhen light royal|grumak stone nature|thorne nature|seiran wind blade|tobias fire light|odette poison water|bram nature|nell nature blade|piers wind nature|wren wind illusion|hugo fire metal|ivy water
ignara fire|tuyet ice|umbra dark blade|arden nature star|cupid light wind|julian blade nature|maren water metal|dorian illusion royal|odile dark illusion|magnus ice stone|zephyra desert wind|caspian water metal
axiom metal storm|vesper illusion dark|valdemar blood dark|voltar storm royal|tamae illusion fire|damien blood metal|grace light|elowen death illusion|arachne dark poison|ezra light nature|jaxon illusion beast|isolde poison nature|ethan metal time|celestine light illusion|gideon light death|isadora fire stone|leopold beast royal|vivienne nature poison|alistair poison death
astraea star|equinox light dark|drake ice beast|ophaniel light star|nezha fire nature|blaise fire beast|wuchang death|varek royal storm|brannoc water|wukong beast nature|mortimer death dark|yama death royal|cerberus fire beast|aurelius light royal|torrin storm beast|scarlett blood nature|dunmore death nature|cordelia metal|lucan fire ice|kane blade blood|cassian wind blade|octavia dark nature|sabine desert royal|cyrus royal time|lucinda light star|ragnar ice stone|eleanora ice beast|cornelius illusion royal|rowan fire star|bastian stone star|juno illusion star|nerissa water star|regina desert star|vesta light star|edmund metal star|ravenna poison star|archer wind star|silvan stone time|lorelei water star|marisol water illusion|orion time metal
kairon time metal|felix illusion|medusa stone desert|silas illusion royal|vermilia blood|astoria light blade|phaedra fire light|mirelle ice illusion|ambrose metal death|evangeline illusion blood|brynhild light storm|malachai death|ondine water beast|leoric fire ice|evander illusion time
ozrath dark desert|erebus star dark|helianthe light desert|lumen light star|alaric illusion water|caelan storm time|bodhi light stone|valen blood dark|kestra star time|balgor fire stone|lacviet royal metal|auco nature wind|thessaly dark blood|theron royal light|paradox star dark|auren star royal"""
H={}
for l in T.replace('\n','|').split('|'):
    a=l.split();H[a[0]]=a[1:]
M=dict(
circus=('illusion dark','metal light'),clock=('time metal','beast nature'),castle=('blood dark','light royal'),neon=('metal storm','nature death'),
eye=('dark desert','water ice'),lava=('fire stone','ice water'),ice=('ice wind','fire desert'),star=('star time','beast poison'),
sakura=('blade wind','stone metal'),abyss=('water beast','fire storm'),library=('illusion royal','beast blade'),naraka=('death blood','light nature'),
arena=('royal blade','illusion poison'),jungle=('nature poison','royal star'),airship=('wind metal','death stone'),heaven=('light wind','dark blood'),
dune=('desert stone','ice water'),storm=('storm beast','illusion time'))
NEU=['arena','sakura','library'] # sân công bằng: không ai được cộng, không ai bị trừ
for m in NEU:M.pop(m)
hs=[h['id'] for h in json.load(open('/home/claude/web/bal/heroes.json'))]
assert set(hs)==set(H),set(hs)^set(H)
import re,random,math
src=open('/home/claude/game3/src/60_chars.js').read()
PIX={k:float(v) for k,v in re.findall(r'(\w+):([\d.]+)',re.search(r'PIX=\{(.*?)\}',src,re.S)[1])}
RR={h['id']:h['rar'] for h in json.load(open('/home/claude/web/bal/heroes.json'))}
ML=list(M);nM=len(ML);PC={2:16,1:8,0:0,-1:-6,-2:-12}
def th(h,m): # điểm hợp chủ đề
    p,n=(x.split() for x in M[m]);s=0
    for i,t in enumerate(H[h]):
        w=1 if i else 2
        if t in p:s+=w if t==p[0] or i==0 else 1
        if t in n:s-=w if t==n[0] or i==0 else 1
    return s
# chia theo từng bậc: tướng nào cũng 2 rất hợp, 2 hợp, 2 hơi khắc, 2 khắc; trong một bậc các sân phải khác nhau
def solve(L,seed):
    R=random.Random(seed);n=len(L);T=[[th(h,m) for m in ML] for h in L]
    base=[2,2,1,1,-1,-1,-2,-2]+[0]*(nM-8);A=[]
    for t in T:
        o=sorted(range(nM),key=lambda k:-t[k]+R.random()*.1);v=[0]*nM
        for a,k in zip(sorted(base,reverse=True),o):v[k]=a
        A.append(v)
    def cost(A):
        c=0
        for v,t in zip(A,T):
            for a,s in zip(v,t):c-=1.0*a*max(-2,min(2,s));c+=9*(a*s<0)*abs(a)
        for lv in(2,1,-1,-2): # mỗi sân có số tướng hợp, khắc đều nhau
            e=n*2/nM
            for k in range(nM):c+=5*(sum(v[k]==lv for v in A)-e)**2
        for x in range(n): # hai tướng cùng bậc không trùng sân
            for y in range(x):
                q=sum(1 for a,b in zip(A[x],A[y]) if a>0 and b>0);w=sum(1 for a,b in zip(A[x],A[y]) if a==2 and b==2);z=sum(1 for a,b in zip(A[x],A[y]) if a<0 and b<0)
                c+=2*max(0,q-1)**2+6*max(0,w-1)+1.0*max(0,z-1)**2
        W=collections.Counter(max(range(n),key=lambda x:PIX[L[x]]*(1+PC[A[x][k]]/100)) for k in range(nM)) # không ai đứng đầu quá nhiều sân
        return c+sum(4*max(0,v-2)**2 for v in W.values())
    c=cost(A);best=(c,[v[:] for v in A]);N=26000 if n<16 else 14000
    for i in range(N):
        t=6*(1-i/N)+.05;x=R.randrange(n);a,b=R.sample(range(nM),2)
        if A[x][a]==A[x][b]:continue
        A[x][a],A[x][b]=A[x][b],A[x][a];d=cost(A)
        if d<=c or R.random()<math.exp((c-d)/t):
            c=d
            if c<best[0]:best=(c,[v[:] for v in A])
        else:A[x][a],A[x][b]=A[x][b],A[x][a]
    return best
B={m:{} for m in M}
for r in dict.fromkeys(RR[h] for h in hs):
    L=[h for h in hs if RR[h]==r];c,A=solve(L,7)
    W=collections.Counter(max(L,key=lambda h:PIX[h]*(1+PC[A[L.index(h)][k]]/100)) for k in range(nM))
    opp=sum(1 for h,v in zip(L,A) for m,a in zip(ML,v) if a*th(h,m)<0)
    pl=[tuple(k for k,a in enumerate(v) if a>0) for v in A]
    print(r,len(L),'PIX',min(PIX[h] for h in L),max(PIX[h] for h in L),'đứng đầu:',dict(W),'ngược chủ đề',opp,'trùng bộ sân',len(pl)-len(set(pl)),'rất hợp mỗi sân',[sum(v[k]==2 for v in A) for k in range(nM)],flush=True)
    for h,v in zip(L,A):
        for m,a in zip(ML,v):
            if a:B[m][h]=a
for m in M:
    c=collections.Counter(B[m].values());print(m,dict(sorted(c.items())))
o={m:{str(s):' '.join(h for h in hs if B[m].get(h)==s) for s in(2,1,-1,-2)} for m in M}
json.dump(o,open('/tmp/mbf.json','w'))
j=','.join('%s:[%s]'%(m,','.join("'%s'"%o[m][str(s)] for s in(2,1,-1,-2))) for m in M)
open('/tmp/mbf.js','w').write('const MBF_={'+j+'};\n')
