# -*- coding: utf-8 -*-
"""풍자 컷아웃(종이 인형) 리깅 애니메이션: 왼쪽 인물이 오른쪽 인물의 엉덩이를 차서 멀리 날려 보낸다 (2026-11-22 FSD15 쇼츠)
  python kick_rig.py 왼쪽.png 오른쪽.png 배경영상.mp4 배경시작초 출력.mp4 길이초 [--kick 차는순간초]
  · 인물 PNG = seg.py(torchvision Mask R-CNN)로 오린 상반신(허벅지까지). 다리는 만화풍으로 그려 붙이고 엉덩이 쪽 관절(피벗)로 돌린다.
  · 오른쪽 인물은 좌우를 뒤집어 등을 왼쪽 인물 쪽으로 — 엉덩이를 차이는 자세.
  · 흰 테두리 스티커 느낌(누가 봐도 풍자 그림), 배경 = 계속 움직이는 실사 영상(정지 판정 방지).
  · 결과 1080x1080 30fps, 소리 없음 — compose.py _plan 에 (경로, 시작초, (1,1,.5,.5,.5,.5)) 로 넣는다."""
import math, os, subprocess, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

A = [a for a in sys.argv[1:] if not a.startswith("--")]
LP, RP, BG, BST, OUTP, DUR = A[0], A[1], A[2], float(A[3]), A[4], float(A[5])
K = float(sys.argv[sys.argv.index("--kick") + 1]) if "--kick" in sys.argv else 1.6
FF = os.path.expanduser("~/ffmpeg/bin/ffmpeg.exe")
FONT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "assets", "fonts_pretendard", "Pretendard-Black.otf")
S, FPS = 1080, 30
N = int(round(DUR * FPS))
GROUND = 1050


def sticker(im, w):
    a = im.split()[3].filter(ImageFilter.MaxFilter(w * 2 + 1))
    base = Image.new("RGBA", im.size, (255, 255, 255, 0)); base.putalpha(a)
    pad = Image.new("RGBA", (im.width + 4 * w, im.height + 4 * w), (0, 0, 0, 0))
    big = Image.new("RGBA", pad.size, (0, 0, 0, 0)); big.paste(im, (2 * w, 2 * w))
    a2 = big.split()[3].filter(ImageFilter.MaxFilter(w * 2 + 1))
    wh = Image.new("RGBA", pad.size, (255, 255, 255, 255)); wh.putalpha(a2)
    wh.alpha_composite(big)
    return wh


def leg(length, width, color, shoe=(18, 18, 20)):
    """위가 피벗(엉덩이)인 다리 그림: 바지 + 신발(앞쪽 = 오른쪽)."""
    im = Image.new("RGBA", (width + 90, length + 60), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([10, 0, 10 + width, length], 26, fill=color)
    d.ellipse([0, length - 30, width + 85, length + 40], fill=shoe)
    return sticker(im, 6)


def rot_paste(canvas, img, pivot_img, pivot_xy, deg):
    """img 의 pivot_img 지점을 캔버스 pivot_xy 에 두고 deg 만큼(반시계) 돌려 붙인다."""
    m = 2 * (img.width + img.height); big = Image.new("RGBA", (m, m), (0, 0, 0, 0))   # 회전해도 잘리지 않게
    ox, oy = big.width // 2 - pivot_img[0], big.height // 2 - pivot_img[1]
    big.paste(img, (ox, oy))
    big = big.rotate(deg, resample=Image.BICUBIC)
    canvas.alpha_composite(big, (int(pivot_xy[0] - big.width // 2), int(pivot_xy[1] - big.height // 2)))


def ease(x):
    x = min(1, max(0, x)); return x * x * (3 - 2 * x)


musk = Image.open(LP).convert("RGBA"); chung = Image.open(RP).convert("RGBA").transpose(Image.FLIP_LEFT_RIGHT)
LEGL = 220
ms = (GROUND - LEGL + 40) / musk.height * 0.82; musk = sticker(musk.resize((int(musk.width * ms), int(musk.height * ms))), 7)
cs = (GROUND - LEGL + 40) / chung.height * 0.78; chung = sticker(chung.resize((int(chung.width * cs), int(chung.height * cs))), 7)
mleg = leg(LEGL, 92, (22, 22, 26)); cleg = leg(LEGL - 10, 86, (48, 50, 56))
font = ImageFont.truetype(FONT, 120)

# 배경 영상 프레임 읽기(1080x1080, 조금 어둡게)
bgp = subprocess.Popen([FF, "-v", "error", "-ss", "%.2f" % BST, "-i", BG, "-t", "%.2f" % (DUR + 0.5), "-an", "-vf",
                        "fps=%d,scale=%d:%d:force_original_aspect_ratio=increase,crop=%d:%d,eq=brightness=-0.06" % (FPS, S, S, S, S),
                        "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
enc = subprocess.Popen([FF, "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "%dx%d" % (S, S), "-r", str(FPS), "-i", "-",
                        "-c:v", "libx264", "-preset", "fast", "-crf", "17", "-pix_fmt", "yuv420p", OUTP], stdin=subprocess.PIPE)
VP = (560, 360)                                      # 날아가 사라지는 곳(도로 소실점 근처)
MX, CX = 300, 760                                     # 두 인물 가운데 x
last = None
for f in range(N):
    t = f / FPS
    raw = bgp.stdout.read(S * S * 3)
    if len(raw) == S * S * 3:
        last = raw
    cv = Image.frombytes("RGB", (S, S), last).convert("RGBA")
    # 머스크: 왼쪽에서 들어와 선다
    mx = MX - 420 * (1 - ease(t / 0.5)); bob = 6 * math.sin(t * 7)
    mhip = (mx + musk.width * 0.12, GROUND - LEGL + 18)
    rot_paste(cv, mleg, (56, 0), (mhip[0] - 36, mhip[1]), 0)                      # 서 있는 다리
    if t < K - 0.6: kd = 0
    elif t < K - 0.22: kd = -38 * ease((t - (K - 0.6)) / 0.38)                     # 뒤로 젖힘
    elif t < K: kd = -38 + 128 * ((t - (K - 0.22)) / 0.22) ** 2                    # 차기
    elif t < K + 0.35: kd = 90
    else: kd = 90 * (1 - ease((t - K - 0.35) / 0.45))
    # rotate()는 반시계 → 발을 앞(오른쪽)으로 차려면 양수
    rot_paste(cv, mleg, (56, 0), (mhip[0] + 30, mhip[1]), kd)
    cv.alpha_composite(musk, (int(mx - musk.width / 2), int(GROUND - LEGL + 40 - musk.height + bob)))
    # 정의선: 등지고 서 있다가 차이면 오른쪽 위로 빙글빙글 날아감
    if t < K:
        cb = 5 * math.sin(t * 5 + 1)
        chip = (CX - chung.width * 0.05, GROUND - LEGL + 18)
        rot_paste(cv, cleg, (53, 0), (chip[0] - 30, chip[1]), 4 * math.sin(t * 5))
        rot_paste(cv, cleg, (53, 0), (chip[0] + 26, chip[1]), -4 * math.sin(t * 5))
        cv.alpha_composite(chung, (int(CX - chung.width / 2), int(GROUND - LEGL + 40 - chung.height + cb)))
    else:
        tau = t - K
        if tau < 1.5:
            g = Image.new("RGBA", (chung.width + 200, chung.height + LEGL + 60), (0, 0, 0, 0))
            g.alpha_composite(chung, (100, 0))
            rot_paste(g, cleg, (53, 0), (100 + chung.width * 0.42, chung.height - 22), -25)
            rot_paste(g, cleg, (53, 0), (100 + chung.width * 0.62, chung.height - 22), 35)
            k = ease(tau / 1.5); sc = max(0.04, 1 - 0.96 * k)      # 도로 저 멀리(소실점)로 날아가며 작아짐
            g = g.resize((max(4, int(g.width * sc)), max(4, int(g.height * sc))))
            px = CX + (VP[0] - CX) * k + 160 * math.sin(math.pi * k); py = (GROUND - 420) + (VP[1] - (GROUND - 420)) * k - 380 * math.sin(math.pi * k)
            rot_paste(cv, g, (g.width // 2, g.height // 2), (px, py), -720 * tau)
        if 1.4 < tau < 2.6:                           # 날아간 자리에서 반짝 별
            k = (tau - 1.4) / 1.2; r = 40 * math.sin(math.pi * k)
            d = ImageDraw.Draw(cv); cx0, cy0 = VP
            pts = [(cx0 + (r if i % 2 == 0 else r * 0.4) * math.cos(i * math.pi / 4 + tau * 6), cy0 + (r if i % 2 == 0 else r * 0.4) * math.sin(i * math.pi / 4 + tau * 6)) for i in range(8)]
            if r > 2: d.polygon(pts, fill=(255, 236, 80, 255))
    if K <= t < K + 0.45:                             # 맞는 순간 '뻥!'
        d = ImageDraw.Draw(cv); hx, hy = CX - 120, GROUND - LEGL - 40; k = 1 + 0.4 * (t - K) / 0.45
        star = [(hx + (150 * k if i % 2 == 0 else 70 * k) * math.cos(i * math.pi / 8), hy + (150 * k if i % 2 == 0 else 70 * k) * math.sin(i * math.pi / 8)) for i in range(16)]
        d.polygon(star, fill=(255, 220, 0, 255), outline=(230, 30, 30, 255), width=8)
        d.text((hx, hy), "뻥!", font=font, fill=(230, 20, 20), anchor="mm", stroke_width=6, stroke_fill=(255, 255, 255))
    if K <= t < K + 0.25:                             # 화면 흔들림
        sh = int(14 * math.sin(t * 90)); cv = cv.transform(cv.size, Image.AFFINE, (1, 0, sh, 0, 1, -sh // 2))
    enc.stdin.write(cv.convert("RGB").tobytes())
enc.stdin.close(); enc.wait(); bgp.kill()
print("완료", OUTP, N, "프레임, 차는 순간 %.2f초" % K)
