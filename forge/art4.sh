cd /home/claude/forge
while ! grep -q DONE /tmp/artpost3.log 2>/dev/null; do sleep 3; done
ALL="valdemar rhen axiom vesper kairon ozrath voltar ignara astraea tuyet tamae seiran umbra thorne grumak"
for h in $ALL; do python3 art.py $h 24 2,3 2>&1 | grep "xong\|Error" ; done > /tmp/art4.log 2>&1
python3 artpost.py $(echo $ALL | tr ' ' ',') > /tmp/artpost4.log 2>&1; echo DONE >> /tmp/artpost4.log
