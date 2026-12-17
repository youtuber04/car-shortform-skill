# -*- coding: utf-8 -*-
"""중국 FSD 주행리뷰 쇼츠 — 편마다 화면 계획(_plan.py) + 끝 '멘붕/꽈당' 리그.  python _plan_all.py 3  (편 번호)
소스 구간은 시각 격자로 눈 확인한 것만(자막·워터마크·얼굴·스티커 구간 제외). 실내 POV 는 ROAD 확대로 아래 자막·위 모서리 워터마크를 밀어낸다."""
import json, os, subprocess, sys, wave
R = "E:/팡피디_작업/20261215_중국FSD주행쇼츠"; S = R + "/source/"
SK = os.path.expanduser("~/.claude/skills/V7.0 자동차 숏폼/scripts")
EP = int(sys.argv[1]); O = "%s/ep%d" % (R, EP)
ROAD = (1.42, 1.5, .5, .5, .18, .18); ROAD2 = (1.5, 1.42, .45, .55, .2, .2)   # 저화질(480·720p)·보닛 시점용
# 2026-12-17: 1080p 실내 영상은 가운데 띠(앞유리 도로+화면 윗부분)만 — 위 백미러(얼굴·스티커)와 아래 자막을 함께 밀어냄
BAND = (1.7, 1.78, .5, .5, .45, .45); BAND2 = (1.78, 1.7, .45, .55, .45, .45)
LOW = (1.7, 1.78, .5, .5, .6, .6)       # 백미러 얼굴 스티커(OwFh)
RIGHT = (1.75, 1.85, .8, .8, .45, .45)  # 왼쪽 운전자·백미러 얼굴(VhrV·tl3l)
WM = (1.7, 1.78, .4, .4, .45, .45)       # 오른쪽 위 @yourchinaguy 워터마크(xn8x·1mMK)
QW = (1.32, 1.4, .5, .5, .15, .15)       # 아래 중국어 자막·블랙박스 VIN 글자(qw0_)
TOP = (1.42, 1.5, .5, .5, .02, .02)      # 가운데 큰 화면 위 도로만(e8h9)
MIR = (1.7, 1.78, .5, .5, .6, .6)        # 백미러에 진행자 얼굴(d7PQ·wWcq)
MID = BAND
FB = (1.7, 1.78, .5, .5, .25, .25)       # 아래 노란 영어 자막이 높은 영상(fbKe)
AD = (1.0, 1.08, .5, .5, .5, .5)       # BYD 공식 광고(글자 없는 구간만)
# 2026-12-17 제외: d7PQ(#1 Roadworks 제목·백미러 진행자 얼굴·초록 아이콘), wWcq(영어 자막)
# 제외: VhrV(백미러에 운전자 얼굴), Oc6c(구름 스티커+가운데 @워터마크), -F3dd(HIGHLIGHTS 목차·스티커)
NOM = (1, 1.06, .5, .5, .5, .5); SUB = (1.22, 1.3, .5, .5, .3, .3)
c = lambda n: "cn__" + n
P_ = {   # 풀: [(파일, [(시작, 끝)], 움직임)]
 "URB": [(c("OwFhwO0pR_U"), [(9, 595)], LOW), (c("kV6YFwB37uc"), [(8, 550)], BAND), (c("fbKe0ah-H2E"), [(28, 357)], FB),
         (c("jYnzNNnx2F4"), [(9, 595)], BAND2), (c("PTXnNpBEHDo"), [(46, 595)], BAND), (c("tl3l9FY887g"), [(30, 420)], RIGHT)],
 "RUSH": [(c("PTXnNpBEHDo"), [(46, 595)], BAND), (c("jYnzNNnx2F4"), [(9, 595)], BAND2), (c("OwFhwO0pR_U"), [(9, 595)], LOW),
          (c("bEokPBpk9H0"), [(9, 595)], BAND2), (c("1AL9TEOet1c"), [(11, 350)], ROAD), (c("kV6YFwB37uc"), [(8, 550)], BAND)],
 "NIGHT": [(c("uPHpC4VURhs"), [(9, 590)], BAND2), (c("1mMKsMJ42Cs"), [(0, 117)], WM)],
 "ALLEY": [(c("RCGLVFo5UKw"), [(37, 440)], ROAD), (c("1AL9TEOet1c"), [(88, 350)], ROAD), (c("1mMKsMJ42Cs"), [(0, 117)], WM),
           (c("vkz6BwJaIUw"), [(0, 62)], ROAD)],
 "MOUNT": [(c("e8h9n65dmmc"), [(14, 355), (415, 595)], TOP), (c("23dQCgaXA98"), [(10, 190), (207, 245)], ROAD), (c("66soA0lu-tg"), [(18, 300), (307, 345)], ROAD2),
           (c("vkz6BwJaIUw"), [(0, 62)], ROAD2)],
 "RAIN": [(c("xn8xzoOqSRY"), [(9, 590)], WM), (c("bEokPBpk9H0"), [(9, 595)], BAND2)],
 "INTER": [(c("OwFhwO0pR_U"), [(9, 595)], LOW), (c("qw0_o8_zFzo"), [(0, 11), (37, 92)], QW), (c("fbKe0ah-H2E"), [(28, 357)], FB),
           (c("1AL9TEOet1c"), [(11, 350)], ROAD), (c("kV6YFwB37uc"), [(8, 550)], BAND)],
 "HWY": [(c("3YSwIw29vUY"), [(10, 35), (50, 280)], BAND)],
 "WRONG": [(c("uPHpC4VURhs"), [(9, 590)], BAND)],
 "CURB": [(c("27_tnWZYhWM"), [(29.5, 35.5)], NOM)],
 "BYD": [("byd__50PU-cQx7j0", [(11, 16)], AD), ("byd__jyX9ZASVap4", [(17.5, 21.5), (39.5, 43.5), (45.5, 49.5), (67.5, 73.5)], AD), ("byd__SwaGrlMfOLg", [(25.5, 31.5), (34, 41.5), (47.5, 53.5)], AD)],
 "RIVAL": [(c("qw0_o8_zFzo"), [(37, 92)], QW), ("byd__50PU-cQx7j0", [(11, 16)], AD), ("byd__SwaGrlMfOLg", [(25.5, 31.5), (34, 41.5), (47.5, 53.5)], AD), ("byd__jyX9ZASVap4", [(17.5, 21.5), (39.5, 43.5), (45.5, 49.5), (67.5, 73.5)], AD)],
 "HY": [("hy__dXm7ut8HUpA", [(83, 125)], SUB), ("hy__jhLst9XthZo", [(1, 24), (36, 47), (59, 70), (84, 93)], NOM), ("hy__kGeBg42C5rM", [(1, 30), (86, 112)], SUB)],
}
DEF = {1: ["URB", "NIGHT"], 2: ["RUSH"], 3: ["ALLEY"], 4: ["MOUNT"], 5: ["RAIN"], 6: ["INTER"], 7: ["URB", "NIGHT"], 8: ["RIVAL", "URB"], 9: ["NIGHT", "HWY"],
       10: ["URB", "ALLEY", "MOUNT", "RAIN", "NIGHT", "HWY"]}[EP]
RULES = [(("BYD", "신의 눈"), "BYD"), (("화웨이", "샤오펑", "리오토", "중국 업체", "중국 시스템", "중국 쪽"), "RIVAL"), (("연석",), "CURB"),
         (("길을 잘못", "돌아 나오", "길 잘못"), "WRONG"), (("산길", "절벽", "커브", "화잉산", "협곡", "터널", "고갯길", "지리산"), "MOUNT"),
         (("폭우", "장마", "비 오는", "비까지", "비가", "와이퍼", "물보라", "물 고인", "우산"), "RAIN"), (("밤", "야근", "베이징", "어두운"), "NIGHT"),
         (("골목", "보행자", "오토바이"), "ALLEY"), (("고속도로", "추월"), "HWY"), (("교차로", "좌회전"), "INTER"), (("현대",), "HY")]
MOLIT_KEYS = ("국토부", "특례", "보완", "서류", "200쪽")

# 사용 기록(편끼리도 같은 구간 겹치지 않게)
UP = R + "/_used.json"; USED = json.load(open(UP)) if os.path.isfile(UP) else {}
USED = {k: v for k, v in USED.items() if not k.startswith("ep%d:" % EP)}
taken = {}
for k, v in USED.items():
    for f, t in v: taken.setdefault(f, []).append(t)
rr = {}
def pick(pool, need):
    srcs = P_[pool]; i0 = rr.get(pool, 0)
    for j in range(len(srcs) * 3):
        f, ranges, mv = srcs[(i0 + j) % len(srcs)]
        cands = []
        for lo, hi in ranges:
            t = lo
            while t + need <= hi:
                if all(abs(t - u) > need + 1.5 for u in taken.get(f, [])): cands.append(t)
                t += 1.0
        if cands:
            # 앞부분만 쓰지 않게: 이미 쓴 수에 따라 고르게 퍼진 지점
            k = len(taken.get(f, [])); t = cands[(k * 37) % len(cands)]
            taken.setdefault(f, []).append(t); rr[pool] = (i0 + j + 1) % len(srcs)
            mine.append([f, t])
            return (S + f + ".mp4", round(t, 2), mv)
    if pool != "URB":                       # 이 풀을 다 썼으면 도심 주행으로 대신(10편 연석 사고)
        return pick("URB", need)
    raise SystemExit("풀 소진: " + pool)

sc = json.load(open(O + "/scenes.json", encoding="utf-8"))["scenes"]
dur = {s["id"]: (lambda w: w.getnframes() / w.getframerate())(wave.open(O + "/" + s["audio"])) / 1.43 for s in sc}
t, seg = 0.4, {}
for s in sc:
    a = t if s["id"] != 1 else 0.0; t = t + dur[s["id"]] + 0.06; seg[s["id"]] = (a, t)
total = t + 0.6
mine = []; P = {}; di = 0; molit_n = 0
end0 = sc[-4]["id"]          # 엔딩 4문장: 중국도… / 한국만 국토부가… / 2년 뒤… / 시팔!
for s in sc:
    i, txt = s["id"], s["narration"]
    if i >= end0: continue
    d = seg[i][1] - seg[i][0]; n = 2 if d > 2.9 else 1; need = d / n + 0.6
    if any(k in txt for k in MOLIT_KEYS) and molit_n < 2:
        mv = [(1.0, 1.25, .5, .5, .55, .45), (1.3, 1.05, .35, .5, .5, .45)][molit_n]; molit_n += 1
        P[i] = [("photos/molit00.jpg", 0, mv)]; continue
    pool = next((p for keys, p in RULES if any(k in txt for k in keys)), None)
    if pool is None:
        pool = DEF[di % len(DEF)]; di += 1
    P[i] = [pick(pool, need) for _ in range(n)]
# 엔딩: '중국도 풀렸는데' = 중국 주행, '국토부가 현대차 보호' = 국토부 사진, '2년 뒤…시팔!' = 정의선 회장 멘붕/꽈당
P[end0] = [pick(DEF[0], seg[end0][1] - seg[end0][0] + 0.6)]
P[end0 + 1] = [("photos/molit00.jpg", 0, (1.05, 1.3, .5, .5, .5, .4))]
e0 = seg[end0 + 2][0]; ed = total - e0 + 0.3
bg = pick("NIGHT" if EP % 2 else "URB", ed + 1)
mode = "headgrab" if EP % 2 else "faint"
at = seg[end0 + 3][0] - e0 + 0.15
subprocess.run([sys.executable, SK + "/ending_rig.py", mode, os.path.expanduser("~/.claude/skills/V7.0 자동차 숏폼/assets/cutouts/chung.png"),
                bg[0], "%.2f" % bg[1], O + "/end_x.mp4", "%.2f" % ed, "--at", "%.2f" % at], check=True)
P[end0 + 2] = [("end_x.mp4", 0.0, (1, 1, .5, .5, .5, .5))]
P[end0 + 3] = [("end_x.mp4", round(seg[end0 + 3][0] - e0, 3), (1, 1, .5, .5, .5, .5))]
USED.update({"ep%d:%d" % (EP, k): [v] for k, v in enumerate(mine)})
json.dump(USED, open(UP, "w"))
open(O + "/_plan.py", "w", encoding="utf-8").write("# -*- coding: utf-8 -*-\nPLAN = %r\nMOVES = [(1.42, 1.5, .5, .5, .18, .18), (1.5, 1.42, .45, .55, .2, .2)]\n" % P)
print("ep%d 총 %.1f초, 컷 %d개, 엔딩 %s" % (EP, total, sum(len(v) for v in P.values()), mode))
