import sherpa_onnx,numpy as np,scipy.signal as ss
def oor(m='small',n=2):
    d=f'dl/sherpa-onnx-whisper-{m}/{m}';return sherpa_onnx.OfflineRecognizer.from_whisper(encoder=d+'-encoder.int8.onnx',decoder=d+'-decoder.int8.onnx',tokens=d+'-tokens.txt',language='nl',num_threads=n)
def hoor(r,a,sr):
    a=ss.resample_poly(a,16000,sr) if sr!=16000 else a
    s=r.create_stream();s.accept_waveform(16000,(a/np.abs(a).max()*.8).astype(np.float32));r.decode_stream(s);return s.result.text
