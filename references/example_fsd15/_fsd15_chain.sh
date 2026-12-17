cd E:/팡피디_작업
N1="FSD15 쇼츠 1편 - GTA6급 초격차"; N2="FSD15 쇼츠 2편 - GTA6급 vs 피카츄"; N3="FSD15 쇼츠 3편 - 리얼 비주얼은 FSD에서만"
N4="FSD15 쇼츠 4편 - 화면만 바뀐 게 아니다"; N5="FSD15 쇼츠 5편 - AI 두뇌 10배"; N6="FSD15 쇼츠 6편 - 미국은 GTA6 한국은 피카츄"
for k in 1 2 3 4 5 6; do
  until grep -q "편$k 녹음끝" _fsd15_vox.log; do sleep 30; done
  n=$(ls 20261122_FSD15쇼츠$k/audio/*.wav 2>/dev/null | wc -l); echo "== 편$k 녹음 파일 $n개"
  PYTHONUTF8=1 python _fsd15_plan.py $k 2>&1 | tail -1
  bash _fsd15_build.sh $k > _b$k.log 2>&1; cat _b$k.log
  if grep -q "OK 깜빡임" _b$k.log; then eval N=\$N$k; bash _fsd15_up.sh $k "$N"; else echo "편$k 검사 실패 — 업로드 안 함"; fi
done; echo 체인끝
