#!/bin/bash
# chạy lại mỗi lần mở máy: bash /home/claude/setup.sh
set -e
cd /home/claude/t && [ -d node_modules ] || (cd /home/claude/t && npm install --no-audit --no-fund)
ln -sfn /home/claude/t /tmp/t
[ -d /home/claude/venv ] || python3 -m venv /home/claude/venv
. /home/claude/venv/bin/activate
python3 -c "import numpy,cv2,cairocffi" 2>/dev/null || pip install -r /home/claude/requirements.txt || pip install numpy opencv-python-headless cairocffi scipy pillow fonttools brotli
[ -d /home/claude/pentara ] || git clone https://github.com/Vient32nd/pentara.git /home/claude/pentara
mkdir -p /home/claude/web/cache
echo "Xong. Nhớ chạy: . /home/claude/venv/bin/activate"
