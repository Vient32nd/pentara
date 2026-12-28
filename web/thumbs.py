# bản nhỏ của tranh thẻ, chỉ làm lại khi tranh gốc mới hơn
import os,glob
from PIL import Image
for f in glob.glob('/home/claude/game3/art/*-s.webp'):
    o=f[:-7]+'-t.webp'
    if os.path.exists(o) and os.path.getmtime(o)>=os.path.getmtime(f):continue
    Image.open(f).convert('RGB').resize((280,420),Image.LANCZOS).save(o,quality=66,method=6)
