cd /home/claude/forge
for h in kairon seiran; do python3 art.py $h 24 2>&1 | grep "xong\|Error"; done > /tmp/art6.log 2>&1
for h in ozrath astraea tuyet tamae; do python3 art.py $h 24 f,4,1 2>&1 | grep "xong\|Error"; done >> /tmp/art6.log 2>&1
python3 artpost.py kairon,seiran,ozrath,astraea,tuyet,tamae > /tmp/artpost6.log 2>&1; cp artout/*-*.webp /home/claude/game3/art/; echo DONE >> /tmp/artpost6.log
