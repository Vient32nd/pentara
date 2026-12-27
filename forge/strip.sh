# strip.sh id out "clip clip" [cols] [mirror]
cd /home/claude/forge; P=$(python3 -c "
import sys
n=int('${4:-10}')
print(','.join(f'mo:{c}@{round((i+.5)/n,3)}' for c in '''$3'''.split() for i in range(n)))"); timeout 400 node poseview.mjs $1 "$P" $2 ${CW:-150} ${CH:-200} ${4:-10} ${RY:-0.35}
