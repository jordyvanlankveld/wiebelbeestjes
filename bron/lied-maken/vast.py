# maak stemmodellen waarbij je de duur van elke klank zelf opgeeft (ingang 'duur')
import onnx,glob,os
from onnx import helper,TensorProto as T
for k in('nl_NL-pim-medium','nl_NL-ronnie-medium','nl_BE-nathalie-medium','nl_BE-rdh-medium'):
    m=onnx.load(f'm/{k}.onnx');g=m.graph;c=[n for n in g.node if n.op_type=='Ceil'][0];o=c.output[0]
    c.output[0]=o+'_eigen'
    for x in list(g.output):
        if x.name==o:g.output.remove(x)
    g.input.append(helper.make_tensor_value_info('duur',T.FLOAT,[1,1,None]))
    for n in g.node:
        for i,x in enumerate(n.input):
            if x==o:n.input[i]='duur'
    # ongebruikte Ceil blijft weg
    g.node.remove(c);onnx.save(m,f'm/{k}.v.onnx');print(k,[i.name for i in g.input],[x.name for x in g.output])
