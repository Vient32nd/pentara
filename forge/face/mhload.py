"""Nạp đầu người CC0 của MakeHuman: lưới gốc, nhóm phụ (mắt, răng, lưỡi, mi) và các biến dạng"""
import numpy as np,os,pickle,glob
D='/home/claude/dl/mh/makehuman-master/makehuman/data/'
def load():
    c='/home/claude/forge/face/base.pkl'
    if os.path.exists(c):return pickle.load(open(c,'rb'))
    V=[];T=[];F={};g=None
    for l in open(D+'3dobjs/base.obj'):
        if l.startswith('v '):V.append([float(x) for x in l.split()[1:4]])
        elif l.startswith('vt '):T.append([float(x) for x in l.split()[1:3]])
        elif l.startswith('g '):g=l.split()[1]
        elif l.startswith('f '):
            q=[[int(y)-1 if y else -1 for y in x.split('/')[:2]] for x in l.split()[1:]];F.setdefault(g,[]).append(q)
    o=dict(v=np.array(V),vt=np.array(T),f={k:[np.array([[p[0] for p in q] for q in v]),np.array([[p[1] for p in q] for q in v])] for k,v in F.items()});pickle.dump(o,open(c,'wb'));return o
_t={}
def target(n):
    """n: đường dẫn không đuôi, ví dụ 'mouth/mouth-scale-vert-incr'"""
    if n in _t:return _t[n]
    d=np.zeros((19158,3))
    for l in open(D+'targets/'+n+'.target'):
        if l[0]=='#' or not l.strip():continue
        a=l.split();d[int(a[0])]=[float(x) for x in a[1:4]]
    _t[n]=d;return d
