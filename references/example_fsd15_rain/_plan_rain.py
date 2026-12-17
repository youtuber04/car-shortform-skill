# -*- coding: utf-8 -*-
"""FSD15 비·악천후 쇼츠 화면 계획 + 엔딩 애니메이션 — python _plan_rain.py <편>"""
import json, os, subprocess, sys, wave
EP = int(sys.argv[1]); R = "E:/팡피디_작업/20261126_FSD15비쇼츠"; OUT = "%s/ep%d" % (R, EP)
S = R + "/source/"; OLD = "E:/팡피디_작업/20261122_FSDv15/source/"
SK = os.path.expanduser("~/.claude/skills/V7.0 자동차 숏폼/scripts")
SUB = (1.22, 1.3, .5, .5, .3, .3)        # 원본 아래 영어 자막을 확대로 밀어냄(Econ Everywhere)
SUB2 = (1.45, 1.55, .5, .5, .15, .15)    # Electrickaos: 자막이 더 위에 있어 더 크게
WIDE = (1.12, 1.22, .5, .5, .6, .6)      # 넓은 실내 화면: 화면·앞유리 쪽
NOM = (1, 1, .5, .5, .5, .5)
EY = [(S + "rain__eYW52ShTJys.mp4", t, SUB) for t in (41, 46, 51, 56, 61, 76, 81, 86, 91, 96, 101, 106, 111, 116, 121, 126, 131, 136, 151, 161, 166, 171, 176, 196, 216, 221, 226, 236, 291)]
MW_RAIN = [(S + "rain__mSWy2oenyRs.mp4", t, SUB2) for t in (46.5, 48.5, 50.5, 52.5, 54.5, 55.5)]
MW_FOG = [(S + "rain__mSWy2oenyRs.mp4", t, SUB2) for t in (8.5, 10.5, 18.5, 32.5, 34.5, 36.5, 38.5, 40.5, 42.5)]
MW_FOGRV = [(S + "rain__mSWy2oenyRs.mp4", t, SUB2) for t in (20.5, 22.5, 24.5, 26.5, 28.5, 30.5, 44.5, 76.5, 78.5, 80.5)]
MW_SNOW = [(S + "rain__mSWy2oenyRs.mp4", t, SUB2) for t in (58.5, 60.5)]
GG = [(S + "rain__9GGbLQhwcK4.mp4", t, NOM) for t in (21, 41, 61, 81, 101, 121, 161, 181, 201, 221, 241, 261, 281, 321, 341, 401, 481, 561, 601)]
LV = [(S + "rainlive__m14400.mp4", t, WIDE) for t in (17, 32, 47, 62, 77, 92, 167, 182, 197, 212, 227)] +      [(S + "rainlive__m1800.mp4", t, WIDE) for t in (32, 62, 77, 92, 107, 137, 152, 167, 182, 227)] +      [(S + "rainlive__m21600.mp4", t, WIDE) for t in (2, 17, 32, 62, 77, 92, 107, 122)]      # m14400 = 와이퍼 도는 빗길, m1800·m21600 = 젖은 길(격자 확인)
LVN = [(S + "rainlive__m36000.mp4", t, WIDE) for t in (32, 47, 62, 77, 92, 107, 122, 137, 167, 182, 197, 212)]   # 밤
KIM = [(OLD + "fsd15__ur6qSANo_M4.mp4", t, NOM) for t in (241, 251, 261, 321, 331)]
POKE = OLD + "hyundai_poke__kjwbLKMdcng.mp4"
PK = [(POKE, t, ((1.0, 1.4, .5, .5, .5, .5) if j % 2 == 0 else (1.4, 1.0, .5, .5, .5, .5))) for j, t in enumerate((19.0, 22.5, 27.5, 12.5, 7.5, 31.0, 1.0, 24.0, 33.0, 15.5))]   # 멈춘 화면이라 확대를 크게(정지 판정 방지)
CH = ("photos/c00y.jpg", 0, (1.0, 1.35, .5, .5, .25, .35))
HQ = ("photos/hq00.jpg", 0, (1.0, 1.4, .45, .7, .3, .25))
POOL = {1: MW_RAIN + EY[:12] + LVN[:6] + KIM, 2: MW_FOG + GG + MW_FOGRV, 3: LV + LVN[:4], 4: EY, 5: MW_FOG[:4] + MW_FOGRV[:4] + MW_RAIN + MW_SNOW + GG[:6] + LV[:6]}[EP]
# 엔딩: (시작 문장에 들어 있는 말, 종류, 그 문장 안 동작 순간 비율)
END = {1: [("머리 싸매", "headgrab", 0.5)], 2: [("꽈당", "faint", 0.75)], 3: [("와르르", "hq", 0.7)],
       4: [("뻥 차", "kick", 0.6)], 5: [("머리 감싸", "headgrab", 0.5), ("본사도", "hq", 0.4)]}[EP]

sc = json.load(open(OUT + "/scenes.json", encoding="utf-8"))["scenes"]
dur = {s["id"]: (lambda w: w.getnframes() / w.getframerate())(wave.open(OUT + "/" + s["audio"])) / 1.43 for s in sc}
t, seg = 0.4, {}
for s in sc:
    a = t if s["id"] > 1 else 0.0; t = t + dur[s["id"]] + 0.06; seg[s["id"]] = (a, t)
total = t + 0.6
starts = []
for key, kind, frac in END:
    sid = next(s["id"] for s in sc if key in s["narration"])
    starts.append((sid, kind, frac))
ends = [x[0] for x in starts[1:]] + [sc[-1]["id"] + 1]
plan, used, last = {}, set(), None


def nxt():
    global last
    for j, c in enumerate(POOL):
        if j in used or (c[0] == last and len(POOL) > 12 and False):
            continue
        used.add(j); last = c[0]; return c
    used.clear(); return nxt()


anim_lines = {}
for (sid, kind, frac), e in zip(starts, ends):
    for i in range(sid, e):
        anim_lines[i] = (sid, kind, frac)
pk = 0
for s in sc:
    i, n = s["id"], s["narration"]
    if i in anim_lines:
        sid, kind, frac = anim_lines[i]
        plan[i] = [("end_%s.mp4" % kind, round(seg[i][0] - seg[sid][0], 3), NOM)]; continue
    if any(k in n for k in ("피카츄", "2만 9,900원", "옵션", "캐릭터", "테마")):
        plan[i] = [PK[pk % len(PK)]]; pk += 1
        if dur[i] > 2.6: plan[i].append(nxt())
        continue
    if "정의선" in n or "현대 연구소" in n:
        plan[i] = [CH]; continue
    if "현대 본사" in n:
        plan[i] = [HQ]; continue
    plan[i] = [nxt()] + ([nxt()] if dur[i] > 2.5 else [])
with open(OUT + "/_plan.py", "w", encoding="utf-8") as f:
    f.write("# -*- coding: utf-8 -*-\n# FSD15 비·악천후 쇼츠 %d편\nPLAN = %r\n" % (EP, plan))
    f.write("MOVES = [(1.0, 1.14, 0.5, 0.5, 0.5, 0.5), (1.14, 1.02, 0.5, 0.5, 0.45, 0.55), (1.05, 1.2, 0.5, 0.5, 0.55, 0.45), (1.2, 1.06, 0.5, 0.5, 0.5, 0.5)]\n")
BG = {1: LVN[8], 2: GG[10], 3: LV[3], 4: EY[20], 5: LVN[3]}[EP]
for (sid, kind, frac), e in zip(starts, ends):
    k0 = seg[sid][0]; d = (seg[e][0] if e in seg else total) - k0 + 1.0
    at = (max(k0, 0.4) - k0) + dur[sid] * frac
    dst = OUT + "/end_%s.mp4" % kind
    if kind == "kick":
        cmd = [sys.executable, SK + "/kick_rig.py", "~/.claude/skills/V7.0 자동차 숏폼/assets/cutouts/musk.png", "~/.claude/skills/V7.0 자동차 숏폼/assets/cutouts/chung.png", BG[0], str(BG[1]), dst, "%.2f" % d, "--kick", "%.2f" % at]
    elif kind == "hq":
        cmd = [sys.executable, SK + "/ending_rig.py", "hq", OUT + "/photos/hq00.jpg", "0", "0", dst, "%.2f" % d, "--at", "%.2f" % at]
    else:
        cmd = [sys.executable, SK + "/ending_rig.py", kind, "~/.claude/skills/V7.0 자동차 숏폼/assets/cutouts/chung.png", BG[0], str(BG[1]), dst, "%.2f" % d, "--at", "%.2f" % at]
    subprocess.run(cmd, check=True)
print("편", EP, "총 %.1f초, 엔딩 %s, 컷 %d개" % (total, [x[1] for x in starts], sum(len(v) for v in plan.values())))
