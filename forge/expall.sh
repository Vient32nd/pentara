cd /home/claude/forge
for h in "$@"; do python3 exp.py $h 2>&1 | grep -i 'error\|tris' | cut -c1-120; node pack.mjs $h 2>&1 | tail -1; done
