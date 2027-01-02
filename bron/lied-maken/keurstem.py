import sys,json,re,difflib,subprocess,numpy as np
from hoor import *
O='/home/user/wiebelbeestjes/';J=json.loads(re.search(r'STEM=(\{.*\});',open(O+'stem.js').read(),re.S)[1]);B=open(O+'stem.mp3','rb').read()
i,n=int(sys.argv[1]),int(sys.argv[2]);R=oor('small',1);q=lambda s:re.sub('[^a-z ]','',s.lower()).replace('  ',' ').strip();sc=[]
K=[k for k in J if (J[k][2]>.75) and not k.endswith(('kom op!',)) and not (k+'!') in J][i::n]
for k in K[:34]:
    a,l,d=J[k];y=np.frombuffer(subprocess.run(['ffmpeg','-loglevel','error','-f','mp3','-i','-','-f','f32le','-ar','16000','-ac','1','-'],input=B[a:a+l],capture_output=True).stdout,np.float32);y=np.concatenate([np.zeros(4000),y,np.zeros(6000)])
    h=hoor(R,y,16000);s=difflib.SequenceMatcher(None,q(k),q(h)).ratio();sc.append(s)
    if s<.72:print(f'{s:.2f} {k} => {h}',flush=True)
print('GEM',len(sc),round(float(np.mean(sc)),3))
