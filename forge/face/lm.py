import sys;sys.path.insert(0,'/home/claude/forge/lib');sys.path.insert(0,'/home/claude/forge/heroes');sys.path.insert(0,'/home/claude/forge/face')
from kit2 import *
from mhload import *
for sex in 'MF':
    b=Body(sex);f=Face(b);v=f.P['skin']['v'];print(sex,'H',b.j['head'].round(3),'neck',b.j['neck'].round(3),'da',v.min(0).round(3),v.max(0).round(3),len(v),len(f.P['skin']['t']))
    c=v[abs(v[:,0])<.004];c=c[np.argsort(c[:,1])]
    print(' giữa mặt (y,z):',[(round(float(y),3),round(float(c[abs(c[:,1]-y)<.006][:,2].max()),3)) for y in np.arange(-.07,.2,.015) if (abs(c[:,1]-y)<.006).any()])
    print(' nửa bề rộng theo y:',[(round(float(y),2),round(float(abs(v[abs(v[:,1]-y)<.008][:,0]).max()),3)) for y in np.arange(-.06,.2,.02) if (abs(v[:,1]-y)<.008).any()])
    for k in('iris','white','brow','mouth','lash'):q=f.P[k]['v'];q=q[q[:,0]>0] if k!='mouth' else q;print(' ',k,q.min(0).round(3),q.max(0).round(3))
    bv=b.v-b.j['head'];w=b.w[:,JN.index('head')];q=bv[w>.5];print(' sọ sau (thân)',q.min(0).round(3),q.max(0).round(3));
    for y in(-.02,-.05,-.08,-.11):
        n=bv[(abs(bv[:,1]-y)<.008)&(abs(bv[:,0])<.12)];print('  cổ y',y,'x',n[:,0].max().round(3) if len(n) else None,'z',(n[:,2].min().round(3),n[:,2].max().round(3)) if len(n) else None)
B=load()
for n,s in(('M','male'),('F','female')):
    x=(B['v']+target(f'macrodetails/universal-{s}-young-averagemuscle-averageweight')+target(f'macrodetails/caucasian-{s}-young'))/10;bd=np.unique(B['f']['body'][0]);h=x[bd];e=x[np.unique(B['f']['helper-l-eye'][0])].mean(0);h=h-[0,e[1],0]
    print(n,'mắt',e.round(4));c=h[(abs(h[:,0])<.003)&(h[:,2]>e[2]-.01)&(h[:,1]>-.14)];c=c[np.argsort(c[:,1])];print(' giữa mặt',[(round(float(a),3),round(float(z),3)) for a,z in c[:,1:3]][::3])
    print(' nửa rộng',[(round(float(y),2),round(float(abs(h[(abs(h[:,1]-y)<.006)&(abs(h[:,0])<.12)][:,0]).max()),3)) for y in np.arange(-.14,.13,.02)],'đỉnh',h[:,1].max().round(3))
