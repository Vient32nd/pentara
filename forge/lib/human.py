from base import *
NAMES={}
def bone17(n):
    s='L' if '_L_' in n else 'R' if '_R_' in n else ''
    for k,v in [('Hips','hips'),('Spine','spine'),('UpperChest','chest'),('Chest','chest'),('Neck','neck'),('Shoulder','chest'),('UpperArm','sh'+s),('LowerArm','el'+s),('UpperLeg','th'+s),('LowerLeg','kn'+s),('Foot','fo'+s),('ToeBase','fo'+s),('Head','head')]:
        if k in n and n.startswith('J_Bip'):return v
    if n.startswith('J_Bip'):return 'ha'+s
    if 'Bust' in n:return 'chest'
    if 'Skirt' in n or 'Coat' in n:return 'hips'
    if 'Face' in n or 'Hair' in n or 'Eye' in n:return 'head'
    return None
# ba đốt của năm ngón mỗi bàn tay, thứ tự: trái rồi phải, cái - trỏ - giữa - áp út - út
FING=('Thumb','Index','Middle','Ring','Little');FBN=[f'J_Bip_{S}_{f}{i}' for S in 'LR' for f in FING for i in(1,2,3)]
def nrm(v):
    l=np.linalg.norm(v,axis=-1,keepdims=True);return v/np.maximum(l,1e-9)
def human(sex='M',**o):
    """trả về thân + mặt đã nắn; o: head, shoulder, chest, waist, hip, arm, leg, thick, curl"""
    src=o.get('src') or ('HairSample_Male' if sex=='M' else 'HairSample_Female');R=raw(src);B=R['bones']
    m=sex=='M'
    P=dict(uni=1.035 if m else 1.035,head=.925 if m else .925,shoulder=1.36 if m else 1.06,chestx=1.20 if m else 1.02,chestz=1.13 if m else 1.02,waistx=1.0 if m else .93,waistz=1.02,hipx=.98 if m else 1.02,legL=1.07 if m else 1.09,armL=1.05,armT=1.24 if m else 1.0,legT=1.12 if m else 1.04,neckT=1.14 if m else .94,neckL=1.02 if m else 1.08,curl=22,curlR=None);P.update(o)
    J={k:b['h'].copy() for k,b in B.items() if k.startswith('J_')}
    # ma trận từng xương
    M={};pos={}
    order=[k for k in B if k.startswith('J_Bip')]
    def S(x,y,z):return np.diag([x,y,z])*1.0
    u=P['uni']
    base={'Hips':S(P['hipx'],1,1),'Spine':S(P['waistx'],1,P['waistz']),'Chest':S((P['waistx']+P['chestx'])/2,1,(P['waistz']+P['chestz'])/2),'UpperChest':S(P['chestx'],1,P['chestz']),'Neck':S(P['neckT'],P['neckL'],P['neckT']),'Head':S(P['head'],P['head'],P['head'])}
    for k in order:
        s=1 if '_L_' in k else -1 if '_R_' in k else 0;n=k.split('_')[-1] if not k.endswith('_end') else k.split('_')[-2]
        if n in base:X=base[n]
        elif n=='Shoulder':X=rotz(-s*math.radians(4))@S(P['shoulder'],1.02,1.02)
        elif n in('UpperArm','LowerArm','Hand') or any(f in n for f in('Thumb','Index','Middle','Ring','Little')):
            a=-(math.pi/2-AA);t=P['armT'];X=rotz(s*a)
            if n in('UpperArm','LowerArm'):X=X@S(P['armL'],t,t)
            else:
                X=X@S(1.03,1.03,1.03) if m else X
                cu=P['curl'] if s>0 or P['curlR'] is None else P['curlR']
                for f,fi in(('Index',.7),('Middle',.9),('Ring',1.05),('Little',1.15)):
                    if f in n:
                        q=int(n[len(f)]);ang=math.radians(cu*fi)*[0,1,2.1,3.0][q];X=rotz(s*a)@rotz(-s*ang)
                if 'Thumb' in n:
                    q=int(n[5]);ang=math.radians(cu*.5)*[0,.4,.9,1.4][q];X=rotz(s*a)@roty(s*ang*.9)@rotx(ang*.3)
        elif n=='UpperLeg':X=rotz(s*math.radians(P.get('legA',2.2)))@S(P['legT'],P['legL'],P['legT'])
        elif n=='LowerLeg':X=rotz(s*math.radians(P.get('legA',2.2)*.4))@S(P['legT'],P['legL'],P['legT'])
        elif n in('Foot','ToeBase'):X=S(1.04,1.04,1.0)
        else:X=np.eye(3)
        M[k]=X*u
        p=B[k]['p']
        while p and not p.startswith('J_Bip'):p=B[p]['p']
        pos[k]=(pos[p]+M[p]@(B[k]['h']-B[p]['h'])) if p in pos else B[k]['h']*u
    def bip(n):
        while n and not n.startswith('J_Bip'):n=B[n]['p'] if n in B else None
        return n or 'J_Bip_C_Hips'
    bi={k:i for i,k in enumerate(order)};A=np.stack([M[k] for k in order]);C=np.stack([pos[k] for k in order]);H0=np.stack([B[k]['h'] for k in order])
    def deform(v,W):
        n=len(v);w=np.zeros((n,len(order)))
        for i,l in enumerate(W):
            for g,x in l:w[i,bi[bip(g)]]+=x
        w/=np.maximum(w.sum(1,keepdims=True),1e-9)
        Q=np.einsum('bij,nbj->nbi',A,v[:,None]-H0[None])+C[None];return np.einsum('nb,nbi->ni',w,Q),w
    out={};w17={}
    m17=np.zeros((len(order),len(JN)))
    for k in order:m17[bi[k],JN.index(bone17(k))]=1
    for k,me in R['mesh'].items():
        v,w=deform(me['v'],me['W']);out[k]=dict(me);out[k]['v']=v;out[k]['w']=w@m17;out[k]['wf']=w[:,[bi[q] for q in FBN]]
        if k=='Face':
            hm=M['J_Bip_C_Head'];out[k]['sk']={a:d@hm.T for a,d in me['sk'].items()}
    g=lambda k:pos[k]
    j={'hips':g('J_Bip_C_Hips')*[0,1,0],'spine':g('J_Bip_C_Spine'),'chest':g('J_Bip_C_UpperChest'),'neck':g('J_Bip_C_Neck'),'head':g('J_Bip_C_Head')}
    for s in 'LR':
        for a,b in(('sh','UpperArm'),('el','LowerArm'),('ha','Hand'),('th','UpperLeg'),('kn','LowerLeg'),('fo','Foot')):j[a+s]=g(f'J_Bip_{s}_{b}')
        j['toe'+s]=g(f'J_Bip_{s}_ToeBase');j['mid'+s]=g(f'J_Bip_{s}_Middle1');j['cl'+s]=g(f'J_Bip_{s}_Shoulder')
    y0=min(out['Body']['v'][:,1].min(),0)-o.get('lift',0)
    for k in out:out[k]['v']=out[k]['v']-[0,y0,0]
    for k in j:j[k]=j[k]-[0,y0,0]
    fg={S:[[(pos[f'J_Bip_{S}_{f}{q}']-np.array([0,y0,0])).tolist() for q in('1','2','3','3_end')] for f in FING] for S in 'LR'}
    return dict(m=out,j=j,sex=sex,src=src,bones=pos,M=M,P=P,y0=y0,fg=fg)
