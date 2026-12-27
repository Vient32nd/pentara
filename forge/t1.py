import sys;sys.path.insert(0,'/home/claude/forge/lib')
from base import *
for n in ['HairSample_Male','HairSample_Female']:
    r=raw(n);print(n,{k:(m['v'].shape,m['t'].shape,len(m['sk'])) for k,m in r['mesh'].items()});print(list(r['mesh']['Face']['sk'])[:45])
