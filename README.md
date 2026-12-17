# V7.0 자동차 숏폼 스킬 (Claude Code)

자동차 이슈를 1분~1분 30초 9:16 유튜브 쇼츠로 만드는 Claude Code 스킬입니다.
검은 화면 맨 위 주제 2줄(흰/노랑) 고정, 가운데 1080x1080 실사 컷이 2초 안팎으로 빠르게 바뀌고, 흰 자막과 효과음·배경음악을 얹습니다.

## 들어 있는 것
- `SKILL.md` — 제작 규칙·절차(한국어)
- `scripts/` — 화면 합성(compose.py), 소리 섞기(audio.py), 깜빡임·정지 검사(flash_check.py), 정보 카드(info_card.py), 순위 막대판(rank_board.py), 엔딩 컷아웃 애니메이션(kick_rig.py·ending_rig.py), 인물 오려내기(seg_person.py), CC 소스 검색(cc_sources.py), 시각 격자(_grid.py·fgrid.py)
- `references/` — 실제 제작 예시(화면 계획·대본 생성기·묶음 제작 스크립트)
- `assets/fonts_pretendard/` — Pretendard 글꼴(SIL Open Font License 1.1, https://github.com/orioncactus/pretendard)

## 들어 있지 않은 것(직접 넣어야 함)
- 배경음악 `assets/bgm/joyful_serenity.wav` — 상업 음원이라 공개 저장소에서 뺐습니다. 본인이 쓸 수 있는 곡을 같은 이름으로 넣으세요.
- 효과음 `assets/sfx/` — 라이선스 확인이 안 된 파일이 있어 뺐습니다. `channel/start_ding.wav`, `evan/`, `lizy/` 폴더에 본인 효과음을 넣으세요.
- 인물 컷아웃 `assets/cutouts/` — 실존 인물 사진이라 뺐습니다. `seg_person.py`로 퍼블릭 도메인 사진에서 직접 만드세요.
- 목소리(TTS) — 로컬 VoxCPM2와 기준 목소리 파일이 필요합니다(별도 설치).

## 필요한 프로그램
- Python 3.11+, ffmpeg(`~/ffmpeg/bin`), yt-dlp, Pillow, numpy
- (선택) torchvision — 인물 오려내기, open_clip — 차 장면 판별

## 주의
- 소스 영상은 저작권을 지켜 쓰세요(크리에이티브 커먼즈·공식 광고·허락받은 영상). 한국 채널·진행자 얼굴·워터마크가 있는 구간은 쓰지 않는 것이 이 스킬의 규칙입니다.
- 스크립트 안 경로 `C:/Users/USER/...`는 본인 PC 경로로 바꾸세요.
