O=E:/팡피디_작업/20261122_FSD15쇼츠$1; S=~/.claude/skills/"V7.0 자동차 숏폼"/scripts; cd $O
PYTHONUTF8=1 python "$S/compose.py" "$O" 2>&1 | tail -1
PYTHONUTF8=1 python "$S/fix_black.py" "$O" 2>&1 | tail -1
PYTHONUTF8=1 python "$S/audio.py" "$O" 2>&1 | tail -1
~/ffmpeg/bin/ffmpeg -v error -y -i video.mp4 -i mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 320k -aac_coder twoloop -shortest final.mp4
PYTHONUTF8=1 python "$S/flash_check.py" "$O" 2>&1 | tail -1
i=0; for f in _cuts/c*.mp4; do d=$(~/ffmpeg/bin/ffprobe -v error -show_entries format=duration -of csv=p=0 $f); ~/ffmpeg/bin/ffmpeg -v error -y -ss $(python -c "print($d/2)") -i $f -frames:v 1 -vf scale=240:240 _cuts/m_$(printf %02d $i).jpg; i=$((i+1)); done
~/ffmpeg/bin/ffmpeg -v error -y -framerate 1 -i _cuts/m_%02d.jpg -vf tile=9x4 -frames:v 1 _cutsheet.jpg
