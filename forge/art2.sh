cd /home/claude/forge
while ! grep -q DONE /tmp/artpost.log 2>/dev/null; do sleep 3; done
./expall.sh astraea > /tmp/exp2.log 2>&1
bash pv.sh; node pvart.mjs dump kairon,astraea,tuyet,tamae > /tmp/dump.log 2>&1
for h in kairon astraea tuyet tamae; do python3 art.py $h 24 2>&1 | grep "xong\|Error" ; done > /tmp/art2.log 2>&1
python3 artpost.py kairon,astraea,tuyet,tamae > /tmp/artpost2.log 2>&1; echo DONE >> /tmp/artpost2.log
