# -*- coding: utf-8 -*-
"""판매 순위판 영상(1080x1080, 숏폼 가운데 칸용) — 막대가 위에서부터 차례로 자라고 숫자가 0부터 올라감, 끝까지 은은한 빛이 지나가 정지 판정 없음
  python rank_board.py 순위.json 출력.mp4 길이초 [--hi 0]
  순위.json = {"title": "11월 수입차 브랜드 TOP10", "unit": "대", "rows": [["테슬라", 12706], ["BMW", 6337], ...]}
  --hi N : N번째 줄(0부터)을 파란색으로 강조(없으면 1위만)"""
import json, math, os, subprocess, sys
from PIL import Image, ImageDraw, ImageFont

A = [a for a in sys.argv[1:] if not a.startswith("--")]
D = json.load(open(A[0], encoding="utf-8")); OUTP, DUR = A[1], float(A[2])
HI = int(sys.argv[sys.argv.index("--hi") + 1]) if "--hi" in sys.argv else 0
FF = os.path.expanduser("~/ffmpeg/bin/ffmpeg.exe")
FD = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "assets", "fonts_pretendard")
f = lambda w, s: ImageFont.truetype(os.path.join(FD, "Pretendard-%s.otf" % w), s)
S, FPS = 1080, 30; N = int(round(DUR * FPS))
rows = D["rows"]; n = len(rows); mx = max(v for _, v in rows)
top, bottom = 150, 1040; rh = (bottom - top) / n
fn = f("Bold", int(min(54, rh * 0.48))); fv = f("Black", int(min(54, rh * 0.5))); ft = f("Black", 60); fr = f("Black", int(min(46, rh * 0.42)))
name_w = max(ImageDraw.Draw(Image.new("RGB", (1, 1))).textlength(r[0], font=fn) for r in rows)
val_w = ImageDraw.Draw(Image.new("RGB", (1, 1))).textlength("{:,}{}".format(mx, D.get("unit", "")), font=fv)
x0 = 40 + 70 + name_w + 24; bar_max = S - 40 - val_w - 24 - x0
assert bar_max > 200, "이름·숫자가 너무 길다"
enc = subprocess.Popen([FF, "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "%dx%d" % (S, S), "-r", str(FPS), "-i", "-",
                        "-c:v", "libx264", "-preset", "fast", "-crf", "17", "-pix_fmt", "yuv420p", OUTP], stdin=subprocess.PIPE)
ease = lambda x: 1 - (1 - min(1, max(0, x))) ** 3
for k in range(N):
    t = k / FPS
    im = Image.new("RGB", (S, S), (12, 14, 20)); d = ImageDraw.Draw(im)
    d.text((S / 2, 75), D["title"], font=ft, fill=(255, 255, 255), anchor="mm")
    for i, (name, v) in enumerate(rows):
        y = top + i * rh + rh / 2; p = ease((t - 0.15 - i * 0.12) / 0.7)
        hi = i == HI
        col = (40, 120, 255) if hi else (90, 98, 115)
        d.text((40, y), str(i + 1), font=fr, fill=(255, 210, 0) if i < 3 else (170, 175, 185), anchor="lm")
        d.text((40 + 70, y), name, font=fn, fill=(255, 255, 255), anchor="lm")
        w = max(4, bar_max * v / mx * p); bh = min(rh * 0.56, 70)
        d.rounded_rectangle([x0, y - bh / 2, x0 + w, y + bh / 2], radius=int(bh / 3), fill=col)
        sx = x0 + ((t * 420 + i * 90) % (bar_max + 300)) - 150      # 막대 위로 지나가는 은은한 빛
        if x0 < sx < x0 + w:
            d.rounded_rectangle([sx, y - bh / 2, min(x0 + w, sx + 60), y + bh / 2], radius=int(bh / 3), fill=tuple(min(255, c + 45) for c in col))
        d.text((x0 + w + 16, y), "{:,}{}".format(int(v * p), D.get("unit", "")), font=fv, fill=(255, 255, 255) if hi else (215, 220, 228), anchor="lm")
    enc.stdin.write(im.tobytes())
enc.stdin.close(); enc.wait(); print("완료", OUTP)
