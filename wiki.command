#!/bin/bash
# wiki.command — my_wiki Obsidian vault 와 터미널을 좌/우로 나란히 연다.
# Finder 에서 더블클릭하거나, 터미널에서 ./wiki.command 로 실행.

DIR="/Users/ygsong/MYPROJECTS/my_wiki"
VAULT="my_wiki"
AGENT="claude"          # 터미널 시작 시 자동 실행할 에이전트. codex 로 바꾸거나, "" 로 비우면 cd 만 함.

# 1. Obsidian 을 이 vault 로 연다.
open "obsidian://open?vault=${VAULT}"

# 2. 터미널을 my_wiki 에서 연다 (선택적으로 에이전트 실행).
if [ -n "$AGENT" ]; then
  CMD="cd $DIR && $AGENT"
else
  CMD="cd $DIR"
fi
osascript <<EOF
tell application "Terminal"
  activate
  do script "$CMD"
end tell
EOF

# 3. 좌(Obsidian)/우(터미널) 반반 배치 — best-effort.
#    Obsidian 자동 배치는 Terminal 에 손쉬운 사용(Accessibility) 권한이 필요하다.
#    권한이 없으면 조용히 건너뛰고 둘 다 정상으로 열린다.
sleep 1
osascript <<'EOF' 2>/dev/null || true
tell application "Finder" to set b to bounds of window of desktop
set screenW to item 3 of b
set screenH to item 4 of b
set halfW to screenW div 2
tell application "Terminal"
  set bounds of front window to {halfW, 0, screenW, screenH}
end tell
tell application "System Events" to tell process "Obsidian"
  set position of front window to {0, 0}
  set size of front window to {halfW, screenH}
end tell
EOF
