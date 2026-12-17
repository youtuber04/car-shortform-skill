# 빠른 시각 격자: 프레임마다 -ss 로 바로 찾아가 32칸(8x4)
import subprocess, sys, os, tempfile
from concurrent.futures import ThreadPoolExecutor
from PIL import Image, ImageDraw
FF = os.path.expanduser("~/ffmpeg/bin/ffmpeg.exe")
src, out = sys.argv[1], sys.argv[2]
dur = float(subprocess.run([FF.replace("ffmpeg.exe","ffprobe.exe"),"-v","error","-show_entries","format=duration","-of","csv=p=0",src],capture_output=True,text=True).stdout.strip())
N = 32; ts = [round(dur*(i+0.5)/N,1) for i in range(N)]
td = tempfile.mkdtemp(dir="E:/")
def grab(i):
    p = "%s/f%02d.jpg" % (td, i)
    subprocess.run([FF,"-v","error","-y","-ss",str(ts[i]),"-i",src,"-frames:v","1","-vf","scale=240:135",p])
    return p
with ThreadPoolExecutor(6) as ex: ps = list(ex.map(grab, range(N)))
G = Image.new("RGB",(240*8,135*4))
for i,p in enumerate(ps):
    try: im = Image.open(p)
    except Exception: continue
    G.paste(im,((i%8)*240,(i//8)*135)); d = ImageDraw.Draw(G); d.rectangle([(i%8)*240,(i//8)*135,(i%8)*240+44,(i//8)*135+16],fill="black"); d.text(((i%8)*240+2,(i//8)*135+2),str(int(ts[i])),fill="yellow")
G.save(out, quality=82)
for p in ps:
    try: os.remove(p)
    except Exception: pass
os.rmdir(td)
