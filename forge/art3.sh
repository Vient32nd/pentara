cd /home/claude/forge
while ! grep -q DONE /tmp/artpost2.log 2>/dev/null; do sleep 3; done
bash pv.sh; node pvart.mjs dump seiran > /tmp/dump.log 2>&1; python3 art.py seiran 24 2>&1 | grep "xong\|Error" > /tmp/art3.log; python3 artpost.py seiran > /tmp/artpost3.log 2>&1; echo DONE >> /tmp/artpost3.log
