# -*- coding: utf-8 -*-
"""유럽 FSD 승인 쇼츠 — 화면 계획 + 표결·승인 흐름 카드(코드로 그림) + 끝 머스크 발차기"""
import json, os, subprocess, sys, wave
R = "E:/팡피디_작업/20261215_유럽FSD승인쇼츠"; O = R + "/ep1"; S = R + "/source/"; CN = "E:/팡피디_작업/20261215_중국FSD주행쇼츠/source/"
SK = os.path.expanduser("~/.claude/skills/V7.0 자동차 숏폼/scripts"); CUT = os.path.expanduser("~/.claude/skills/V7.0 자동차 숏폼/assets/cutouts/")
ROAD = (1.42, 1.5, .5, .5, .2, .2); ROAD2 = (1.5, 1.42, .45, .55, .22, .22); CMOV = (1.0, 1.04, .5, .5, .5, .5)
POOL = {"NL": [("eu__GFGhzJwcsp0", 8, 238), ("eu__ScyOWE3Q5NM", 10, 295), ("eu__rnnrxLusrfs", 0, 295)],
        "IT": [("eu__4Zg3jc90JTI", 8, 166), ("eu__KUQ7vbWDvjs", 4, 295), ("eu__NfiImT8qUbs", 0, 295)],
        "DE": [("eu__vFB_UUz1aJs", 6, 145)] + ([("eu__1I17co7T5T8", 5, 295)] if os.path.isfile(S + "eu__1I17co7T5T8.mp4") else []),
        "EU": [("eu__K5mOo9Cx430", 0, 295), ("eu__GFGhzJwcsp0", 8, 238), ("eu__4Zg3jc90JTI", 8, 166), ("eu__vFB_UUz1aJs", 6, 145), ("eu__NfiImT8qUbs", 0, 295),
               ("eu__KUQ7vbWDvjs", 4, 295), ("eu__ScyOWE3Q5NM", 10, 295), ("eu__rnnrxLusrfs", 0, 295)],
        "CN": [("cn__fbKe0ah-H2E", 30, 355), ("cn__PTXnNpBEHDo", 60, 595)]}
taken, rr = {}, {}
def nx(pool, need=4.0):
    L = POOL[pool]; i0 = rr.get(pool, 0)
    for j in range(len(L) * 2):
        f, lo, hi = L[(i0 + j) % len(L)]
        k = len(taken.get(f, []))
        for t in [lo + ((k * 41 + m * 13) % max(1, int(hi - lo - need))) for m in range(40)]:
            if all(abs(t - u) > need + 2 for u in taken.get(f, [])):
                taken.setdefault(f, []).append(t); rr[pool] = (i0 + j + 1) % len(L)
                return ((CN if f.startswith("cn__") else S) + f + ".mp4", float(t), (1.6, 1.68, .5, .5, .1, .1) if f.startswith("cn__") else (ROAD if len(taken) % 2 else ROAD2))
    raise SystemExit("풀 소진 " + pool)

sc = json.load(open(O + "/scenes.json", encoding="utf-8"))["scenes"]
dur = {s["id"]: (lambda w: w.getnframes() / w.getframerate())(wave.open(O + "/" + s["audio"])) / 1.43 for s in sc}
t, seg = 0.4, {}
for s in sc:
    a = t if s["id"] != 1 else 0.0; t = t + dur[s["id"]] + 0.06; seg[s["id"]] = (a, t)
total = t + 0.6
st = lambda i: max(seg[i][0], 0.4)

def card(kind, name, data, first, last):
    js = O + "/%s.json" % name; json.dump(data, open(js, "w", encoding="utf-8"), ensure_ascii=False)
    d = seg[last][1] - seg[first][0] + 1.0
    subprocess.run([sys.executable, SK + ("/info_card.py" if kind == "info" else "/rank_board.py"), js, O + "/%s.mp4" % name, "%.2f" % d], check=True)
    return {i: [("%s.mp4" % name, round(seg[i][0] - seg[first][0], 3), CMOV)] for i in range(first, last + 1)}

P = {}
P[1] = [nx("NL"), nx("IT")]
P.update(card("rank", "card_vote", {"title": "EU 27개국 표결 (12월 15일)", "unit": "개국", "rows": [["찬성 (독일·프랑스 포함)", 15], ["그 외", 12]]}, 2, 4))
P[5] = [("photos/eu00.jpg", 0, (1.0, 1.25, .5, .5, .55, .4))]; P[6] = [nx("EU"), nx("EU")]
b7 = seg[7][0]
P.update(card("info", "card_flow", {"title": "유럽 FSD 승인까지", "rows": [
    ["2026.04", "네덜란드, 첫 임시 승인", 0.0], ["이후", "벨기에·이탈리아 등 12개국 인정", st(9) - b7],
    ["12.15", "EU 표결 15개국 찬성 → 유럽 전체 한 기준", st(10) - b7],
    ["조건", "속도 여유 +50% → +10% (11월 변경)", st(12) - b7]]}, 7, 12))
P[13] = [nx("EU"), nx("EU")]; P[14] = [nx("DE")]
P[15] = [("photos/eu01.jpg", 0, (1.05, 1.3, .45, .55, .5, .45))]; P[16] = [("photos/fl00.jpg", 0, (1.0, 1.2, .5, .5, .5, .5))]
P[17] = [nx("IT")]; P[18] = [nx("CN"), nx("CN")]; P[19] = [nx("CN"), nx("NL")]
P[20] = [("photos/molit00.jpg", 0, (1.0, 1.25, .5, .5, .55, .45))]; P[21] = [nx("CN"), nx("CN")]
P[22] = [("photos/molit00.jpg", 0, (1.3, 1.05, .35, .5, .5, .45))]
# 23~25: 머스크가 정의선 회장을 걷어차는 컷아웃(차는 순간 = '정신 차려야 해' 끝 무렵)
k0 = seg[23][0]; kd = total - k0 + 0.3; bg = nx("EU", kd + 1)
kick_at = seg[24][0] - k0 + (seg[24][1] - seg[24][0]) * 0.7
subprocess.run([sys.executable, SK + "/kick_rig.py", CUT + "musk.png", CUT + "chung.png", bg[0], "%.2f" % bg[1], O + "/kick.mp4", "%.2f" % kd,
                "--kick", "%.2f" % kick_at], check=True)
for i in (23, 24, 25):
    P[i] = [("kick.mp4", round(seg[i][0] - k0, 3), (1, 1, .5, .5, .5, .5))]
open(O + "/_plan.py", "w", encoding="utf-8").write("# -*- coding: utf-8 -*-\nPLAN = %r\nMOVES = [(1.42, 1.5, .5, .5, .2, .2), (1.5, 1.42, .45, .55, .22, .22)]\n" % P)
print("총 %.1f초, 컷 %d개" % (total, sum(len(v) for v in P.values())))
