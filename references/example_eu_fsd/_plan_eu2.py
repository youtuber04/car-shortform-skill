# -*- coding: utf-8 -*-
"""유럽 FSD 승인 쇼츠 2편(바꾼 3가지) — 화면 계획 + 표결·승인 흐름 카드(코드로 그림) + 끝 머스크 발차기"""
import json, os, subprocess, sys, wave
R = "E:/팡피디_작업/20261215_유럽FSD승인쇼츠"; O = R + "/ep2"; S = R + "/source/"; CN = "E:/팡피디_작업/20261215_중국FSD주행쇼츠/source/"
SK = os.path.expanduser("~/.claude/skills/V7.0 자동차 숏폼/scripts"); CUT = os.path.expanduser("~/.claude/skills/V7.0 자동차 숏폼/assets/cutouts/")
ROAD = (1.42, 1.5, .5, .5, .2, .2); ROAD2 = (1.5, 1.42, .45, .55, .22, .22); CMOV = (1.0, 1.04, .5, .5, .5, .5)
taken, rr = {}, {}
POOL = {"NL": [("eu__GFGhzJwcsp0", 8, 238), ("eu__ScyOWE3Q5NM", 10, 295), ("eu__rnnrxLusrfs", 0, 295)],
        "IT": [("eu__4Zg3jc90JTI", 8, 166), ("eu__KUQ7vbWDvjs", 4, 295), ("eu__NfiImT8qUbs", 0, 295)],
        "DE": [("eu__vFB_UUz1aJs", 6, 145)] + ([("eu__1I17co7T5T8", 5, 295)] if os.path.isfile(S + "eu__1I17co7T5T8.mp4") else []),
        "EU": [("eu__K5mOo9Cx430", 0, 295), ("eu__GFGhzJwcsp0", 8, 238), ("eu__4Zg3jc90JTI", 8, 166), ("eu__vFB_UUz1aJs", 6, 145), ("eu__NfiImT8qUbs", 0, 295),
               ("eu__KUQ7vbWDvjs", 4, 295), ("eu__ScyOWE3Q5NM", 10, 295), ("eu__rnnrxLusrfs", 0, 295)],
        "CN": [("cn__fbKe0ah-H2E", 30, 355), ("cn__PTXnNpBEHDo", 60, 595)]}
# 1편이 쓴 구간은 피한다
import ast
for k, v in ast.literal_eval(open(R + "/ep1/_plan.py", encoding="utf-8").read().split("PLAN = ")[1].split("\nMOVES")[0]).items():
    for x in v:
        f = os.path.basename(x[0])[:-4]
        if f.startswith(("eu__", "cn__")): taken.setdefault(f, []).append(x[1])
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
P[1] = [nx("EU"), nx("NL")]; P[2] = [("photos/eu00.jpg", 0, (1.25, 1.0, .5, .5, .4, .55))]
b3 = seg[3][0]
C1 = card("info", "card_change", {"title": "유럽 승인 위해 바꾼 3가지", "rows": [
    ["① 이름", "FSD → 테슬라 어시스티드 드라이빙", st(4) - b3], ["② 속도", "여유 +50% → +10%, 시동마다 0%", st(7) - b3],
    ["③ 감독", "운전자가 계속 지켜보는 레벨 2", st(11) - b3]]}, 3, 11)
for i in (3, 4, 7, 8, 11): P[i] = C1[i]
P[5] = [nx("NL"), nx("IT")]; P[6] = [nx("EU")]; P[9] = [nx("EU")]; P[10] = [nx("DE"), nx("DE")]
P[12] = [nx("EU"), nx("IT")]; P[13] = [("photos/fl00.jpg", 0, (1.25, 1.02, .5, .5, .5, .5))]; P[14] = [("photos/eu01.jpg", 0, (1.0, 1.25, .55, .45, .5, .5))]
b15 = seg[15][0]
C2 = card("info", "card_vote2", {"title": "12월 15일 EU 표결", "rows": [
    ["가결 조건", "15개국 + 인구 65% 이상 찬성", 0.0], ["결과", "딱 15개국 찬성 (독일·프랑스 포함)", st(16) - b15],
    ["반대 목소리", "스웨덴: 속도 기능 문제 제기", st(17) - b15], ["다음", "EU 집행위 시행 결정 → 유럽 전역 배포", st(20) - b15]]}, 15, 20)
for i in (15, 16, 17, 20): P[i] = C2[i]
P[18] = [nx("NL"), nx("EU")]; P[19] = [nx("NL"), nx("NL")]; P[21] = [nx("EU"), nx("IT")]; P[22] = [nx("EU"), nx("DE")]
P[23] = [nx("CN")]; P[24] = [("photos/molit00.jpg", 0, (1.0, 1.25, .5, .5, .55, .45))]; P[25] = [nx("CN"), nx("CN")]
P[26] = [("photos/molit00.jpg", 0, (1.3, 1.05, .35, .5, .5, .45))]
# 27~28: 정의선 회장 '멘붕'
e0 = seg[27][0]; ed = total - e0 + 0.3; bg = nx("EU", ed + 1)
subprocess.run([sys.executable, SK + "/ending_rig.py", "headgrab", CUT + "chung.png", bg[0], "%.2f" % bg[1], O + "/end_x.mp4", "%.2f" % ed, "--at", "%.2f" % min(1.2, ed * 0.3)], check=True)
P[27] = [("end_x.mp4", 0.0, (1, 1, .5, .5, .5, .5))]; P[28] = [("end_x.mp4", round(seg[28][0] - e0, 3), (1, 1, .5, .5, .5, .5))]
open(O + "/_plan.py", "w", encoding="utf-8").write("# -*- coding: utf-8 -*-\nPLAN = %r\nMOVES = [(1.42, 1.5, .5, .5, .2, .2), (1.5, 1.42, .45, .55, .22, .22)]\n" % P)
print("총 %.1f초, 컷 %d개" % (total, sum(len(v) for v in P.values())))
