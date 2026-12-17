# -*- coding: utf-8 -*-
"""풍자 엔딩 애니메이션 3종 (2026-11-26 FSD15 비 쇼츠 — "정의선이 머리를 잡거나, 쓰러지거나, 현대 본사가 무너지거나")
  python ending_rig.py headgrab 인물.png 배경영상.mp4 시작초 출력.mp4 길이 [--at 순간초]
  python ending_rig.py faint    인물.png 배경영상.mp4 시작초 출력.mp4 길이 [--at 순간초]
  python ending_rig.py hq       본사사진.jpg 0 0 출력.mp4 길이 [--at 순간초] [--box x0,y0,x1,y1]
  · headgrab: 종이 인형(흰 테두리)이 두 손으로 머리를 감싸 쥐고 부들부들 + 식은땀 + '멘붕' 소용돌이
  · faint:    휘청이다 뒤로 '꽈당' 쓰러짐 + 머리 위 별 빙글빙글
  · hq:       사진 속 건물(박스)이 아래부터 조각나 무너지고 먼지 구름 + 화면 흔들림
  결과 1080x1080 30fps 무음 → compose _plan 에 (경로, 시작초, (1,1,.5,.5,.5,.5))."""
import math, os, random, subprocess, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

MODE = sys.argv[1]
A = [a for a in sys.argv[2:] if not a.startswith("--")]
SRC, BG, BST, OUTP, DUR = A[0], A[1], float(A[2]), A[3], float(A[4])
AT = float(sys.argv[sys.argv.index("--at") + 1]) if "--at" in sys.argv else 1.2
FF = os.path.expanduser("~/ffmpeg/bin/ffmpeg.exe")
FONT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "assets", "fonts_pretendard", "Pretendard-Black.otf")
S, FPS = 1080, 30
N = int(round(DUR * FPS))
font = ImageFont.truetype(FONT, 110)
rng = random.Random(7)


def ease(x):
    x = min(1, max(0, x)); return x * x * (3 - 2 * x)


def sticker(im, w):
    big = Image.new("RGBA", (im.width + 4 * w, im.height + 4 * w), (0, 0, 0, 0)); big.paste(im, (2 * w, 2 * w))
    a2 = big.split()[3].filter(ImageFilter.MaxFilter(w * 2 + 1))
    wh = Image.new("RGBA", big.size, (255, 255, 255, 255)); wh.putalpha(a2); wh.alpha_composite(big)
    return wh


def rot_paste(canvas, img, pivot_img, pivot_xy, deg):
    m = 2 * (img.width + img.height); big = Image.new("RGBA", (m, m), (0, 0, 0, 0))   # 회전해도 잘리지 않게
    big.paste(img, (big.width // 2 - pivot_img[0], big.height // 2 - pivot_img[1]))
    big = big.rotate(deg, resample=Image.BICUBIC)
    canvas.alpha_composite(big, (int(pivot_xy[0] - big.width // 2), int(pivot_xy[1] - big.height // 2)))


def hand(skin=(240, 200, 170)):
    im = Image.new("RGBA", (130, 150), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.ellipse([15, 40, 115, 140], fill=skin)
    for i in range(4):
        d.rounded_rectangle([18 + i * 24, 0, 38 + i * 24, 80], 10, fill=skin)
    return sticker(im, 5)


def bg_frames():
    if MODE == "hq":
        return None
    return subprocess.Popen([FF, "-v", "error", "-ss", "%.2f" % BST, "-i", BG, "-t", "%.2f" % (DUR + 0.5), "-an", "-vf",
                             "fps=%d,scale=%d:%d:force_original_aspect_ratio=increase,crop=%d:%d,eq=brightness=-0.08" % (FPS, S, S, S, S),
                             "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)


enc = subprocess.Popen([FF, "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "%dx%d" % (S, S), "-r", str(FPS), "-i", "-",
                        "-c:v", "libx264", "-preset", "fast", "-crf", "17", "-pix_fmt", "yuv420p", OUTP], stdin=subprocess.PIPE)
bgp = bg_frames(); last = None

if MODE in ("headgrab", "faint"):
    p = Image.open(SRC).convert("RGBA")
    sc = (900 if MODE == 'headgrab' else 760) / p.height; p = sticker(p.resize((int(p.width * sc), int(p.height * sc))), 8)
    H = hand().resize((200, 230))
    drops = [(rng.uniform(-0.35, 0.35), rng.uniform(0, 1.2)) for _ in range(10)]
else:
    ph = Image.open(SRC).convert("RGB")
    box = [int(v) for v in (sys.argv[sys.argv.index("--box") + 1].split(",") if "--box" in sys.argv else (990, 330, 1770, 1400))]
    import cv2
    arr = np.array(ph); mask = np.zeros(arr.shape[:2], np.uint8); mask[box[1]:box[3], box[0]:box[2]] = 255
    sky = Image.fromarray(cv2.inpaint(arr, mask, 9, cv2.INPAINT_TELEA))
    side = min(ph.width, ph.height); cx = (box[0] + box[2]) // 2
    x0 = max(0, min(ph.width - side, cx - side // 2)); crop = (x0, ph.height - side, x0 + side, ph.height)
    full = ph.crop(crop).resize((S, S)); empty = sky.crop(crop).resize((S, S))
    k = S / side; bx0, by0, bx1, by1 = (box[0] - x0) * k, (box[1] - (ph.height - side)) * k, (box[2] - x0) * k, (box[3] - (ph.height - side)) * k
    tower = full.crop((int(bx0), int(by0), int(bx1), int(by1)))
    cw, ch = 6, 10; pw, phh = tower.width / cw, tower.height / ch
    chunks = []
    for r in range(ch):
        for c in range(cw):
            piece = tower.crop((int(c * pw), int(r * phh), int((c + 1) * pw), int((r + 1) * phh))).convert("RGBA")
            chunks.append(dict(img=piece, x=bx0 + c * pw, y=by0 + r * phh, delay=(ch - 1 - r) * 0.06 + rng.uniform(0, 0.15),
                               vx=rng.uniform(-90, 90), rot=rng.uniform(-200, 200)))

for f in range(N):
    t = f / FPS
    if MODE == "hq":
        u = t - AT
        if u < 0:
            cv = full.convert("RGBA")
        else:
            cv = empty.convert("RGBA")
            for c in sorted(chunks, key=lambda c: -c["y"]):
                tt = max(0.0, u - c["delay"]) * 0.75
                if tt > 3.5: continue
                y = c["y"] + 0.5 * 2600 * tt * tt; x = c["x"] + c["vx"] * tt
                if y > S + 200: continue
                rot_paste(cv, c["img"], (c["img"].width // 2, c["img"].height // 2), (x + c["img"].width / 2, y + c["img"].height / 2), c["rot"] * tt)
            d = ImageDraw.Draw(cv, "RGBA")                      # 먼지 구름
            for i in range(26):
                a = max(0.35, 1 - u / 3.2); r = 60 + 260 * min(1, u / 1.6) * (0.6 + 0.4 * ((i * 37) % 10) / 10)
                px = bx0 + (bx1 - bx0) * ((i * 53) % 100) / 100 + 40 * u * (1 if i % 2 else -1); py = S - 60 - ((i * 29) % 7) * 30 - 12 * u
                d.ellipse([px - r, py - r * 0.6, px + r, py + r * 0.6], fill=(185, 180, 170, int(150 * a)))
            if u < 0.9:
                d = ImageDraw.Draw(cv); d.text((S / 2, 300), "와르르!", font=font, fill=(230, 20, 20), anchor="mm", stroke_width=7, stroke_fill=(255, 255, 255))
        if 0 <= t - AT < 1.2:
            sh = int(12 * math.sin(t * 70)); cv = cv.transform(cv.size, Image.AFFINE, (1, 0, sh, 0, 1, sh // 2))
        z = 1 + 0.22 * t / DUR; w = S / z; ox = (S - w) * (0.5 + 0.15 * math.sin(t * 0.7)); oy = (S - w) * 0.6   # 무너진 뒤에도 계속 천천히 밀고 들어감(정지 판정 방지)
        cv = cv.crop((int(ox), int(oy), int(ox + w), int(oy + w))).resize((S, S))
        enc.stdin.write(cv.convert("RGB").tobytes()); continue
    raw = bgp.stdout.read(S * S * 3)
    if len(raw) == S * S * 3: last = raw
    cv = Image.frombytes("RGB", (S, S), last).convert("RGBA")
    cx, foot = S / 2, (S + 40 if MODE == 'headgrab' else S - 30)
    top = foot - p.height; head_y = top + p.height * 0.13
    if MODE == "headgrab":
        u = t - AT; k = ease(u / 0.35) if u > 0 else 0
        shake = 10 * math.sin(t * 40) * (1 if u > 0.35 else 0)
        cv.alpha_composite(p, (int(cx - p.width / 2 + shake), int(foot - p.height)))
        for side in (-1, 1):                                 # 두 손이 아래에서 올라와 머리 양옆을 감쌈
            hx = cx + side * (p.width * 0.36) + shake; hy = (foot + 150) * (1 - k) + head_y * k
            rot_paste(cv, H, (100, 115), (hx, hy), side * -20 * k)
        d = ImageDraw.Draw(cv)
        if u > 0.35:
            for dx, ph0 in drops:                            # 식은땀
                yy = head_y - 30 + ((u * 200 + ph0 * 150) % 190); xx = cx + dx * p.width * 0.55 + shake
                d.ellipse([xx - 12, yy - 18, xx + 12, yy + 18], fill=(120, 200, 255), outline=(255, 255, 255), width=3)
            for i in range(60):                              # 머리 위 소용돌이
                a = i * 0.35 + t * 6; r = 4 + i * 1.6
                d.ellipse([cx + r * math.cos(a) - 5, top - 40 + r * 0.5 * math.sin(a) - 5, cx + r * math.cos(a) + 5, top - 40 + r * 0.5 * math.sin(a) + 5], fill=(255, 230, 60))
            d.text((cx, 150), "멘붕!", font=font, fill=(230, 20, 20), anchor="mm", stroke_width=7, stroke_fill=(255, 255, 255))
    else:                                                    # faint
        u = t - AT
        if u < 0:
            ang = 4 * math.sin(t * 5)
        elif u < 0.5:
            ang = 14 * math.sin(u * 30) * (1 - u / 0.5)      # 휘청
        else:
            q = (u - 0.5) / 0.45; ang = 86 * min(1, q * q) + (5 * math.sin((u - 0.95) * 25) * math.exp(-(u - 0.95) * 4) if u > 0.95 else 0)
        qq = 0 if u < 0.5 else min(1, (u - 0.5) / 0.45); PV = (cx + 60 + 330 * qq, foot + 30 - 300 * qq); rot_paste(cv, p, (p.width // 2, p.height), PV, ang)
        if u > 0.95:
            d = ImageDraw.Draw(cv); hx, hy = PV[0] - p.height * 0.88, PV[1] - 70
            for i in range(5):
                a = t * 5 + i * 2 * math.pi / 5; sx, sy = hx + 150 * math.cos(a), hy - 60 + 45 * math.sin(a)
                pts = [(sx + (26 if j % 2 == 0 else 11) * math.cos(j * math.pi / 5), sy + (26 if j % 2 == 0 else 11) * math.sin(j * math.pi / 5)) for j in range(10)]
                d.polygon(pts, fill=(255, 225, 40), outline=(255, 255, 255))
            if u < 2.2:
                d.text((cx + 160, 220), "꽈당!", font=font, fill=(230, 20, 20), anchor="mm", stroke_width=7, stroke_fill=(255, 255, 255))
        if 0.9 < u < 1.15:
            sh = int(14 * math.sin(t * 90)); cv = cv.transform(cv.size, Image.AFFINE, (1, 0, sh, 0, 1, -sh // 2))
    enc.stdin.write(cv.convert("RGB").tobytes())
enc.stdin.close(); enc.wait()
if bgp: bgp.kill()
print("완료", MODE, OUTP, N, "프레임")
