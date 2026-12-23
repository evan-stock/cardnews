import sys, zipfile, pickle, numpy as np, onnx, onnxruntime as ort
from onnx import helper as h, numpy_helper as nh, TensorProto as T
from PIL import Image
def load(p):
    z=zipfile.ZipFile(p); pre=[n for n in z.namelist() if n.endswith('data.pkl')][0][:-8]
    class FS: pass
    def rebuild(st,off,size,stride,*a):
        return np.frombuffer(z.read(pre+'data/'+st),np.float32)[off:off+int(np.prod(size))].reshape(size).copy()
    class U(pickle.Unpickler):  # 허용 목록만: 임의 코드 실행 방지
        def find_class(s,m,n):
            if n=='_rebuild_tensor_v2': return rebuild
            if n=='OrderedDict': from collections import OrderedDict; return OrderedDict
            if n=='FloatStorage': return FS
            raise ValueError(m+n)
        def persistent_load(s,pid): return pid[2]
    return U(z.open(pre+'data.pkl')).load()['params']
a,w=load('/tmp/sr/dl/realesr-general-x4v3.pth'),load('/tmp/sr/dl/realesr-general-wdn-x4v3.pth')
dn=0.4; P={k:a[k]*dn+w[k]*(1-dn) for k in a}
nodes=[];init=[];cur='x'; idx=sorted({int(k.split('.')[1]) for k in P})
for i in idx:
    wt=P[f'body.{i}.weight'].astype(np.float32); o=f'o{i}'
    if wt.ndim==4:
        init+=[nh.from_array(wt,f'w{i}'),nh.from_array(P[f'body.{i}.bias'].astype(np.float32),f'b{i}')]
        nodes.append(h.make_node('Conv',[cur,f'w{i}',f'b{i}'],[o],pads=[1]*4,kernel_shape=[3,3]))
    else:
        init.append(nh.from_array(wt.reshape(-1,1,1),f'w{i}')); nodes.append(h.make_node('PRelu',[cur,f'w{i}'],[o]))
    cur=o
nodes.append(h.make_node('DepthToSpace',[cur],['y'],blocksize=4,mode='CRD'))
g=h.make_graph(nodes,'g',[h.make_tensor_value_info('x',T.FLOAT,[1,3,None,None])],[h.make_tensor_value_info('y',T.FLOAT,None)],init)
m=h.make_model(g,opset_imports=[h.make_opsetid('',16)]); m.ir_version=8
s=ort.InferenceSession(m.SerializeToString(),providers=['CPUExecutionProvider'])
im=Image.open(sys.argv[1]).convert('RGB')
if sys.argv[3:]: b=list(map(int,sys.argv[3:7])); im=im.crop(b)
else: im=im.resize((1200,713),Image.LANCZOS).crop((336,30,990,713))
x=np.array(im).transpose(2,0,1)[None].astype(np.float32)/255
y=s.run(None,{'x':x})[0]+x.repeat(4,2).repeat(4,3)
Image.fromarray((y[0].clip(0,1).transpose(1,2,0)*255).round().astype('uint8')).save(sys.argv[2])
