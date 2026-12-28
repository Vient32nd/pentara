import json,sys,math
H={h['id']:h for h in json.load(open('/tmp/heroes.json'))}
R={}
for f in sys.argv[1:]:
    R.update(json.load(open(f)))
O=['C','R','SR','SSR','UR','EX','SX','GX'];rows=[]
for i,v in R.items():
    if not v: continue
    a=sum(x[1] for x in v)/len(v);b=sum(x[2] for x in v)/len(v)
    s=sum(math.log((x[1]+.15)/(x[2]+.15)) for x in v)/len(v)
    rows.append((O.index(H[i]['rar']),s,i,a,b,sum(x[3] for x in v)))
rows.sort()
from itertools import groupby
for k,g in groupby(rows,lambda r:r[0]):
    g=list(g);m=sorted(r[1] for r in g)[len(g)//2]
    print(O[k],len(g),'median %.2f'%m);print('  '+' '.join('%s:%.2f(%.1f/%.1f%s)'%(r[2],r[1],r[3],r[4],'!%d'%r[5] if r[5] else '') for r in g))
