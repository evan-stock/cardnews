"""isnet-general-use 누끼 마스크. 사용: python3 cand_mask.py <in> <out>"""
import sys, os, numpy as np, onnxruntime as ort
from PIL import Image
im=Image.open(sys.argv[1]).convert("RGB")
a=np.asarray(im.resize((1024,1024),1)).astype(np.float32)/255-.5
s=ort.InferenceSession(os.path.expanduser("~/.u2net/isnet-general-use.onnx"))
m=s.run(None,{s.get_inputs()[0].name:a.transpose(2,0,1)[None]})[0][0,0]
m=(m-m.min())/(m.max()-m.min())
Image.fromarray((m*255).astype(np.uint8)).resize(im.size,1).save(sys.argv[2])
