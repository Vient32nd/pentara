import glob,cv2,numpy as np,os,json,re
A='/home/claude/game3/art/';I=sorted(f[len(A):-7] for f in glob.glob(A+'*-s.webp'));N=11;w,h=22,33;assert len(I)<=N*N
o=np.zeros((N*h,N*w,3),np.uint8)
for i,x in enumerate(I):o[i//N*h:i//N*h+h,i%N*w:i%N*w+w]=cv2.GaussianBlur(cv2.resize(cv2.imread(A+x+'-s.webp'),(w,h),interpolation=cv2.INTER_AREA),(3,3),.6)
cv2.imwrite(A+'ui-lq.webp',o,[cv2.IMWRITE_WEBP_QUALITY,72])
open('/home/claude/game3/src/06_lq.js','w').write('// sinh từ ui/lq.py: vị trí ảnh mờ của từng thẻ\nconst LQI=Object.fromEntries('+json.dumps(' '.join(I))+'.split(" ").map((x,i)=>[x,i]));\n');print(len(I),os.path.getsize(A+'ui-lq.webp'))
