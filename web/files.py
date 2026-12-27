# files.py id,id [thêm] : danh sách tệp để cập nhật artifact
import sys,json,os
F=[('index.html','/home/claude/game3/index.html')]
for h in sys.argv[1].split(','):
    if not h:continue
    F.append((f'hero/{h}.json',f'/home/claude/forge/hero/{h}.json'));F.append((f'art/sk-{h}.webp',f'/home/claude/game3/art/sk-{h}.webp'))
    for k in 'sb01234':F.append((f'art/{h}-{k}.webp',f'/home/claude/game3/art/{h}-{k}.webp'))
for x in sys.argv[2:]:F.append((x,'/home/claude/game3/'+x))
F=[f for f in F if os.path.exists(f[1])]
print(json.dumps([{"as":a,"path":b} for a,b in F],separators=(',',':')));print(sum(os.path.getsize(b) for _,b in F)//1024,'KB',len(F))
