# 녹음 끝난 편부터 화면 계획 → 조립 → 검사 (편마다 'epN 녹음끝' 을 기다림)
R=E:/팡피디_작업/20261215_중국FSD주행쇼츠; cd $R
for n in 5 6 7 8 9 10; do
  until grep -q "ep$n 녹음끝" _vox_all2.log; do sleep 60; done
  echo "ep$n 조립 시작 $(date +%T)"
  PYTHONUTF8=1 python _plan_all.py $n 2>&1 | tail -1
  sed "s#O=E:/팡피디_작업/20261122_FSD15쇼츠\$1#O=$R/ep\$1#" ~/.claude/skills/"V7.0 자동차 숏폼"/references/example_fsd15/build.sh > _build.sh
  bash _build.sh $n 2>&1 | tail -2
  echo "ep$n 조립끝 $(date +%T)"
done
echo 전체조립끝
