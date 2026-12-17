# 10편 녹음 — 다른 세션의 VoxCPM(vox_*.py)이 돌고 있으면 끝날 때까지 기다렸다가 한 편씩
V=~/.claude/skills/"V7.0 자동차 롱폼"/scripts/vox/vox_tts.py
PY=C:/Users/USER/VoxCPM/.venv/Scripts/python.exe
R=E:/팡피디_작업/20261215_중국FSD주행쇼츠
waitgpu() { while powershell -NoProfile -Command "if (Get-CimInstance Win32_Process | Where-Object { \$_.CommandLine -match 'vox_[a-z_]+\.py' -and \$_.CommandLine -notmatch '중국FSD주행' }) { exit 0 } else { exit 1 }"; do echo "다른 VoxCPM 작업 대기 $(date +%T)"; sleep 90; done; }
for n in 5 6 7 8 9 10; do
  waitgpu; echo "ep$n 녹음 시작 $(date +%T)"
  "$PY" -X utf8 "$V" "$R/ep$n" 2>&1 | grep -v Warning | tail -2
  echo "ep$n 녹음끝 $(ls $R/ep$n/audio/*.wav 2>/dev/null | wc -l)개 $(date +%T)"
done
echo 전체녹음끝
