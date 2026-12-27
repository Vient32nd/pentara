# strip.py id,id|all : gộp 5 mảnh ghép của mỗi tướng thành một dải ngang (giảm số tệp)
import cv2,numpy as np,sys,os,glob,shutil
A='/home/claude/game3/art/';B='/home/claude/cards/sp/';K='/home/claude/bk/art_piece/';os.makedirs(K,exist_ok=True)
ids=sorted({os.path.basename(p)[:-7] for p in glob.glob(A+'*-0.webp')}) if sys.argv[1]=='all' else sys.argv[1].split(',')
for i in ids:
    P=[(A if os.path.exists(f'{A}{i}-{k}.webp') else B)+f'{i}-{k}.webp' for k in range(5)];S=[cv2.imread(p) for p in P]
    if any(s is None for s in S):print('thiếu',i);continue
    S=[cv2.resize(s,(330,440),interpolation=cv2.INTER_AREA) if s.shape[:2]!=(440,330) else s for s in S];cv2.imwrite(f'{A}{i}-p.webp',np.hstack(S),[cv2.IMWRITE_WEBP_QUALITY,84])
    for k in range(5):
        if os.path.exists(f'{A}{i}-{k}.webp'):shutil.move(f'{A}{i}-{k}.webp',f'{K}{i}-{k}.webp')
print(len(ids),'dải')
