---
name: V7.0 자동차 숏폼
description: 팡피디 V7.0 자동차 숏폼 — 자동차 이슈를 1분 안팎 9:16 쇼츠로 만들어 팡드라이브에 일부공개로 올리는 최신 쇼폼 스킬. 기준 영상 「운전석 빈 테슬라가 손님을 태운다 / 로보택시, 어디까지 왔나」(youtu.be/k3mL5DU2D5c)와 화면·배경음악·효과음이 똑같다 — 검은 화면 맨 위 주제 2줄(흰/노랑) 고정, 가운데 1080x1080 실사가 2초 안팎으로 빠르게 바뀜, 흰 자막+검은 테두리, 반말 이슈 대본, 목소리 내 컴퓨터 VoxCPM2(Charon 복제) 1.43배, 0초 띠링 + 컷마다 톡·딱·퐁 효과음, 배경음악 Joyful Serenity 28%, 컷 깜빡임·정지 0 관문. 「팡피디-V1.0-이슈쇼츠-CC소스」를 복사해 효과음·글꼴을 스킬 안에 넣은 독립본(원본 수정 금지). "V7.0 자동차 숏폼", "자동차 쇼츠", "차량 쇼폼", "1분 영상", "/V7.0 자동차 숏폼" 요청에 쓴다. 사용자에게 보이는 글은 한국어만.
argument-hint: "<주제> <타겟·참고 링크(선택)>"
user-invocable: true
---

> **유튜브 다운로드 = 파이어폭스 방식 (사용자 지시 2026-11-27, 이 PC 전체 적용)**: "Sign in to confirm you're not a bot" 은 크롬 쿠키(암호화라 못 읽음) 대신 파이어폭스 로그인으로 푼다. 전역 설정 `%USERPROFILE%\yt-dlp.conf`(--cookies-from-browser firefox · --sleep-requests 1 · --js-runtimes node, 한글 금지)와 WAL 반영 플러그인 `%USERPROFILE%\.yt-dlp\plugins\donbolja_firefox` 가 모든 yt-dlp 에 자동 적용되니 스크립트에 크롬 쿠키 옵션·--ignore-config 를 넣지 않는다. 다시 막히면: 'Sign in…' → 파이어폭스에서 **유튜브 화면의 [로그인]까지** 다시(구글 로그인만 하면 LOGIN_INFO 쿠키가 없어 계속 막힘), 'Requested format is not available' → `python -m pip install -U --user "yt-dlp[default]"`, 'HTTP 429' → 몇 시간 뒤. 이 PC 는 `py` 가 yt-dlp 없는 파이썬이라 `python -m` 을 쓴다.

# ★★ V7.0 자동차 숏폼 확정 사항 (2026-11-22, 아래 원본 내용보다 우선)

> 기준 영상: https://youtube.com/shorts/k3mL5DU2D5c (41.8초) — 사용자 지시 "이 스타일과 영상, 배경음악, 효과음 똑같이 만들어야 돼".
> `SK` = `~/.claude/skills/V7.0 자동차 숏폼`, `V7L` = `~/.claude/skills/V7.0 자동차 롱폼`(TTS·목소리 검사·업로드 스크립트를 빌려 씀, 수정 금지).

## 1. 화면·소리 = 기준 영상 그대로
- 1080x1920 검정, 맨 위 주제 2줄(1줄 흰색·2줄 노랑) 영상 내내 고정, 가운데 1080x1080 실사(확대·이동), 그 아래 흰 자막+검은 테두리 → `scripts/compose.py`(값 바꾸지 않는다).
- 효과음: 0초 `assets/sfx/channel/start_ding.wav` 띠링 + 컷 전환마다 evan·lizy 톡·딱·클릭·퐁·찰칵 돌아가며(슉 계열 금지), 상황음은 편마다 scenes.json `"ctx"`. 배경음악 `assets/bgm/joyful_serenity.wav` 목소리 대비 28%, 목소리 1.2배 → `scripts/audio.py`.
- 효과음(`assets/sfx`, V4.8 쿠팡 스킬 복사본)·글꼴(`assets/fonts_pretendard`)은 스킬 안에 들어 있다.

## 2. 목소리 = 내 컴퓨터 VoxCPM2 (사용자 지시 2026-11-23 "목소리 voxcpm2 로 전체 다시 만들어서 적용해" — 예전 kie 지시를 대체)
- `C:/Users/USER/VoxCPM/.venv/Scripts/python.exe -X utf8 "V7L/scripts/vox/vox_tts.py" "OUT"` — 채널 남자 목소리(Charon) 복제 `V7L/assets/voice_ref/ref_charon.wav`, 숫자·영문은 `kn.py` 가 한글 읽기로 바꿈. 편마다 추가 읽기는 `OUT/_kn_extra.json`(= scenes.json "pronounce" 그대로 복사, 예: FSD 15→에프에스디 십오, GTA6→지티에이 식스, 2만 9,900원→이만 구천구백 원).
- VoxCPM 은 2026-11-23 `C:/Users/USER/VoxCPM` 으로 옮겨졌다(옛 `자동영상 만들기 스크립트 투 모션/VoxCPM-main` 은 비어 있음 — 스킬 안 `scripts/vox_tts.py` 는 그 옛 경로라 서버가 안 켜진다).
- 그래픽카드가 8GB 라 **다른 세션이 VoxCPM 을 돌리고 있으면 끝날 때까지 기다렸다가** 돌린다(`references/example_fsd15` 의 대기 스크립트처럼 vox_tts.py 프로세스 확인).
- 재생은 compose·audio 가 1.43배. kie 는 사용자가 그 편에서 따로 지정할 때만.

## 3. 소스
- 기본: 유튜브 크리에이티브 커먼즈 필터 영상·위키미디어 CC 사진(원본 규칙). 한국 채널·AI 렌더 채널·진행자 얼굴 금지.
- **사용자가 다른 세션에서 받아 둔 소스를 쓰라고 하면 그 폴더 소스를 재활용**(복사·정션, 원본 폴더는 건드리지 않음).
- **문장 속 기능 = 화면 속 기능**: 신기능 이야기(예: FSD v15 리얼리티 뷰)는 모든 컷을 그 새 화면이 보이는 구간으로(옛 화면 금지). 컷마다 `_grid.py` 격자로 눈 확인.
- 실존 인물 풍자 장면(예: 머스크·정의선)은 CC 실사진(위키미디어 공용)을 오려 만든 **종이 인형(컷아웃) 애니메이션**으로 — 사진처럼 진짜 같은 합성 금지, 누가 봐도 풍자 그림. 사실 단정은 피하고 '내 생각엔'·농담 톤.

## 4. 대본·길이
- 1분 안팎(문장 17~19개, 공백 제외 약 470자, 1.43배). 반말 이슈 톤, 끝은 사용자가 준 마무리 멘트가 있으면 그대로(없으면 "좋아요 누르고 가").
- 사용자가 확정한 표현은 그대로(예: '자율주행 안정성 25배 향상'), 확인 안 되는 사실은 빼거나 의견으로.

## 5. 관문·업로드
- `python SK/scripts/flash_check.py "OUT"` 깜빡임·정지·제목 빠짐 0 → 격자 점검 → `완성본영상/`·`_휴대폰용.mp4`·설명.txt(출처 금지, 제목 #Shorts, 해시태그 30개).
- 완성되면 미리보기를 보내고 팡드라이브 일부공개 업로드: `python "V7L/scripts/youtube_upload.py" "OUT" --video "<완성본>" --channel 팡드라이브 --privacy unlisted --category 2`. 유튜브 영상 삭제는 절대 금지.


## 6. 풍자 발차기 엔딩 (사용자 지시 2026-11-22 "항상 끝날 때는 일론 머스크가 정의선 회장 엉덩이를 차버리면 멀리 날아가는 것도 리깅으로")
- 인물 사진: 위키미디어 공용 CC·퍼블릭 도메인 사진(`cc_sources.py photo/pget`). 오려 내기 `E:/asr_venv/Scripts/python.exe scripts/seg_person.py 사진.jpg 출력.png left|right`(torchvision Mask R-CNN, 여러 명이면 왼쪽/오른쪽 사람).
- 애니메이션 `python scripts/kick_rig.py 왼쪽.png 오른쪽.png 배경영상.mp4 시작초 OUT/kick.mp4 길이 --kick 차는순간초` — 흰 테두리 종이 인형, 만화 다리 피벗, '뻥!' 별·화면 흔들림, 맞은 사람은 빙글빙글 돌며 도로 소실점으로 날아가 별로 반짝. 배경은 그 편 주제 실사(리얼리티 뷰).
- 마지막 2~5문장에 걸쳐 한 영상으로 이어지게 `_plan.py` 에 `("kick.mp4", 그 문장 시작-첫 문장 시작, (1,1,.5,.5,.5,.5))` — 예시 `references/example_fsd15/make_plan.py`(문장 '뻥' 위치 비율로 차는 순간 계산).
- 1편 오린 인물(머스크 m01 국방부 사진·정의선 c01 바이든 방한 사진, 모두 퍼블릭 도메인)은 `~/.claude/skills/V7.0 자동차 숏폼/assets/cutouts/musk.png·chung.png`.

## 7. 첫 사례 (2026-11-22 FSD15 쇼츠 3편, 모두 팡드라이브 일부공개)
- 1편 hexYbolRCC4(55초) · 2편 Du_mG6nVa3M(49초) · 3편 D02iMMXi-Vs(51초). 소스 = FSD v15 롱폼 폴더 리얼리티 뷰 구간(롱폼 _plan.json 에서 뽑아 격자로 거른 후보 cands.json), 피카츄 = 현대 포켓몬 테마 영상, 정의선 = 백악관 사진.
- 사실 주의: 현대 포켓몬 테마는 **월 구독이 아니라 2만 9,900원 1회 구매(평생)**, 2025년 1월 이후 ccNC 차만, 차 바꾸면 재구매. 테슬라 리얼리티 뷰는 FSD 모드·AI4 차에서만(HW3 제외), '25배'는 테슬라 주장. '10년 격차'·'옵션질은 현대뿐'은 '내 생각엔'으로.

## 8. 엔딩 충격 애니메이션 3종 (사용자 지시 2026-11-26 "마지막엔 정의선이 머리를 잡거나, 쓰러지거나, 현대 본사가 무너지거나")
- `python scripts/ending_rig.py headgrab|faint 인물.png 배경영상.mp4 시작초 OUT/end_X.mp4 길이 --at 순간초` — 두 손으로 머리 감싸고 식은땀·'멘붕!' / 휘청이다 뒤로 '꽈당!'·머리 위 별.
- `python scripts/ending_rig.py hq photos/hq00.jpg 0 0 OUT/end_hq.mp4 길이 --at 순간초 [--box x0,y0,x1,y1]` — 사진 속 현대 본사(위키미디어 CC BY-SA 3.0 「HyundaiMotorsCompany KiaMotorsCompany.jpg」, 박스 990,330,1770,1400)가 아래부터 조각나 '와르르!'·먼지·흔들림, 무너진 뒤에도 천천히 확대(정지 판정 방지).
- 배경 영상은 자막이 박히지 않은 구간으로(자막 있는 원본이면 확대로 밀어낸 뒤에도 엔딩 배경엔 그대로 보인다).
- 예시: `references/example_fsd15_rain/_plan_rain.py`(문장 속 말로 엔딩 시작 문장 찾기, 한 편에 엔딩 2개 이어 붙이기 가능).
- 원본에 영어 자막이 박힌 소스는 `_plan` 움직임으로 확대해 밀어낸다: 자막이 화면 아래 90% 근처면 (1.22,1.3,.5,.5,.3,.3), 더 위면 (1.45,1.55,.5,.5,.15,.15). 멈춘 화면(피카츄 테마 UI·사진)은 확대 폭을 1.35~1.4 로 크게.

## 9. FSD15 비·악천후 쇼츠 5편 (2026-11-27, 팡드라이브 일부공개)
- 1 폭우 sjkeI4XMiwE · 2 안개 ms4TkmIvoWE · 3 텍사스 빗길 MH-KdqVtP-4 · 4 비 오는 밤 첫 주행 bB-3Fid8xRY · 5 악천후 3종 gn3xAfHFJLI. 타겟 xrxn6Cj7y8E(「신형 FSD 본 현대차 직원 반응」)은 흐름만 참고, 대본 새로.
- 소스: Econ Everywhere eYW52ShTJys(비 오는 밤, 아래 자막) · Electrickaos mSWy2oenyRs(안개·폭우·눈보라 모음, 자막) · Angelo Carlos 9GGbLQhwcK4(안개) · Mars Embassy KZufReH5xuc 라이브 구간(m14400 와이퍼 빗길, m36000 밤 — 구간 번호와 내용은 반드시 격자로 확인).

## 10. 판매 순위 쇼츠 (2026-12-06 11월 수입차 판매 50초, gA3HQNPoeks)
- 숫자는 한국수입자동차협회 발표 기사(지디넷 등)로 확인, 첫 문장 '결과부터' + 순위판 영상 `scripts/rank_board.py 순위.json 출력.mp4 길이`(막대가 차례로 자라고 숫자가 올라감, 빛이 지나가 정지 판정 없음, 줄이 적으면 막대 높이 70 상한). 여러 문장에 걸치면 같은 순위판을 시작초만 바꿔 이어 붙인다.
- 브랜드 화면은 각 브랜드 공식 광고 앞 150초만 받고(--download-sections "*0-150"), **CLIP 차 점수(`V7L/scripts/clip_car_score.py`)로 2.5초 내내 차가 보이는 구간만** 쓴다 — 광고는 컷이 빨라 격자 시각만 보고 고르면 건물·나무·사람·글자 화면이 섞인다(실제 사고). 영어 문구가 계속 뜨는 광고(테슬라 60초 광고 등)·가격 글자 구간은 뺀다. 예시 `references/example_sales_plan.py`.
- 녹음 뒤 문장을 끼울 땐 번호가 밀리지 않게 새 id(21, 22…)·새 audio 이름으로 넣고 `vox_tts.py OUT --only 21,22`.


## 11. 여러 편 묶음 쇼츠·소스 화면 정리 (2026-12-15~17 중국 FSD 주행리뷰 10편·유럽 FSD 승인 2편)
- **묶음 제작**: 대본 생성기 1개(`references/example_china_fsd10/_make_scenes.py` — 편마다 본문 + 공통 한국 블록 + 사용자 지정 마무리 4문장) → `_vox_all.sh`(다른 세션 VoxCPM 이 돌면 대기, `vox_[a-z_]+\.py` 전부 검사 — vox_cand 도 GPU 를 먹는다) → `_build_all.sh`(녹음 끝난 편부터 계획·조립). 편마다 컷 시트를 눈으로 보고 깨끗한 편부터 일부공개 업로드.
- **화면 계획 = 장면 풀 + 문장 키워드 규칙** (`_plan_all.py`): 풀(도심·출근길·밤·골목·산길·빗길·교차로·고속도로·실수·경쟁차·현대)마다 (소스, 눈으로 확인한 구간들, 확대 위치). 문장에 '산길·폭우·밤·교차로·BYD·현대·국토부' 같은 말이 있으면 그 풀, 없으면 편 기본 풀. `_used.json` 으로 편끼리 같은 구간 안 겹치게, 풀이 다 떨어지면 도심 풀로 대신(그냥 멈추면 조립 실패).
- **소스마다 확대 위치를 따로**(실내 POV 공통값 하나로는 안 됨 — 실제 사고 다수): 1080p 실내 영상은 가운데 띠 (1.7,1.78,.5,.5,.45,.45) 로 위 백미러(운전자 얼굴·스티커)와 아래 자막을 함께 밀어낸다. 자막이 높은 영상은 y .25, 오른쪽 위 @워터마크는 x .38~.4, 백미러 얼굴 스티커는 y .6. 480·720p 소스는 크게 확대하면 흐려서 (1.42,1.5,.5,.5,.18,.18).
- **빼야 했던 소스 유형**: 백미러에 운전자 얼굴이 크게 비치는 영상(확대로 못 가림), 화면 가운데 @워터마크·구름 스티커, 'HIGHLIGHTS'·'#1 Roadworks' 같은 목차·제목 화면, 영어 자막이 화면 중간까지 올라오는 비교 영상, 공식 광고 속 배우 얼굴(BYD 광고는 1초 격자로 차만 나오는 초를 골라 고정).
- **빠른 격자**: `scripts/fgrid.py 영상 출력.jpg` — 프레임마다 -ss 로 바로 찾아가 32칸. AV1 긴 영상은 `_grid.py`(전체 디코딩)로 편당 수 분 걸린다.
- **점검**: 컷 시트(가운데 프레임)만으로는 아래쪽에 반쯤 걸린 자막이 안 보인다 → 의심 소스는 컷마다 아래 18% 띠를 3장씩 뽑아 확인.
- 사실 확인 메모(중국): 켜진 건 'FSD'가 아니라 테슬라 보조 주행(TAD)·v14.3.8·6만 4천 위안·AI4 차만·레벨 2. (유럽): 2026-12-15 EU 표결 27개국 중 15개국 찬성(독일·프랑스 포함), 배포는 EU 집행위 시행 결정 뒤, 이름 변경·속도 여유 +50→+10%(시동마다 0%)는 독일이 건 조건.
- 업로드: 중국 FSD 10편·유럽 FSD 2편 모두 팡드라이브 일부공개.

# (이하 원본) 팡피디 V1.0 이슈쇼츠 CC소스 — 위 V7.0 확정 사항이 우선

**보고·캡션·요약은 무조건 한국어.** 예시: `references/example_ep1/`(scenes.json·_plan.py·설명.txt).

- `SK` = `~/.claude/skills/V7.0 자동차 숏폼`
- `V23` = `~/.claude/skills/팡피디-V2.3-차량 리뷰 스킬전용` (TTS·목소리 검사·업로드 스크립트를 빌려 씀 — 수정 금지)
- `OUT` = `C:/Users/USER/Desktop/클로드 폴더/팡피디영상제작/output/<YYYYMMDD>_<주제>쇼츠` (항상 절대 경로)

## 확정 사항 (2026-11-15 사용자 지시)
| 항목 | 기준 |
|---|---|
| 화면 | 1080x1920 검정. **맨 위 주제 2줄(1줄 흰색, 2줄 노랑) 영상 내내 고정**(썸네일이 아니라 영상 디자인). 넘치면 자동 축소(넘치면 "35만"이 "5만"으로 잘려 보였다). 가운데 1080x1080 사진·영상, 그 아래쪽에 흰 글씨+검은 테두리 자막 |
| 리듬 | 쇼츠는 리듬이 빨라야 한다. 문장마다 컷 1~2개(2초 안팎), 말 속도 = 원본 TTS 의 **1.43배**(1.59배는 너무 빠름) |
| 대본 | 타겟처럼 친구에게 말하듯 반말("~거든?", "~지", 끝은 "좋아요 누르고 가"). 타겟 한 편 요약 금지 — 기사 여러 개로 사실 확인 후 새로 구성, 확인 안 되는 내용(예: 노키아 발언)은 빼기. 출처는 대화창에만, 설명란 금지 |
| 목소리 | kie Gemini Charon(남), `voice_check.py` 로 "OK 남자" 확인, 목소리는 BGM·효과음 대비 1.2배(VOICE_GAIN) |
| 영상 소스 | **유튜브 크리에이티브 커먼즈 필터 검색 영상만**, 받기 전 license 필드가 Creative Commons 인지 확인. 한국 채널·진행자 얼굴이 계속 나오는 영상·AI 렌더 같은 영상은 쓰지 않음 |
| 사진 | **CC 사진만**(구글 CC 검색 결과 대부분이 위키미디어 공용 → API로 검색·받기). **정지 사진 금지 → 확대·이동 움직임 필수**(compose.py 가 자동) |
| 문장=화면 | 문장 속 차·장면이 화면에 실제로 보이게(예: "35만 원짜리 옵션" = 슬림 디스플레이가 보이는 초). 같은 소스 연속 금지 |
| 효과음 | 0초 V4.8 쿠팡 스킬 `assets/sfx/channel/start_ding.wav`(띠링) + 화면 전환마다 `evan`·`lizy` 효과음 돌아가며, 금액=계산대·할인=동전·물음=question·문제=peep 상황음(audio.py ROT·CTX). **"슉(휙)" 계열 금지** |
| 배경음악 | `assets/bgm/joyful_serenity.wav`(Joyful Serenity, Rhymora Music) 목소리 대비 **28%**. Muserk 유통 상업 음원이라 Content ID 주장 가능(사용자 알고 결정) |
| **깜빡임 절대 금지** | **컷이 바뀔 때 가운데 화면이 0.1초쯤 검게 깜빡이는 것은 절대 안 된다(사용자 지시 2026-11-18).** compose.py 가 조립 직후 `fix_black.py` 를 자동 실행해 메우고, 업로드 전 `python SK/scripts/flash_check.py "OUT"` 이 'OK 깜빡임·정지 0'(exit 0)이어야만 올린다. 제목·자막이 있어 blackdetect 로는 안 잡히므로 반드시 이 관문으로 확인 |
| 업로드 | 완성되면 팡드라이브 **일부공개** 자동 업로드(사용자 지시: "이런 식으로 계속 만들어 일부공개로 업로드"), 카테고리 2, 제목 끝 #Shorts, 미리보기도 함께 보냄 |

## 절차
1. **타겟 분석**: `python -m yt_dlp --write-auto-subs --sub-langs "ko.*" --write-info-json -f "bv*[height<=720]+ba/b" --merge-output-format mp4 -o "v.%(ext)s" <링크>` → 자막 전문·제목·채널 확인, `python SK/scripts/_grid.py v.mp4 3 grid.jpg` 로 화면 구성 확인.
2. **사실 확인**: WebSearch 로 기사 2~3곳 교차 확인(숫자·날짜). 확인 안 된 문장은 버린다.
3. **대본**: `OUT/scenes.json` = {"voice":"Charon","tts_engine":"basic","title":[흰 줄, 노랑 줄],"pronounce":{숫자 읽기},"emph":[],"scenes":[{"id":1,"narration":...}]} — 12~16문장, 공백 제외 330~380자(1.43배로 약 45초).
4. **TTS**: `python V23/scripts/tts_scenes.py "OUT" --voice Charon` → `OUT_DIR="OUT" python V23/scripts/voice_check.py`.
5. **소스**: `python SK/scripts/cc_sources.py yt OUT "영어 검색어" ...` → 후보 고르고 `lic` 로 CC 확인 → `get OUT id:시작-끝 ...`. 사진은 `photo OUT "검색어"` → `pget OUT p "File 제목" ...`. 영상마다 `python SK/scripts/_grid.py source/<id>.mp4 5 _g_<id>.jpg` 로 쓸 초를 고른다(얼굴·자막·로고 구간 피함).
6. **화면 계획**: `OUT/_plan.py` 의 `PLAN = {문장번호: [("source/ID.mp4", 시작초) 또는 ("photos/pNN.jpg", 0), ...]}` + `MOVES`(예시 참고).
7. **조립**: `python SK/scripts/compose.py "OUT"` → video.mp4 → `python SK/scripts/fix_black.py "OUT"`(제목까지 사라지는 완전 검은 프레임을 앞 프레임으로 메움), `python SK/scripts/audio.py "OUT"` → mix.wav, `ffmpeg -i video.mp4 -i mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 320k -aac_coder twoloop -shortest final.mp4`.
8. **검사**: `python SK/scripts/flash_check.py "OUT"` 통과 필수(깜빡임·정지 0), freezedetect(n=0.003:d=1) 0곳, `fps=1/2.5,scale=216:384,tile=13x2` 격자로 전 장면·제목 잘림·자막 확인, ebur128 약 -15 LUFS·TP -1 이하.
9. **정리·업로드**: `완성본영상/<제목>.mp4` + `_휴대폰용.mp4`(720p), `설명.txt`·`제목,영상,해시태그/제목_설명_해시태그.txt`(제목 #Shorts, 설명 3줄, 해시태그 30개, 출처 금지) → SendUserFile 미리보기 → `python V23/scripts/youtube_upload.py "OUT" --video "<완성본>" --channel 팡드라이브 --privacy unlisted --category 2`.

## 추가 기능 (2026-11-15 3편)
- `_plan.py` 항목에 세 번째 값으로 움직임 `(z0,z1,x0,x1,y0,y1)` 을 주면 그 컷만 그 움직임(예: 발표 슬라이드의 '2028' 부분으로 확대).
- 상황 효과음은 편마다 `scenes.json` 의 `"ctx": {"문장번호": "evan/question.mp3"}` 로 지정.
- 사용자가 회사 발표 자료를 넣으라고 하면 공식 뉴스룸·스토리 페이지 이미지(`press/`)를 써도 된다(3편: 현대차그룹 자율주행 로드맵 슬라이드). 정부 인사 등 인물 얼굴이 주인공인 사진은 피한다.
- 주장·풍자('현토부' 등)는 사실로 단정하지 말고 '내 생각엔' 의견으로.

## 함정
- (2026-11-18) compose.py 는 예전에 컷마다 +2프레임을 붙여 컷 수×0.067초씩 화면이 대사보다 늦었다(43컷=2.9초) → 누적 프레임으로 고침. 검사는 '컷별 가운데 프레임 격자'로 문장과 화면을 맞춰 본다.
- 업로드 스크립트는 `설명.txt` 를 [제목]/[설명]/[해시태그] 형식으로 읽는다 → 제목 파일을 그대로 복사. 다시 올릴 땐 youtube_upload.json 을 다른 이름으로 옮긴다.
- 사진은 가운데 정사각형으로 먼저 잘리므로, 가장자리 인물은 미리 잘라 새 사진으로.
- 글자 PNG 는 `-loop 1 -t <길이>` 입력이어야 끝까지 보인다(안 하면 5초 뒤 사라짐) — compose.py 에 반영됨.
- 자막 조각에서 숫자와 단위(35만 원짜리, 2,500대)를 가르지 않는다 — compose.py chunks 에 반영됨.
- `_grid.py` 는 한 번 읽기 방식(장면을 하나씩 찾으면 고화질 소스에서 수 분 걸림).
