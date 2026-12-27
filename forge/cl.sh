# cl.sh ids poses out [w h cols ry] : xem nhanh vải
cd /home/claude/forge && bash pv.sh && node poseview.mjs "$1" "$2" "$3" ${4:-520} ${5:-760} ${6:-4} ${7:-0.35}
