# Real-ESRGAN general-x4v3 (SRVGGNetCompact)를 torch 없이 onnx로 돌린다. 사용: python3 scripts/cover_upscale.py <pth> <in> <out>
import sys, zipfile, pickle, numpy as np, onnx, onnxruntime as ort
from onnx import helper as h, numpy_helper as nh, TensorProto as T
from PIL import Image
z=zipfile.ZipFile(sys.argv[1]); root=[n for n in z.namelist() if n.endswith('data.pkl')][0][:-8]
class S: pass
class U(pickle.Unpickler):
    def find_class(s,m,n):
        if n=='_rebuild_tensor_v2': return lambda st,off,size,stride,*a: st[off:off+int(np.prod(size))].reshape(size)
        if n=='OrderedDict': 
            import collections; return collections.OrderedDict
        if n=='FloatStorage': return np.float32
        if n=='HalfStorage': return np.float16
        raise pickle.UnpicklingError(m+'.'+n)
    def persistent_load(s,p): return np.frombuffer(z.read(root+'data/'+p[2]),p[1])
d=U(z.open(root+'data.pkl')).load(); d=d.get('params',d)
idx=sorted({int(k.split('.')[1]) for k in d}); ini=[];nodes=[];x='in'
for i in idx:
    w=d[f'body.{i}.weight'].astype(np.float32)
    if w.ndim==4:
        ini+= [nh.from_array(w.copy(),f'w{i}'),nh.from_array(d[f'body.{i}.bias'].astype(np.float32).copy(),f'b{i}')]
        nodes.append(h.make_node('Conv',[x,f'w{i}',f'b{i}'],[f'o{i}'],pads=[1]*4))
    else:
        ini.append(nh.from_array(w.reshape(-1,1,1).copy(),f'w{i}')); nodes.append(h.make_node('PRelu',[x,f'w{i}'],[f'o{i}']))
    x=f'o{i}'
ini.append(nh.from_array(np.array([1,1,4,4],np.float32),'sc'))
nodes+=[h.make_node('DepthToSpace',[x],['ps'],blocksize=4,mode='CRD'),h.make_node('Resize',['in','','sc'],['up'],mode='nearest',coordinate_transformation_mode='asymmetric',nearest_mode='floor'),h.make_node('Add',['ps','up'],['out'])]
m=h.make_model(h.make_graph(nodes,'g',[h.make_tensor_value_info('in',T.FLOAT,[1,3,None,None])],[h.make_tensor_value_info('out',T.FLOAT,None)],ini),opset_imports=[h.make_opsetid('',16)]); m.ir_version=8
s=ort.InferenceSession(m.SerializeToString(),providers=['CPUExecutionProvider'])
im=np.asarray(Image.open(sys.argv[2]).convert('RGB')); H,W,_=im.shape; out=np.zeros((H*4,W*4,3),np.uint8); t,p=256,16
for y in range(0,H,t):
    for X in range(0,W,t):
        y0,x0=max(0,y-p),max(0,X-p); y1,x1=min(H,y+t+p),min(W,X+t+p)
        r=s.run(None,{'in':(im[y0:y1,x0:x1].astype(np.float32)/255).transpose(2,0,1)[None]})[0][0]
        r=(r.transpose(1,2,0).clip(0,1)*255).round().astype(np.uint8); ye,xe=min(H,y+t),min(W,X+t)
        out[y*4:ye*4,X*4:xe*4]=r[(y-y0)*4:(ye-y0)*4,(X-x0)*4:(xe-x0)*4]
Image.fromarray(out).save(sys.argv[3])
