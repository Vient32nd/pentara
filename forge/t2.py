import sys;sys.path.insert(0,'/home/claude/forge/lib')
from human import *
for s in 'MF':
    h=human(s);b=h['m']['Body']['v'];print(s,'height',h['m']['Face']['v'][:,1].max().round(3),{k:v.round(3).tolist() for k,v in h['j'].items() if not k.endswith('R')})
