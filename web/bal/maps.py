# Bảng hợp khắc giữa tướng và đấu trường. Sinh ra MBF trong game3/src/60c_mapbuff.js
import json,collections
T="""rhen light royal|grumak stone nature|thorne nature|seiran wind blade|tobias fire light|odette poison water|bram nature|nell nature blade|piers wind nature|wren wind illusion|hugo fire metal|ivy water
ignara fire|tuyet ice|umbra dark blade|arden nature star|cupid light wind|julian blade nature|maren water metal|dorian illusion royal|odile dark illusion|magnus ice stone|zephyra desert wind|caspian water metal
axiom metal storm|vesper illusion dark|valdemar blood dark|voltar storm royal|tamae illusion fire|damien blood metal|grace light|elowen death illusion|arachne dark poison|ezra light nature|jaxon illusion beast|isolde poison nature|ethan metal time|celestine light illusion|gideon light death|isadora fire stone|leopold beast royal|vivienne nature poison|alistair poison death
astraea star|equinox light dark|drake ice beast|ophaniel light star|nezha fire nature|blaise fire beast|wuchang death|varek royal storm|brannoc water|wukong beast nature|mortimer death dark|yama death royal|cerberus fire beast|aurelius light royal|torrin storm beast|scarlett blood nature|dunmore death nature|cordelia metal|lucan fire ice|kane blade blood|cassian wind blade|octavia dark nature|sabine desert royal|cyrus royal time|lucinda light star|ragnar ice stone|eleanora ice beast|cornelius illusion royal|rowan fire star|bastian stone star|juno illusion star|nerissa water star|regina desert star|vesta light star|edmund metal star|ravenna poison star|archer wind star|silvan stone time|lorelei water star|marisol water illusion|orion time metal
kairon time metal|felix illusion|medusa stone desert|silas illusion royal|vermilia blood|astoria light blade|phaedra fire light|mirelle ice illusion|ambrose metal death|evangeline illusion blood|brynhild light storm|malachai death|ondine water beast|leoric fire ice|evander illusion time
ozrath dark desert|erebus star dark|helianthe light desert|lumen light star|alaric illusion water|caelan storm time|bodhi light stone|valen blood dark|kestra star time|balgor fire stone|theron royal light|paradox star dark|auren star royal"""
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
B={m:{} for m in M}
for h in hs:
    for m,(p,n) in M.items():
        p=p.split();n=n.split();s=0
        for i,t in enumerate(H[h]):
            w=1 if i else 2
            if t in p:s+=w if t==p[0] or i==0 else 1
            if t in n:s-=w if t==n[0] or i==0 else 1
        s=max(-2,min(2,s))
        if s:B[m][h]=s
# tướng nào cũng phải có ít nhất hai sân hợp và hai sân khắc
for k,h in enumerate(hs):
    for sg in(1,-1):
        L=[m for m in M if B[m].get(h,0)*sg>0];c=sorted((m for m in M if not B[m].get(h)),key=lambda m:(sum(1 for v in B[m].values() if v*sg>0),(k*7+list(M).index(m)*5)%18))
        while len(L)<2:m=c.pop(0);B[m][h]=sg;L.append(m)
for m in M:
    c=collections.Counter(B[m].values());print(m,dict(sorted(c.items())))
o={m:{str(s):' '.join(h for h in hs if B[m].get(h)==s) for s in(2,1,-1,-2)} for m in M}
json.dump(o,open('/tmp/mbf.json','w'))
j=','.join('%s:[%s]'%(m,','.join("'%s'"%o[m][str(s)] for s in(2,1,-1,-2))) for m in M)
open('/tmp/mbf.js','w').write('const MBF_={'+j+'};\n')
