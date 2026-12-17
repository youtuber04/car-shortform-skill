# -*- coding: utf-8 -*-
import json, wave
O = "E:/팡피디_작업/20261206_11월수입차쇼츠/ep1"; S = "E:/팡피디_작업/20261206_11월수입차쇼츠/source/"
NOM = (1, 1, .5, .5, .5, .5); BMOV = (1.0, 1.06, .5, .5, .5, .5)
v = lambda n, t: (S + n + ".mp4", t)
W = json.load(open("E:/팡피디_작업/20261206_11월수입차쇼츠/_search/wins.json"))   # CLIP 으로 2.5초 내내 차가 보이는 구간
BAN = {"porsche__2yrlNznB2lE": lambda t: t >= 105, "vw__8JedJtddDmo": lambda t: t >= 40, "volvo__Tf0NjVJsSUA": lambda t: t >= 118, "byd__4tBKx6YRRUo": lambda t: t >= 20}
def L(*names):
    out = []
    for n in names:
        for sc, t in W.get(n, []):
            if not BAN.get(n, lambda t: False)(t): out.append((S + n + ".mp4", t + 0.2))
    return out
TES = L("tesla___OiEwIUQzDk"); BMW = L("bmw__jQ8bMksKI84"); BENZ = L("benz__HJuStxoaDf8", "benz__r1PgA_2EKLU")   # tesla__iPJDW5EaIzE 는 영어 문구가 계속 떠서 뺌
VOLVO = L("volvo__Tf0NjVJsSUA"); LEX = L("lexus__NIgyjMES03g", "lexus__qvkh3wOrBI8"); BYD = L("byd__4tBKx6YRRUo")
POR = L("porsche__2yrlNznB2lE"); TOY = L("toyota__Jf962UtGDRQ"); VW = L("vw__8JedJtddDmo"); MINI = L("mini__3LGMVCBk04I")
it = {}
def nx(L):
    k = id(L); i = it.get(k, 0); it[k] = i + 1; return L[i % len(L)]
sc = json.load(open(O + "/scenes.json", encoding="utf-8"))["scenes"]
dur = {s["id"]: (lambda w: w.getnframes() / w.getframerate())(wave.open(O + "/" + s["audio"])) / 1.43 for s in sc}
t, seg = 0.4, {}
for s in sc:
    a = t if s["id"] != sc[0]["id"] else 0.0; t = t + dur[s["id"]] + 0.06; seg[s["id"]] = (a, t)
B = lambda sid, base: ("board_%s.mp4" % ("brand" if base in (1, 4) else "model"), round(seg[sid][0] - seg[base][0], 3) if base != 4 else 6.0, BMOV)
P = {1: [("board_brand.mp4", 0.0, BMOV)], 2: [nx(TES), nx(TES)], 3: [nx(BMW), nx(BENZ)], 4: [("board_brand.mp4", 6.0, BMOV), nx(TES)],
     5: [nx(VOLVO), nx(LEX)], 6: [nx(LEX), nx(VOLVO)], 7: [nx(BYD), nx(BYD)], 8: [nx(POR), nx(TOY), nx(VW), nx(MINI)], 21: [nx(BYD), nx(BYD)],
     9: [nx(TES)], 10: [("board_model.mp4", 0.0, BMOV)], 11: [("board_model.mp4", round(seg[11][0] - seg[10][0], 3), BMOV)], 12: [("board_model.mp4", round(seg[12][0] - seg[10][0], 3), BMOV)],
     13: [nx(TES), nx(TES)], 14: [nx(TES), nx(TES)], 22: [nx(TES), nx(BYD)], 15: [nx(BMW), nx(BENZ)], 16: [nx(TES), nx(TES)], 17: [nx(TES)],
     18: [nx(TES), nx(TES)], 19: [nx(TES), nx(TES)], 20: [nx(TES)]}
open(O + "/_plan.py", "w", encoding="utf-8").write("# -*- coding: utf-8 -*-\nPLAN = %r\nMOVES = [(1.0, 1.14, 0.5, 0.5, 0.5, 0.5), (1.14, 1.02, 0.5, 0.5, 0.45, 0.55), (1.05, 1.2, 0.5, 0.5, 0.55, 0.45)]\n" % P)
print("총 %.1f초" % (t + 0.6))
