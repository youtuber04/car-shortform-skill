R=E:/팡피디_작업/20261215_유럽FSD승인쇼츠; cd $R
V=~/.claude/skills/"V7.0 자동차 롱폼"/scripts/vox/vox_tts.py
PY=C:/Users/USER/VoxCPM/.venv/Scripts/python.exe
while powershell -NoProfile -Command "if (Get-CimInstance Win32_Process | Where-Object { \$_.CommandLine -match 'vox_[a-z_]+\.py' -and \$_.Name -match 'python' }) { exit 0 } else { exit 1 }"; do echo "다른 VoxCPM 작업 대기 $(date +%T)"; sleep 30; done
echo "녹음 시작 $(date +%T)"
"$PY" -X utf8 "$V" "$R/ep2" > _vox2_run.log 2>&1; echo "녹음끝 $(ls ep2/audio/*.wav | wc -l)개 $(date +%T)"
PYTHONUTF8=1 python _plan_eu2.py 2>&1 | tail -1
bash _build.sh 2 2>&1 | tail -2
echo 빌드끝
