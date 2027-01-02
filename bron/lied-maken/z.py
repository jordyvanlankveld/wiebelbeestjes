from hoor import *;R=oor('small',3)
for i in range(6):y=np.fromfile(f'../zin{i}.raw',np.int16)/32768;print(i,round(len(y)/16000,1),hoor(R,np.concatenate([np.zeros(3000),y]),16000))
