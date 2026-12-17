# -*- coding: utf-8 -*-
"""소리: 내레이션(1.06배) + 직접 만든 효과음(컷 전환 휙·강조 쿵) + 직접 만든 BGM(내레이션의 20% 크기) → mix.wav"""
import json
import sys
import os
import subprocess
import numpy as np
from scipy import signal
from scipy.io import wavfile

HERE = os.path.abspath(sys.argv[1]) if len(sys.argv) > 1 else os.getcwd(); os.chdir(HERE)  # 작업 폴더(OUT)
FF = os.path.expanduser("~/ffmpeg/bin/ffmpeg.exe")
SR = 48000
SPEED = 1.43
VOICE_GAIN = 1.2                       # 목소리 20% 더 크게(2026-11-15)
BGM_RATIO = 0.28                       # 배경음악 크기 = 내레이션의 28%(2026-11-15: 40%에서 30% 줄임)
BGM_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "assets", "bgm", "joyful_serenity.wav")
RNG = np.random.default_rng(3)
TL = json.load(open("_timeline.json", encoding="utf-8"))
SC = json.load(open("scenes.json", encoding="utf-8"))
N = int(SR * TL["total"])


def tt(d):
    return np.arange(int(SR * d)) / SR


def flt(x, kind, f, o=2):
    return signal.sosfilt(signal.butter(o, f, kind, fs=SR, output="sos"), x)


def load(p, speed):
    out = "_aud_%s" % os.path.basename(p)
    subprocess.run([FF, "-y", "-loglevel", "error", "-i", p, "-af", "atempo=%.3f,acompressor=threshold=0.1:ratio=3:attack=5:release=120,aresample=%d" % (speed, SR), "-ac", "1", out], check=True)
    sr, x = wavfile.read(out); os.remove(out)
    return x.astype(np.float64) / 32768.0


def put(buf, t, s, g=1.0):
    i = int(t * SR)
    if i < len(buf):
        s = s[: len(buf) - i]; buf[i:i + len(s)] += s * g


def whoosh(d=0.32):
    x = tt(d); n = flt(RNG.standard_normal(len(x)), "band", [500, 4000])
    return n * np.sin(np.pi * x / d) ** 3 * 0.35


def thump(d=0.5):
    x = tt(d); ph = 2 * np.pi * np.cumsum(55 + 90 * np.exp(-x / 0.04)) / SR
    return np.tanh(2 * np.sin(ph) * np.exp(-x / 0.12)) * 0.7


def bgm(total):
    """잔잔하지만 긴장감 있는 뉴스 쇼츠풍: 96 BPM, 낮은 킥·가벼운 하이햇·단조 플럭 아르페지오·패드"""
    beat = 60 / 96.0; m = np.zeros(int(SR * total) + SR)
    notes = [146.83, 174.61, 220.0, 261.63, 220.0, 174.61, 196.0, 233.08]       # D단조 아르페지오
    pad_ch = [(73.42, 110.0, 146.83), (58.27, 87.31, 116.54), (65.41, 98.0, 130.81), (55.0, 82.41, 110.0)]
    k = 0
    while k * beat < total:
        t = k * beat
        if k % 4 in (0, 2):
            put(m, t, thump(0.4), 0.35)
        put(m, t + beat / 2, flt(RNG.standard_normal(int(SR * 0.05)), "high", 7000) * np.exp(-tt(0.05) / 0.01), 0.12)
        for h in (0, 1):
            f = notes[(k * 2 + h) % 8]; x = tt(0.35)
            put(m, t + h * beat / 2, flt(signal.sawtooth(2 * np.pi * f * x) * np.exp(-x / 0.12), "low", 2200), 0.16)
        if k % 8 == 0:
            ch = pad_ch[(k // 8) % 4]; x = tt(beat * 8)
            pad = sum(np.sin(2 * np.pi * f * x) for f in ch) * np.minimum(1, x / 0.6) * np.minimum(1, (beat * 8 - x) / 0.6)
            put(m, t, flt(pad, "low", 900), 0.10)
        k += 1
    return m[: int(SR * total)]


def rms(x):
    return float(np.sqrt(np.mean(x ** 2)) + 1e-9)


SFXD = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "assets", "sfx")   # V4.8 쿠팡 스킬 효과음 복사본
ROT = ["evan/pop_tap.mp3", "evan/finger_snap.mp3", "evan/click_mouse.mp3", "lizy/pong.mp3", "evan/ok_touch.mp3", "lizy/camera_shutter.mp3",
       "channel/knock_1.wav", "channel/pop_2.wav"]                      # 화면 전환마다 돌아가며(슉 계열 제외)
CTX = {}   # 문장 첫 컷의 상황 소리 — 편마다 scenes.json "ctx" 로 지정(1편 값이 다른 편에 남지 않게 비움)


def sfile(rel, peak):
    out = "_sfx_tmp.wav"
    subprocess.run([FF, "-y", "-loglevel", "error", "-i", os.path.join(SFXD, rel), "-ac", "1", "-ar", str(SR), out], check=True)
    sr, x = wavfile.read(out); os.remove(out)
    x = x.astype(np.float64); x /= (np.abs(x).max() + 1e-9)
    return x * peak


def main():
    narr = np.zeros(N); sfx = np.zeros(N)
    t0 = {i: a for i, a, b in TL["scenes"]}
    for s in SC["scenes"]:
        put(narr, t0[s["id"]], load(s["audio"], SPEED), 1.0)
    narr *= 0.5 / np.abs(narr).max()
    put(sfx, 0.0, sfile("channel/start_ding.wav", 0.32))                # 0초 시작 띠링
    starts = {round(a, 2): i for i, a in t0.items()}
    tc, r = 0.0, 0
    for k, src, d in TL["cuts"]:
        if tc > 0.1:
            sid = starts.get(round(tc, 2)); ctx = {int(k): v for k, v in SC.get("ctx", {}).items()}   # 편마다 scenes.json "ctx": {문장번호: 효과음}
            if sid in ctx:
                put(sfx, tc - 0.03, sfile(ctx[sid], 0.24))
            else:
                put(sfx, tc - 0.03, sfile(ROT[r % len(ROT)], 0.2)); r += 1
        tc += d
    if os.path.exists(BGM_FILE):
        subprocess.run([FF, "-y", "-loglevel", "error", "-i", BGM_FILE, "-ac", "1", "-ar", str(SR), "_bgm_tmp.wav"], check=True)
        sr, b = wavfile.read("_bgm_tmp.wav"); os.remove("_bgm_tmp.wav")
        b = b.astype(np.float64)
        while len(b) < N:
            b = np.concatenate([b, b])
        b = b[:N] * np.minimum(1, tt(TL["total"])[:N] / 0.4)
    else:
        b = bgm(TL["total"])
    speech = narr[np.abs(narr) > 0.01]
    b *= BGM_RATIO * rms(speech) / rms(b)
    fade = np.minimum(1, (TL["total"] - tt(TL["total"])[:N]) / 0.8)
    mix = (narr * VOICE_GAIN + sfx + b) * fade
    mix = mix / np.abs(mix).max() * 10 ** (-1.5 / 20)
    wavfile.write("mix.wav", SR, np.stack([mix, mix], 1).astype(np.float32))
    print("mix.wav ok", round(TL["total"], 2), "bgm/speech rms", round(rms(b) / rms(speech), 2))


if __name__ == "__main__":
    main()
