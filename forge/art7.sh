cd /home/claude/forge
for h in drake damien grace felix equinox arden; do python3 art.py $h 24 2>&1 | grep "xong\|Error\|error"; done > /tmp/art7.log 2>&1; echo DONE >> /tmp/art7.log
