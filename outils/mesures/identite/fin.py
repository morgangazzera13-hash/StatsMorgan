# ajoute au réseau de silhouette la réduction apprise : python3 fin.py <matchs> <sortie.onnx>, par exemple 13E identite-2.onnx
import sys,onnx;from onnx import helper as h,numpy_helper as nh,TensorProto as T;from lda import *
mu,P=proj(list(sys.argv[1]));m=onnx.load('os/x025.onnx');g=m.graph;out=g.output[0].name
d=g.input[0].type.tensor_type.shape.dim[0];d.ClearField('dim_value');d.dim_param='N'
g.initializer.extend([nh.from_array(mu.astype(np.float32)[None],'id_mu'),nh.from_array(P.T.astype(np.float32),'id_p')])
g.node.extend([h.make_node('ReduceL2',[out],['id_n'],axes=[1],keepdims=1),h.make_node('Div',[out,'id_n'],['id_u']),h.make_node('Sub',['id_u','id_mu'],['id_c']),h.make_node('MatMul',['id_c','id_p'],['identite'])])
del g.output[:];g.output.append(h.make_tensor_value_info('identite',T.FLOAT,['N',P.shape[0]]));del g.value_info[:];onnx.checker.check_model(m);onnx.save(m,sys.argv[2])
