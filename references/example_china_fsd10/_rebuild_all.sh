R=E:/팡피디_작업/20261215_중국FSD주행쇼츠; cd $R
for n in 1 2 3 4 5 6 7 8 9 10; do
  echo "ep$n 시작 $(date +%T)"
  PYTHONUTF8=1 python _plan_all.py $n 2>&1 | tail -1
  bash _build.sh $n 2>&1 | tail -1
  echo "ep$n 끝 $(date +%T)"
done
echo 전체끝
