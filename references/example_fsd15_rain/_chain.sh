R=E:/팡피디_작업/20261126_FSD15비쇼츠; cd $R
N1="FSD15 비 쇼츠 1편 - 폭우"; N2="FSD15 비 쇼츠 2편 - 안개"; N3="FSD15 비 쇼츠 3편 - 텍사스 빗길"; N4="FSD15 비 쇼츠 4편 - 비 오는 밤 첫 주행"; N5="FSD15 비 쇼츠 5편 - 악천후 3종"
for k in 1 2 3 4 5; do
  until grep -q "편$k 녹음끝" _vox.log; do sleep 30; done
  echo "== 편$k 녹음 $(ls ep$k/audio/*.wav 2>/dev/null | wc -l)개"
  PYTHONUTF8=1 python _plan_rain.py $k 2>&1 | tail -1
  bash _build.sh $k > _b$k.log 2>&1; cat _b$k.log
  if grep -q "OK 깜빡임" _b$k.log; then eval N=\$N$k; O=$R/ep$k; touch ep$k/_built_ok
    PYTHONUTF8=1 python _desc.py $k; cp $O/final.mp4 "$O/완성본영상/$N.mp4"
    ~/ffmpeg/bin/ffmpeg -v error -y -i $O/final.mp4 -vf scale=720:1280 -c:v libx264 -crf 24 -preset fast -c:a aac -b:a 128k -ar 48000 "$O/완성본영상/${N}_휴대폰용.mp4"
  else echo "편$k 검사 실패 — 업로드 안 함"; fi
done; echo 체인끝
