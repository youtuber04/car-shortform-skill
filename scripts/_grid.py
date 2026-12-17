# -*- coding: utf-8 -*-
"""시각 표시 격자: python _grid.py <영상> <간격초> <출력.jpg>"""
import os
import subprocess
import sys
from PIL import Image, ImageDraw

FF = os.path.expanduser("~/ffmpeg/bin/ffmpeg.exe")
src, step, out = sys.argv[1], float(sys.argv[2]), sys.argv[3]
dur = float(subprocess.run([FF.replace("ffmpeg.exe", "ffprobe.exe"), "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", src],
                           capture_output=True, text=True).stdout.strip())
tw, th, cols = 240, 135, 8
import tempfile, glob
td = tempfile.mkdtemp(dir="E:/")
subprocess.run([FF, "-v", "error", "-i", src, "-vf", "fps=1/%g,scale=%d:%d" % (step, tw, th), "-frames:v", "64", td + "/f_%03d.png"])
fs = sorted(glob.glob(td + "/f_*.png"))
rows = (len(fs) + cols - 1) // cols
sheet = Image.new("RGB", (cols * tw, max(1, rows) * th), "black"); d = ImageDraw.Draw(sheet)
for i, f in enumerate(fs):
    x, y = (i % cols) * tw, (i // cols) * th
    sheet.paste(Image.open(f).convert("RGB"), (x, y)); os.remove(f)
    d.rectangle([x, y, x + 46, y + 16], fill="black"); d.text((x + 3, y + 2), "%d" % (i * step), fill="yellow")
os.rmdir(td)
sheet.save(out, quality=85)
print("ok", len(fs))
