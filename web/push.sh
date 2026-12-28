#!/bin/bash
# push.sh "lời nhắn" : gộp game, đẩy lên GitHub
python3 /home/claude/web/thumbs.py && node /home/claude/web/heroes.mjs && cd /home/claude/pentara && python3 /home/claude/web/deploy.py && export GIT_AUTHOR_NAME="Vient32nd" GIT_AUTHOR_EMAIL="104432156+Vient32nd@users.noreply.github.com" && git add -A && git commit -qm "$1

Co-Authored-By: Claude <noreply@anthropic.com>" && git push origin main 2>&1 | tail -1
