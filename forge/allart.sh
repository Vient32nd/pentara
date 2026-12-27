cd /home/claude/forge
ALL="valdemar rhen axiom vesper kairon ozrath voltar ignara astraea tuyet tamae seiran umbra thorne grumak"
./expall.sh $ALL > /tmp/expall.log 2>&1
bash pv.sh
node pvart.mjs dump $(echo $ALL | tr ' ' ',') > /tmp/dump.log 2>&1
for h in $ALL; do python3 art.py $h 24 2>&1 | grep "xong\|Error\|error" ; done > /tmp/art.log 2>&1
python3 artpost.py $(echo $ALL | tr ' ' ',') > /tmp/artpost.log 2>&1
echo DONE >> /tmp/artpost.log
