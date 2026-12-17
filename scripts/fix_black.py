# -*- coding: utf-8 -*-
"""깜빡이는 검은 프레임을 바로 앞 프레임으로 메운다 — compose 뒤, 소리 합치기 전에 실행
  python fix_black.py OUT   → OUT/video.mp4 를 고쳐 덮어쓴다(원본은 video_raw.mp4)
  가운데 사진·영상 칸(y 430~1510)만 재서, 앞뒤는 밝은데 1~4프레임만 갑자기 검은 곳을 찾는다
  (제목·자막이 있으면 화면 전체로는 검은 화면 검사에 안 걸린다 — 2026-11-18)"""
import os, re, subprocess, sys
FF = os.path.expanduser("~/ffmpeg/bin/ffmpeg")
MY, MS = 430, 1080
os.chdir(sys.argv[1])
r = subprocess.run([FF, "-i", "video.mp4", "-vf", "crop=%d:%d:0:%d,signalstats,metadata=print:key=lavfi.signalstats.YAVG:file=-" % (MS, MS, MY), "-an", "-f", "null", "-"],
                   capture_output=True, text=True, encoding="utf-8", errors="replace")
ys = [float(y) for y in re.findall(r"YAVG=([0-9.]+)", r.stdout)]
runs, i = [], 1
while i < len(ys):
    if ys[i] < 24 and ys[i - 1] > 35:
        j = i
        while j < len(ys) and ys[j] < 24 and j - i < 5:
            j += 1
        if j < len(ys) and j - i <= 4 and ys[j] > 35:
            runs.append([i, j - 1])
        i = j
    i += 1
print("검은 프레임 묶음:", runs)
if runs:
    os.replace("video.mp4", "video_raw.mp4")
    g, cur = [], "0:v"                      # freezeframes 는 입력 2개(원본·교체용)가 필요하다
    for k, (a, b) in enumerate(runs):
        g.append("[%s]split=2[x%d][y%d];[x%d][y%d]freezeframes=first=%d:last=%d:replace=%d[o%d]" % (cur, k, k, k, k, a, b, a - 1, k)); cur = "o%d" % k
    subprocess.run([FF, "-y", "-loglevel", "error", "-i", "video_raw.mp4", "-filter_complex", ";".join(g), "-map", "[%s]" % cur,
                    "-c:v", "libx264", "-preset", "fast", "-crf", "17", "-pix_fmt", "yuv420p", "video.mp4"], check=True)
    print("고침 ok")
