cd /home/claude/forge/heroes && timeout 500 python3 dragon.py 2>&1 | tail -1 | cut -c1-160; python3 -c "
import json;p='/home/claude/forge/out/dragon/hero.json';d=json.load(open(p));d.pop('fg',0);json.dump(d,open(p,'w'))"; cd ..; node pack.mjs dragon 2>&1| tail -1
