"""BiRefNet-portrait 고해상 누끼: 전체 + 머리 두 곳을 따로 확대해 딴다. 결과는 부분별 PNG."""
import os, sys, numpy as np, onnxruntime as ort
from PIL import Image
so=ort.SessionOptions(); so.intra_op_num_threads=4; so.enable_cpu_mem_arena=False; so.enable_mem_pattern=False
s=ort.InferenceSession(os.path.expanduser("~/.u2net/BiRefNet-portrait-epoch_150.onnx"),so)
im=Image.open("cand/pres2_src.jpg").convert("RGB")
for n,b in {"h3":(1850,350,2350,950),"b3":(1700,350,2600,1450)}.items():
    if n!=sys.argv[1]: continue
    c=im.crop(b); a=(np.asarray(c.resize((1024,1024),1)).astype(np.float32)/255-[.485,.456,.406])/[.229,.224,.225]
    o=s.run(None,{s.get_inputs()[0].name:a.transpose(2,0,1)[None].astype(np.float32)})[-1].squeeze()
    o=1/(1+np.exp(-o)); Image.fromarray((o*255).astype(np.uint8)).resize(c.size,1).save(f"cand/bn_{n}.png")
