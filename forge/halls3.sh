cd /home/claude/forge; for n in hall crimson void sakura frost sun jade; do nice -n 10 python3 hall3.py $n 2560 1440 32 2>&1 | grep -E "Error|error|^render"; python3 hallpost3.py $n; done; echo XONG
