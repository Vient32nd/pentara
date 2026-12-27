# cz.sh id pose out camx,y,z atx,y,z fov ry
cd /home/claude/forge && node poseview.mjs "$1" "$2" "$3" 900 900 ${8:-2} ${7:-0.4} "{\"cam\":[$4],\"at\":[$5],\"fov\":$6}"
