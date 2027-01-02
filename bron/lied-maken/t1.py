import numpy as np,onnxruntime as ort,json
from hoor import *
from stem import *
k='nl_NL-pim-medium';s=ort.InferenceSession(f'm/{k}.v.onnx');a,sr,seg,tot=spreek(k,'dˈɔməlblum, stˈeːɣoːblum!');_,j=model(k);M=j['phoneme_id_map']
ids=[M['^'][0],M['_'][0]]
for c in 'dˈɔməlblum, stˈeːɣoːblum!':ids+=[M[c][0],M['_'][0]]
ids.append(M['$'][0]);d=np.full((1,1,len(ids)),3,np.float32)
y=s.run(None,{'input':np.array([ids]),'input_lengths':np.array([len(ids)]),'scales':np.array([.5,1,.4],np.float32),'duur':d})[0].squeeze();print(len(y)/256,d.sum(),np.abs(y).max())
