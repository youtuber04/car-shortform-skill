# 사람 오려내기(torchvision Mask R-CNN) — python seg.py 사진 출력.png left|right
import sys, torch, torchvision, numpy as np
from PIL import Image
src, out, side = sys.argv[1], sys.argv[2], sys.argv[3]
m = torchvision.models.detection.maskrcnn_resnet50_fpn_v2(weights="DEFAULT").eval().cuda()
im = Image.open(src).convert("RGB"); x = torchvision.transforms.functional.to_tensor(im).cuda()
with torch.no_grad(): r = m([x])[0]
ps = [(b, mk) for b, l, s, mk in zip(r["boxes"], r["labels"], r["scores"], r["masks"]) if l == 1 and s > 0.8 and (b[3]-b[1]) > im.height*0.4]
ps.sort(key=lambda p: float(p[0][0]))
b, mk = ps[0] if side == "left" else ps[-1]
a = (mk[0].cpu().numpy() > 0.5).astype(np.uint8) * 255
rgba = np.dstack([np.array(im), a]); x0, y0, x1, y1 = [int(v) for v in b]
Image.fromarray(rgba).crop((max(0,x0-10), max(0,y0-10), x1+10, y1+10)).save(out)
print(out, len(ps), "명 중", side)
