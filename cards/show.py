import sys
from PIL import Image
ids=sys.argv[1].split(',');R=[]
for i in ids:
    r=[]
    for k in 'sb01234':a=Image.open(f'/home/claude/cards/sp/{i}-{k}.webp').convert('RGB');h=390;r.append(a.resize((int(a.width*h/a.height),h)))
    R.append(r)
w=sum(i.width for i in R[0]);c=Image.new('RGB',(w,390*len(R)))
for y,r in enumerate(R):
    x=0
    for i in r:c.paste(i,(x,y*390));x+=i.width
c.save('/tmp/cd.jpg',quality=90);print(c.size)
