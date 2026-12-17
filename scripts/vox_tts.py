# -*- coding: utf-8 -*-
"""VoxCPM2(내 컴퓨터 GPU)로 scenes.json 문장 목소리 만들기 — API 없음 (2026-11-21 사용자 지시)
  python vox_tts.py OUT [--voice my_voice.wav] [--rate 5.8] [--force]
  · 서버: 'V1.0 영상자동화 모션그래픽+voxcpm본체tts' 스킬의 scripts/voxcpm/server.py (포트 8808). 꺼져 있으면 켜고 기다린다.
  · 목소리: 그 스킬 voices/ 의 참조 wav(기본 my_voice.wav = 사용자 본인 목소리)
  · 빠르기: compose·audio 가 1.43배로 빨리 트는 기준(Charon 원본 약 5.8자/초)에 맞춰 문장마다 atempo 로 맞춘다
  · 결과: OUT/audio/NN.wav + scenes.json 각 씬 "audio" """
import json, os, subprocess, sys, time, urllib.request, wave

VS = os.path.expanduser("~/.claude/skills/V1.0 영상자동화 모션그래픽+voxcpm본체tts")
VOX = r"C:\Users\USER\Desktop\클로드 폴더\자동영상 만들기 스크립트 투 모션\VoxCPM-main"
FF = os.path.expanduser("~/ffmpeg/bin/ffmpeg.exe")
URL = "http://127.0.0.1:8808"
args = [a for a in sys.argv[1:] if not a.startswith("--")]
opt = lambda k, d: sys.argv[sys.argv.index(k) + 1] if k in sys.argv else d
OUT = args[0]
VOICE = os.path.join(VS, "voices", opt("--voice", "my_voice.wav"))
RATE = float(opt("--rate", "5.8"))
FORCE = "--force" in sys.argv


def up():
    try:
        return json.load(urllib.request.urlopen(URL + "/health", timeout=3)).get("ok")
    except Exception:
        return False


if not up():
    log = open(os.path.join(os.environ.get("TEMP", "."), "voxcpm_server.log"), "w")
    subprocess.Popen([os.path.join(VOX, ".venv", "Scripts", "python.exe"), os.path.join(VS, "scripts", "voxcpm", "server.py"),
                      "--model", os.path.join(VOX, "pretrained_models", "VoxCPM2"), "--port", "8808", "--dtype", "float16"],
                     stdout=log, stderr=log, creationflags=0x00000200)
    for _ in range(60):
        time.sleep(5)
        if up():
            break
    else:
        sys.exit("VoxCPM2 서버가 켜지지 않음 — 로그: " + log.name)

sj = os.path.join(OUT, "scenes.json")
data = json.load(open(sj, encoding="utf-8"))
pron = sorted((data.get("pronounce") or {}).items(), key=lambda kv: -len(kv[0]))
os.makedirs(os.path.join(OUT, "audio"), exist_ok=True)
for sc in data["scenes"]:
    name = "%02d.wav" % sc["id"]
    dst = os.path.join(OUT, "audio", name)
    sc["audio"] = "audio/" + name
    if os.path.exists(dst) and not FORCE:
        continue
    text = sc.get("tts_text") or sc["narration"]
    for k, v in pron:
        text = text.replace(k, v)
    body = json.dumps({"text": text, "reference_wav": VOICE, "cfg": 2.0, "steps": 10, "seed": int(sc.get("seed", 42)), "sr": 44100}).encode()
    pcm = urllib.request.urlopen(urllib.request.Request(URL + "/tts", body, {"Content-Type": "application/json"}), timeout=1800).read()
    raw = dst + ".raw.wav"
    with wave.open(raw, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(44100); w.writeframes(pcm)
    # 앞뒤 무음 자르고 길이 재기
    trim = dst + ".trim.wav"
    subprocess.run([FF, "-y", "-loglevel", "error", "-i", raw, "-af",
                    "silenceremove=start_periods=1:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse", trim], check=True)
    with wave.open(trim) as w:
        dur = w.getnframes() / w.getframerate()
    chars = len(sc["narration"].replace(" ", ""))
    tempo = max(0.8, min(1.35, dur * RATE / chars))
    subprocess.run([FF, "-y", "-loglevel", "error", "-i", trim, "-af", "atempo=%.3f,apad=pad_dur=0.12" % tempo, dst], check=True)
    os.remove(raw); os.remove(trim)
    print("%s %.2f초 → 빠르기 %.2f배  %s" % (name, dur, tempo, sc["narration"][:24]), flush=True)
json.dump(data, open(sj, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("== VoxCPM2 TTS 완료:", OUT)
