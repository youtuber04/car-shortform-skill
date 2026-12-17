# -*- coding: utf-8 -*-
"""업로드 전 관문(필수): 완성본에 0.1초 검은 깜빡임·1초 이상 정지가 하나라도 있으면 실패(exit 1)
  python flash_check.py OUT [final.mp4]
  가운데 사진·영상 칸(y 430~1510)만 재서, 앞뒤는 밝은데 1~4프레임만 갑자기 어두워지는 곳 = 깜빡임
  (제목·자막 때문에 blackdetect 로는 안 잡힌다 — 2026-11-18 사용자 지시 '절대 만들면 안 돼')"""
import os, re, subprocess, sys
FF = os.path.expanduser("~/ffmpeg/bin/ffmpeg")
os.chdir(sys.argv[1]); f = sys.argv[2] if len(sys.argv) > 2 else "final.mp4"
r = subprocess.run([FF, "-i", f, "-vf", "crop=1080:1080:0:430,signalstats,metadata=print:key=lavfi.signalstats.YAVG:file=-", "-an", "-f", "null", "-"],
                   capture_output=True, text=True, encoding="utf-8", errors="replace")
ys = [float(y) for y in re.findall(r"YAVG=([0-9.]+)", r.stdout)]
fl, i = [], 1
while i < len(ys):
    if ys[i] < 24 and ys[i - 1] > 35:
        j = i
        while j < len(ys) and ys[j] < 24 and j - i < 5:
            j += 1
        if j < len(ys) and j - i <= 4 and ys[j] > 35:
            fl.append(round(i / 30, 2))
        i = j
    i += 1
fz = re.findall(r"freeze_start: ([0-9.]+)", subprocess.run([FF, "-i", f, "-vf", "freezedetect=n=0.003:d=1", "-an", "-f", "null", "-"],
                capture_output=True, text=True, encoding="utf-8", errors="replace").stderr)
# 맨 위 제목 칸(y 150~370)이 검기만 한 프레임 = 제목 빠짐(2026-11-21 컷 이음에서 2프레임씩 빠졌다)
tt = subprocess.run([FF, "-i", f, "-vf", "crop=1080:220:0:150,signalstats,metadata=print:key=lavfi.signalstats.YAVG:file=-", "-an", "-f", "null", "-"],
                    capture_output=True, text=True, encoding="utf-8", errors="replace").stdout
nt = [round(k / 30, 2) for k, y in enumerate(re.findall(r"YAVG=([0-9.]+)", tt)) if float(y) < 25]
print("프레임 %d, 깜빡임 %d곳 %s, 정지 %d곳 %s, 제목 빠짐 %d프레임 %s" % (len(ys), len(fl), fl, len(fz), fz, len(nt), nt[:10]))
if not ys or fl or fz or nt:
    print("[실패] 업로드 금지 — 깜빡임은 python fix_black.py OUT 후 소리 다시 합치기, 정지는 그 컷 소스를 움직이는 구간으로")
    sys.exit(1)
print("OK 깜빡임·정지·제목 빠짐 0")
