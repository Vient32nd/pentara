cd /home/claude/forge; for n in crimson void sakura frost sun jade; do nice -n 8 python3 hall2.py $n 1800 1012 40 2>&1 | grep -E "Error|^render"; python3 hallpost2.py $n; done; echo XONG
