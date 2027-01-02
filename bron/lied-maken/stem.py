import json,numpy as np,onnxruntime as ort
_m={}
def model(k):
    if k not in _m:
        o=ort.SessionOptions();o.intra_op_num_threads=1;_m[k]=(ort.InferenceSession(f'm/{k}.onnx',o),json.load(open(f'm/{k}.json')))
    return _m[k]
def spreek(k,ph,ls=1.0,ns=.5,nw=.4):
    """ph = klankschrift; geeft geluid, samplerate en per klank (teken, begin, eind) in seconden"""
    s,j=model(k);M=j['phoneme_id_map'];ids=[M['^'][0]];own=[-1];q=[]
    pad=M['_'][0];ids.append(pad);own.append(-1)
    for c in ph:
        if c not in M:raise SystemExit(f'klank {c!r} ontbreekt in {k}: {ph}')
        ids+= [M[c][0],pad];own+=[len(q)]*2;q.append(c)
    ids.append(M['$'][0]);own.append(-2)
    a,w=s.run(None,{'input':np.array([ids],np.int64),'input_lengths':np.array([len(ids)],np.int64),'scales':np.array([ns,ls,nw],np.float32)})
    a=a.squeeze().astype(np.float64);w=w.squeeze();sr=j['audio']['sample_rate'];h=j.get('hop_length') or 256
    t=np.concatenate([[0],np.cumsum(w)])*h/sr;seg=[]
    for i,c in enumerate(q):
        ix=[n for n,o in enumerate(own) if o==i];seg.append((c,t[ix[0]],t[ix[-1]+1]))
    return a,sr,seg,t[-1]
