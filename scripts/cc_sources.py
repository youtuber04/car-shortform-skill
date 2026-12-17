# -*- coding: utf-8 -*-
"""CC 소스 도구
  유튜브 CC 검색:   python cc_sources.py yt OUT "검색어1" "검색어2" ...   → OUT/_search/cc_list.txt (id|초|채널|제목)
  라이선스 확인:    python cc_sources.py lic OUT id1 id2 ...           → CC 인 것만 OUT/_search/cc_ok.txt
  구간 받기:        python cc_sources.py get OUT id:시작-끝 ...        → OUT/source/<id>.mp4 (CC 재확인 후)
  CC 사진 검색:     python cc_sources.py photo OUT "검색어" ...        → 후보 목록 출력(위키미디어 공용 = 구글 CC 검색 결과의 대부분)
  CC 사진 받기:     python cc_sources.py pget OUT 접두 "File 제목" ... → OUT/photos/<접두>NN.jpg + credits.txt
"""
import json
import os
import subprocess
import sys
import urllib.parse
import urllib.request
import urllib.error
import time

FFD = os.path.expanduser("~/ffmpeg/bin")
CC = "sp=EgIwAQ%253D%253D"            # 유튜브 검색 '크리에이티브 커먼즈' 필터
UA = {"User-Agent": "pangpd-shorts/1.0 (personal video research)"}
BAN_WORDS = ("한국", "korea auto salad")   # 한국 채널은 화면 소스로 쓰지 않는다(자막만 참고)


def yt(out, qs):
    os.makedirs(os.path.join(out, "_search"), exist_ok=True)
    lines = []
    for q in qs:
        url = "https://www.youtube.com/results?search_query=%s&%s" % (urllib.parse.quote(q), CC)
        r = subprocess.run([sys.executable, "-m", "yt_dlp", "--flat-playlist", "--playlist-end", "15", "--print", "%(id)s|%(duration)s|%(channel)s|%(title)s", url],
                           capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=120)
        lines += ["== " + q] + r.stdout.strip().splitlines()
    open(os.path.join(out, "_search", "cc_list.txt"), "w", encoding="utf-8").write("\n".join(lines))
    print("\n".join(lines))


def lic(out, ids):
    ok = []
    for i in ids:
        r = subprocess.run([sys.executable, "-m", "yt_dlp", "--skip-download", "--print", "%(id)s|%(license)s|%(channel)s|%(duration)s", "--", i],
                           capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=120)
        line = r.stdout.strip(); print(line or (i + "|확인 실패"))
        if "Creative Commons" in line:
            ok.append(line)
    os.makedirs(os.path.join(out, "_search"), exist_ok=True)
    open(os.path.join(out, "_search", "cc_ok.txt"), "a", encoding="utf-8").write("\n".join(ok) + "\n")


def get(out, specs):
    os.makedirs(os.path.join(out, "source"), exist_ok=True)
    for sp in specs:
        i, rng = sp.rsplit(":", 1)
        r = subprocess.run([sys.executable, "-m", "yt_dlp", "--skip-download", "--print", "%(license)s", "--", i], capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=120)
        if "Creative Commons" not in r.stdout:
            print(i, "CC 아님 — 받지 않음"); continue
        r = subprocess.run([sys.executable, "-m", "yt_dlp", "-f", "bv*[height<=1080][ext=mp4]/bv*[height<=1080]", "--download-sections", "*" + rng,
                            "--ffmpeg-location", FFD, "-o", os.path.join(out, "source", "%(id)s.%(ext)s"), "--", i], capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=600)
        print(i, "ok" if r.returncode == 0 else "실패")


def wm(params):
    u = "https://commons.wikimedia.org/w/api.php?" + urllib.parse.urlencode(dict(params, action="query", format="json"))
    return json.load(urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=60))


def photo(out, qs):
    for q in qs:
        r = wm(dict(generator="search", gsrsearch=q, gsrnamespace=6, gsrlimit=15, prop="imageinfo", iiprop="size|extmetadata"))
        for p in (r.get("query", {}).get("pages", {}) or {}).values():
            ii = p["imageinfo"][0]; m = ii.get("extmetadata", {})
            print(q, "|", p["title"][5:], "|", ii["width"], "x", ii["height"], "|", m.get("LicenseShortName", {}).get("value"))


def pget(out, prefix, titles):
    os.makedirs(os.path.join(out, "photos"), exist_ok=True)
    r = wm(dict(titles="|".join("File:" + t for t in titles), prop="imageinfo", iiprop="url|extmetadata", iiurlwidth=1800))
    cr = []
    for n, p in enumerate(sorted(r["query"]["pages"].values(), key=lambda p: p["title"])):
        ii = p["imageinfo"][0]; licn = ii["extmetadata"].get("LicenseShortName", {}).get("value", "")
        if not licn.startswith(("CC", "Public domain", "PD")):
            print(p["title"], "라이선스 불명 — 받지 않음", licn); continue
        fn = os.path.join(out, "photos", "%s%02d.jpg" % (prefix, n))
        for k in range(6):                   # 위키미디어 429(요청 많음) → 쉬었다가 다시(2026-11-19)
            try:
                data = urllib.request.urlopen(urllib.request.Request(ii.get("thumburl") or ii["url"], headers=UA), timeout=120).read(); break
            except urllib.error.HTTPError as e:
                if e.code != 429 or k == 5: raise
                time.sleep(15 * (k + 1))
        open(fn, "wb").write(data); time.sleep(3)
        cr.append("%s | %s | %s" % (os.path.basename(fn), p["title"][5:], licn))
    open(os.path.join(out, "photos", "credits.txt"), "a", encoding="utf-8").write("\n".join(cr) + "\n")
    print("\n".join(cr))


if __name__ == "__main__":
    cmd, out, rest = sys.argv[1], sys.argv[2], sys.argv[3:]
    if cmd == "yt":
        yt(out, rest)
    elif cmd == "lic":
        lic(out, rest)
    elif cmd == "get":
        get(out, rest)
    elif cmd == "photo":
        photo(out, rest)
    elif cmd == "pget":
        pget(out, rest[0], rest[1:])
