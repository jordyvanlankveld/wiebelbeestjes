# maak stemmodellen die ook de duur van elke klank teruggeven
import onnx,json,glob
for f in glob.glob('stem/*/*.onnx'):
    if f.endswith('.d.onnx'):continue
    m=onnx.load(f);c=[n for n in m.graph.node if n.op_type=='Ceil'];print(f,[(n.name,n.output) for n in c],[i.name for i in m.graph.input])
    o=onnx.helper.make_tensor_value_info(c[0].output[0],onnx.TensorProto.FLOAT,None);m.graph.output.append(o);onnx.save(m,f.replace('.onnx','.d.onnx'))
    j=json.load(open(f+'.json'));print(j['audio'],j['espeak'],j['inference'],len(j['phoneme_id_map']))
