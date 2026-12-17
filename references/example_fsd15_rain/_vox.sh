V=~/.claude/skills/"V7.0 자동차 롱폼"/scripts/vox/vox_tts.py
PY=C:/Users/USER/VoxCPM/.venv/Scripts/python.exe
while tasklist //FI "IMAGENAME eq python.exe" //V 2>/dev/null | grep -q . && powershell -NoProfile -Command "if (Get-CimInstance Win32_Process | Where-Object { \$_.CommandLine -match 'vox_tts.py' -and \$_.CommandLine -notmatch 'FSD15비쇼츠' }) { exit 0 } else { exit 1 }"; do echo "다른 VoxCPM 작업 대기 $(date +%T)"; sleep 60; done
for k in 1 2 3 4 5; do "$PY" -X utf8 "$V" "E:/팡피디_작업/20261126_FSD15비쇼츠/ep$k" 2>&1 | grep -v Warning | tail -6; echo "편$k 녹음끝"; done; echo VOX끝
