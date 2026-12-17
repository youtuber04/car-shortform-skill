# -*- coding: utf-8 -*-
"""FSD15 쇼츠 3편 화면 계획 + 발차기 애니메이션 렌더 — python _fsd15_plan.py <편번호>"""
import json, os, random, subprocess, sys, wave
EP = int(sys.argv[1])
OUT = "E:/팡피디_작업/20261122_FSD15쇼츠%d" % EP
SRC = "E:/팡피디_작업/20261122_FSDv15/source/"
SK = os.path.expanduser("~/.claude/skills/V7.0 자동차 숏폼/scripts")
C = json.load(open("E:/팡피디_작업/_fsd15_pick/cands.json"))
GOOD = [7, 11, 12, 13, 44, 47, 48, 52, 53, 54, 56, 63, 64,
        65, 66, 67, 68, 69, 70, 71, 72, 73, 76, 80, 81, 82, 83, 84, 85, 86, 87, 88, 91, 92, 93, 94, 95, 96, 97, 98, 99, 100, 101, 102, 103,
        106, 107, 108, 110, 112, 113, 114, 115, 116, 117, 118, 119, 120, 122, 123, 124, 125, 126, 127, 129, 134, 135, 136, 137, 139, 140,
        141, 142, 143, 144, 146, 147, 148, 149, 150, 151, 153, 154, 155, 157, 159]
POKE = SRC + "hyundai_poke__kjwbLKMdcng.mp4"
PK = [(POKE, s) for s in (19.0, 22.5, 27.5, 12.5, 7.5, 31.0, 1.0, 24.0, 33.0, 15.5)]
PH = lambda n: ("photos/%s.jpg" % n, 0)
NOMOVE = (1.0, 1.0, 0.5, 0.5, 0.5, 0.5)
# 편마다: 피카츄 문장, 정의선 사진 문장, 발차기 시작 문장(그 문장 '뻥' 위치 비율)
CFG = {1: dict(poke=[9, 10, 11, 12], chung=[17], kick=(18, 0.62)),
       2: dict(poke=[7, 8, 9, 10, 11, 12, 15], chung=[], kick=(17, 0.66)),
       3: dict(poke=[10, 11, 13], chung=[9], kick=(17, 0.66))}[EP]

sc = json.load(open(OUT + "/scenes.json", encoding="utf-8"))["scenes"]
dur = {s["id"]: (lambda w: w.getnframes() / w.getframerate())(wave.open(OUT + "/" + s["audio"])) / 1.43 for s in sc}
# compose.py 와 같은 시간 계산
t, seg = 0.4, {}
for s in sc:
    a = t if s["id"] > 1 else 0.0; t = t + dur[s["id"]] + 0.06; seg[s["id"]] = (a, t)
total = t + 0.6
K1, frac = CFG["kick"]
k0 = seg[K1][0]
kick_at = (max(seg[K1][0], 0.4) - k0) + dur[K1] * frac
# 컷: 이 편에 줄 리얼리티 뷰 후보(편마다 겹치지 않게 나눔, 같은 소스 연속 금지)
rnd = random.Random(EP); pool = [C[i] for i in GOOD[EP - 1::3]] + [C[i] for i in GOOD if i not in GOOD[EP - 1::3]]
used, plan, pk, last = set(), {}, 0, None
def nxt():
    global last
    for j, c in enumerate(pool):
        if j in used or c[0] == last: continue
        used.add(j); last = c[0]
        return (SRC + c[0] + ".mp4", round(c[1] + max(0.2, c[2] / 2 - 1.0), 2))   # 격자로 확인한 가운데 지점 근처
for s in sc:
    i = s["id"]
    if i >= K1:
        plan[i] = [("kick.mp4", round(seg[i][0] - k0, 3), NOMOVE)]; continue
    if i in CFG["poke"]:
        plan[i] = [PK[pk % len(PK)]]; pk += 1
        if dur[i] > 2.6: plan[i].append(nxt())
        continue
    if i in CFG["chung"]:
        plan[i] = [PH("c00y")] + ([nxt()] if dur[i] > 2.6 else []); continue
    plan[i] = [nxt()] + ([nxt()] if dur[i] > 2.4 else [])
with open(OUT + "/_plan.py", "w", encoding="utf-8") as f:
    f.write("# -*- coding: utf-8 -*-\n# FSD15 쇼츠 %d편 — 리얼리티 뷰(롱폼 소스 재활용) + 피카츄 테마 + 발차기 컷아웃\n" % EP)
    f.write("PLAN = %r\n" % plan)
    f.write("MOVES = [(1.0, 1.14, 0.5, 0.5, 0.5, 0.5), (1.14, 1.02, 0.5, 0.5, 0.45, 0.55), (1.05, 1.2, 0.5, 0.5, 0.55, 0.45), (1.2, 1.06, 0.5, 0.5, 0.5, 0.5)]\n")
# 발차기 애니메이션(배경 = 리얼리티 뷰)
bg = C[[97, 85, 140][EP - 1]]
kd = total - k0 + 1.0
subprocess.run([sys.executable, SK + "/kick_rig.py", "~/.claude/skills/V7.0 자동차 숏폼/assets/cutouts/musk.png", "~/.claude/skills/V7.0 자동차 숏폼/assets/cutouts/chung.png", SRC + bg[0] + ".mp4", str(bg[1]),
                OUT + "/kick.mp4", "%.2f" % kd, "--kick", "%.2f" % kick_at], check=True)
print("편", EP, "총 %.1f초, 발차기 %d번 문장부터(%.1f초 지점), 컷 %d개" % (total, K1, k0 + kick_at, sum(len(v) for v in plan.values())))
