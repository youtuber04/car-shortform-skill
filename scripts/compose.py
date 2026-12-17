# -*- coding: utf-8 -*-
"""이슈 쇼츠 조립(타겟 '경제스타' 스타일): 검은 화면 + 위 제목 2줄 고정(흰/노랑) + 가운데 사진·영상(1080x1080) + 흰 자막
   python compose.py  → final.mp4
   _plan.py: PLAN = {문장번호: [(소스, 시작초 또는 움직임), ...]} — 소스는 'source/ID.mp4' 또는 'photos/pNN.jpg'"""
import json
import math
import os
import subprocess
import sys
import wave
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.abspath(sys.argv[1]) if len(sys.argv) > 1 else os.getcwd()  # 작업 폴더(OUT)
os.chdir(HERE); sys.path.insert(0, HERE)
FF = os.path.expanduser("~/ffmpeg/bin/ffmpeg.exe")
FD = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "assets", "fonts_pretendard")
W, H, FPS = 1080, 1920, 30
MY, MS = 430, 1080                  # 사진·영상 칸 위치(y)와 크기
SPEED = 1.43                        # 내레이션 빠르기(2026-11-15: 1.59배가 너무 빨라 10% 줄임)
GAP = 0.06
TMP = "E:/tmp_issue_shorts"
os.makedirs(TMP, exist_ok=True); os.makedirs("_cuts", exist_ok=True); os.makedirs("_txt", exist_ok=True)


def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
    if r.returncode:
        print(r.stderr[-800:]); raise SystemExit("ffmpeg fail")


def font(w, s):
    return ImageFont.truetype(os.path.join(FD, "Pretendard-%s.otf" % w), s)


def text_png(path, lines, size=78, cols=((255, 255, 255),), stroke=8, weight="Black", gap=14, box=None, maxw=1010):
    """가운데 정렬 여러 줄 글자 PNG(투명 배경). 가장 긴 줄이 maxw 를 넘으면 글자를 줄여 화면 밖으로 잘리지 않게 한다"""
    while True:
        f = font(weight, size)
        bb = [f.getbbox(l, stroke_width=stroke) for l in lines]
        if max(b[2] - b[0] for b in bb) + 40 <= maxw or size <= 30:
            break
        size -= 2
    w = max(b[2] - b[0] for b in bb) + 40; h = sum(b[3] - b[1] for b in bb) + gap * (len(lines) - 1) + 40
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    if box:
        d.rounded_rectangle([0, 0, w - 1, h - 1], 18, fill=box)
    y = 20
    for i, (l, b) in enumerate(zip(lines, bb)):
        c = cols[i % len(cols)]
        d.text(((w - (b[2] - b[0])) / 2 - b[0], y - b[1]), l, font=f, fill=c, stroke_width=stroke, stroke_fill=(0, 0, 0))
        y += b[3] - b[1] + gap
    im.save(path)
    return w, h


def wav_dur(p):
    w = wave.open(p); return w.getnframes() / w.getframerate()


def chunks(s, n=13):
    """자막 조각: 띄어쓰기 기준 n자 안팎. 숫자와 단위(35만 원짜리, 2,500대, 8월부터 등)는 절대 가르지 않는다"""
    import re
    words = s.split(); toks = []
    for wd in words:
        if toks and (re.search(r"[0-9]만?$", toks[-1]) and re.match(r"^(원|대|만|억|%)", wd)):
            toks[-1] += " " + wd
        else:
            toks.append(wd)
    out, cur = [], ""
    for wd in toks:
        if cur and len(cur) + 1 + len(wd) > n:
            out.append(cur); cur = wd
        else:
            cur = (cur + " " + wd).strip()
    if cur:
        out.append(cur)
    return out


def cut(i, src, start, dur, mv):
    """한 컷(1080x1080, dur초) — 영상은 구간 자르기+느린 확대, 사진은 확대·이동 애니메이션(정지 금지)"""
    out = "_cuts/c%02d.mp4" % i
    n = max(1, int(round(dur * FPS)))     # 누적 프레임으로 길이를 정한다(예전 +2 프레임은 컷마다 쌓여 끝에서 화면이 2~3초 늦었다)
    z0, z1, x0, x1, y0, y1 = mv
    if src.endswith(".jpg"):
        zf = "zoompan=z='%f+(%f-%f)*on/%d':x='(iw-iw/zoom)*(%f+(%f-%f)*on/%d)':y='(ih-ih/zoom)*(%f+(%f-%f)*on/%d)':d=%d:s=%dx%d:fps=%d" % (
            z0, z1, z0, n, x0, x1, x0, n, y0, y1, y0, n, n, MS, MS, FPS)
        vf = "scale=%d:%d:force_original_aspect_ratio=increase,crop=%d:%d,%s" % (MS * 2, MS * 2, MS * 2, MS * 2, zf)
        run([FF, "-y", "-loglevel", "error", "-loop", "1", "-i", src, "-vf", vf + ",setpts=N/(%d*TB),format=yuv420p" % FPS, "-frames:v", str(n), "-r", str(FPS),
             "-c:v", "libx264", "-preset", "fast", "-crf", "17", out])
    else:
        try:                                # 원본 끝을 넘으면 그만큼 컷이 짧아져 뒤에서 화면이 멈춘다 → 시작점을 앞으로 당긴다(2026-11-19)
            sd = float(subprocess.run([os.path.join(os.path.dirname(FF), "ffprobe.exe"), "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", src],
                                      capture_output=True, text=True).stdout.strip())
            if start + n / FPS > sd - 0.2:
                start = max(0.0, sd - 0.2 - n / FPS)
        except ValueError:
            pass
        zf = "scale=%d:%d:force_original_aspect_ratio=increase,crop=%d:%d,zoompan=z='%f+(%f-%f)*on/%d':x='(iw-iw/zoom)*%f':y='(ih-ih/zoom)*%f':d=1:s=%dx%d:fps=%d" % (
            MS, MS, MS, MS, z0, z1, z0, n, (x0 + x1) / 2, (y0 + y1) / 2, MS, MS, FPS)
        run([FF, "-y", "-loglevel", "error", "-ss", "%.2f" % start, "-i", src, "-t", "%.3f" % (n / FPS), "-an", "-vf", "fps=%d,%s,setpts=N/(%d*TB),format=yuv420p" % (FPS, zf, FPS),   # 컷마다 0초부터 이어지게(틈이 있으면 이어 붙일 때 검은 깜빡임)
             "-frames:v", str(n), "-c:v", "libx264", "-preset", "fast", "-crf", "17", out])
    return out


def main():
    from _plan import PLAN, MOVES
    sc = json.load(open("scenes.json", encoding="utf-8"))
    t, subs, cuts, k = 0.4, [], [], 0
    for s in sc["scenes"]:
        d = wav_dur(s["audio"]) / SPEED
        s["t0"], s["t1"] = t, t + d
        parts = PLAN[s["id"]]
        cs = chunks(s["narration"]); tot = sum(len(c) for c in cs); a = t
        for c in cs:
            b = a + d * len(c) / tot; subs.append((a, b, c)); a = b
        seg_t = t if s["id"] > 1 else 0.0
        seg_end = t + d + GAP
        each = (seg_end - seg_t) / len(parts)
        for j, part in enumerate(parts):          # (소스, 시작초) 또는 (소스, 시작초, 움직임(z0,z1,x0,x1,y0,y1)) — 슬라이드의 특정 부분 확대용
            src, st = part[0], part[1]
            cuts.append((k, src, st, each, part[2] if len(part) > 2 else MOVES[k % len(MOVES)])); k += 1
        t = seg_end
    total = t + 0.6
    cuts[-1] = cuts[-1][:3] + (cuts[-1][3] + 0.6,) + cuts[-1][4:]
    acc, fixed = 0.0, []                      # 컷 경계를 누적 시간의 프레임 번호로 맞춰 드리프트 0
    for c in cuts:
        f0, f1 = int(round(acc * FPS)), int(round((acc + c[3]) * FPS)); acc += c[3]
        fixed.append(c[:3] + ((f1 - f0) / FPS,) + c[4:])
    files = [cut(*c) for c in fixed]
    with open("_cuts/list.txt", "w", encoding="utf-8") as f:
        for p in files:
            f.write("file '%s'\n" % os.path.abspath(p).replace("\\", "/"))
    run([FF, "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", "_cuts/list.txt", "-c", "copy", "_media.mp4"])
    tw, th = text_png("_txt/title.png", sc["title"], 100, ((255, 255, 255), (255, 228, 0)), 9, gap=18)
    # 바탕 = 검은 화면에 제목을 미리 그린 그림 한 장(2026-11-21: 제목을 따로 겹치면 컷 이음에서 2~3프레임 제목이 빠졌다)
    from PIL import Image as _I
    _bg = _I.new("RGB", (W, H), (0, 0, 0)); _t = _I.open("_txt/title.png").convert("RGBA")
    _bg.paste(_t, ((W - tw) // 2, MY - th - 26), _t); _bg.save("_txt/base.png")
    inputs = [FF, "-y", "-loglevel", "error", "-loop", "1", "-t", "%.2f" % total, "-framerate", str(FPS), "-i", "_txt/base.png",
              "-i", "_media.mp4", "-f", "lavfi", "-t", "0.1", "-i", "color=c=black:s=16x16"]
    # 제목은 검은 바탕에 먼저 얹는다 — 영상 위에 얹으면 컷 이음 프레임(시간 정보 어긋남)에서 제목이 빠졌다(2026-11-21)
    fl = "[0][1]overlay=0:%d:shortest=0[v1]" % MY
    last = "v1"
    for i, (a, b, c) in enumerate(subs):
        text_png("_txt/s%03d.png" % i, [c], 66, ((255, 255, 255),), 8)
        inputs += ["-loop", "1", "-t", "%.2f" % total, "-framerate", str(FPS), "-i", "_txt/s%03d.png" % i]
        fl += ";[%s][%d]overlay=(W-w)/2:%d:enable='between(t,%.3f,%.3f)'[w%d]" % (last, i + 3, MY + MS - 190, a, b, i); last = "w%d" % i
    json.dump(dict(total=total, scenes=[(s["id"], s["t0"], s["t1"]) for s in sc["scenes"]], cuts=[(c[0], c[1], c[3]) for c in cuts]),
              open("_timeline.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    run(inputs + ["-filter_complex", fl, "-map", "[%s]" % last, "-t", "%.2f" % total, "-c:v", "libx264", "-preset", "medium", "-crf", "18",
                  "-pix_fmt", "yuv420p", "-r", str(FPS), "video.mp4"])
    print("video.mp4 ok", round(total, 2), "cuts", len(cuts), "subs", len(subs))
    # 깜빡임 절대 금지(사용자 지시 2026-11-18): 조립 직후 가운데 칸의 0.1초 검은 깜빡임을 자동으로 메운다
    subprocess.run([sys.executable, os.path.join(os.path.dirname(os.path.abspath(__file__)), "fix_black.py"), os.getcwd()], check=True)
    if os.path.exists("video_raw.mp4"):
        os.remove("video_raw.mp4")


if __name__ == "__main__":
    main()
