import onnx,json,glob,os
os.makedirs('m',exist_ok=True)
for f in glob.glob('dl/vits*/*.onnx'):
    m=onnx.load(f);c=[n for n in m.graph.node if n.op_type=='Ceil']
    m.graph.output.append(onnx.helper.make_tensor_value_info(c[0].output[0],onnx.TensorProto.FLOAT,None))
    k=os.path.basename(f)[:-5];onnx.save(m,f'm/{k}.onnx');j=json.load(open(f+'.json'));json.dump(j,open(f'm/{k}.json','w'));print(k,len(c),j['audio'],j['inference'],[i.name for i in m.graph.input],j.get('phoneme_type'))
