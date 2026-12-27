cd /home/claude/forge
while ! grep -q DONE /tmp/artpost4.log 2>/dev/null; do sleep 3; done
bash pv.sh; node pvart.mjs dump ignara > /tmp/dump.log 2>&1; python3 art.py ignara 24 2>&1 | grep "xong\|Error" > /tmp/art5.log; python3 artpost.py ignara > /tmp/artpost5.log 2>&1; cp artout/*-*.webp /home/claude/game3/art/; echo DONE >> /tmp/artpost5.log
