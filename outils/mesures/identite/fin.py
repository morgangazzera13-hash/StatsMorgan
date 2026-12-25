import sys;sys.argv=['x','32','1','13g']
src=open('mk2.py').read();exec(src[:src.index("for S in (1,3):\n    if src")])
Sw,Sb,mu=stats(['1','3','g']);Sw+=np.eye(512)*np.trace(Sw)/512*.1;w,V=sl.eigh(Sb,Sw,subset_by_index=[480,511]);Pm=V.T[::-1]
F=np.concatenate([(P[s][0]-mu)@Pm.T for s in (1,3)]);sd=F.std();Pm=Pm/sd*8.;print('écart type',sd)
import onnx;from onnx import helper as h,numpy_helper as nh,TensorProto as T
m=onnx.load('os/x025.onnx');g=m.graph;out=g.output[0].name
for io in (g.input[0],):io.type.tensor_type.shape.dim[0].ClearField('dim_value');io.type.tensor_type.shape.dim[0].dim_param='N'
g.initializer.extend([nh.from_array(mu.astype(np.float32)[None],'id_mu'),nh.from_array(Pm.T.astype(np.float32),'id_p')])
g.node.extend([h.make_node('ReduceL2',[out],['id_n'],axes=[1],keepdims=1),h.make_node('Div',[out,'id_n'],['id_u']),h.make_node('Sub',['id_u','id_mu'],['id_c']),h.make_node('MatMul',['id_c','id_p'],['identite'])])
del g.output[:];g.output.append(h.make_tensor_value_info('identite',T.FLOAT,['N',32]))
del g.value_info[:];onnx.checker.check_model(m);onnx.save(m,'identite.onnx')
import onnxruntime as o,time
s=o.InferenceSession('identite.onnx');x=np.random.rand(5,3,256,128).astype(np.float32);y=s.run(None,{'input':x})[0];a=o.InferenceSession('os/x025.onnx').run(None,{'input':np.concatenate([x]*4)[:16]})[0][:5];b=(nz(a)-mu)@Pm.T;print(y.shape,abs(y-b).max())
op=o.SessionOptions();op.intra_op_num_threads=1;s=o.InferenceSession('identite.onnx',op);x=np.random.rand(12,3,256,128).astype(np.float32);t=time.time();[s.run(None,{'input':x}) for _ in range(5)];print('12 joueurs',(time.time()-t)/5)
np.savez('proj.npz',mu=mu,P=Pm)
