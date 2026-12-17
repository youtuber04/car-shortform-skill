# -*- coding: utf-8 -*-
"""정보 카드 영상(1080x1080, 숏폼 가운데 칸용) — 제목 + 줄 목록. 처음부터 모든 줄을 흐리게 보이고, 그 줄을 말하는 순간(at초) 진하게·파랑 강조.
줄 옆을 은은한 빛이 지나가 정지 판정이 나지 않는다.
  python info_card.py 카드.json 출력.mp4 길이초
  카드.json = {"title": "테슬라 FSD 특례 신청", "rows": [["10월 22일", "1차 특례 신청", 0.0], ["첨부", "설명서 2장 + 승인서 표지 3장", 2.4], ...]}
  (줄 = [왼쪽 꼬리표, 본문, 켜지는 초]) — 마지막 줄을 '내 생각' 처럼 노랑으로 하려면 4번째 값 "y" """
import json, os, subprocess, sys, textwrap
from PIL import Image, ImageDraw, ImageFont

D = json.load(open(sys.argv[1], encoding="utf-8")); OUTP, DUR = sys.argv[2], float(sys.argv[3])
FF = os.path.expanduser("~/ffmpeg/bin/ffmpeg.exe")
FD = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "assets", "fonts_pretendard")
f = lambda w, s: ImageFont.truetype(os.path.join(FD, "Pretendard-%s.otf" % w), s)
S, FPS = 1080, 30; N = int(round(DUR * FPS)); rows = D["rows"]; n = len(rows)
top, bottom = 170, D.get("bottom", 860); rh = (bottom - top) / n   # 아래 180px 는 자막 자리(2026-12-08 결론 줄이 자막에 가림)
ft = f("Black", 62); fk = f("Black", int(min(40, rh * 0.3))); fb = f("Bold", int(min(46, rh * 0.34)))
tag_w = max(ImageDraw.Draw(Image.new("RGB", (1, 1))).textlength(r[0], font=fk) for r in rows) + 40
body_w = S - 60 - (60 + tag_w + 28)


def wrap(t, font):
    d = ImageDraw.Draw(Image.new("RGB", (1, 1))); out, cur = [], ""
    for w in t.split(" "):
        nx = (cur + " " + w).strip()
        if d.textlength(nx, font=font) > body_w and cur:
            out.append(cur); cur = w
        else:
            cur = nx
    return out + [cur]


enc = subprocess.Popen([FF, "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "%dx%d" % (S, S), "-r", str(FPS), "-i", "-",
                        "-c:v", "libx264", "-preset", "fast", "-crf", "17", "-pix_fmt", "yuv420p", OUTP], stdin=subprocess.PIPE)
for k in range(N):
    t = k / FPS
    im = Image.new("RGB", (S, S), (12, 14, 20)); d = ImageDraw.Draw(im)
    d.text((S / 2, 85), D["title"], font=ft, fill=(255, 255, 255), anchor="mm")
    cur = max([i for i, r in enumerate(rows) if t >= r[2]] or [-1])
    for i, r in enumerate(rows):
        tag, body, at = r[0], r[1], r[2]; yel = len(r) > 3 and r[3] == "y"
        y = top + i * rh + rh / 2; on = t >= at; now = i == cur
        a = 1.0 if now else (0.75 if on else 0.28)
        mix = lambda c: tuple(int(12 + (v - 12) * a) for v in c)
        base = (255, 210, 0) if yel else (40, 120, 255)
        box = [40, y - rh * 0.42, S - 40, y + rh * 0.42]
        if now:
            d.rounded_rectangle(box, radius=22, fill=(24, 34, 58), outline=base, width=4)
            sx = 40 + ((t * 500) % (S + 200)) - 100                  # 지나가는 빛
            d.rounded_rectangle([max(44, sx), box[1] + 4, min(S - 44, sx + 90), box[3] - 4], radius=18, fill=(34, 48, 80)) if 44 < sx + 90 and sx < S - 44 else None
        d.rounded_rectangle([60, y - 30, 60 + tag_w, y + 30], radius=14, fill=mix(base))
        d.text((60 + tag_w / 2, y), tag, font=fk, fill=mix((10, 12, 18)) if not on else (10, 12, 18), anchor="mm")
        lines = wrap(body, fb); lh = fb.size * 1.2; y0 = y - lh * (len(lines) - 1) / 2
        for j, L in enumerate(lines):
            d.text((60 + tag_w + 28, y0 + j * lh), L, font=fb, fill=mix((255, 255, 255)), anchor="lm")
    enc.stdin.write(im.tobytes())
enc.stdin.close(); enc.wait(); print("완료", OUTP)
