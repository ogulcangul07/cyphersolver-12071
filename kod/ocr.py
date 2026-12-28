import numpy as np,re,json,warnings
warnings.filterwarnings('ignore')
from scipy.ndimage import gaussian_filter
z=np.load('work/cells.npz');X=z['X'].astype(np.float32);M=z['M']
lab=np.array([m[4] for m in M]);lab[lab=='5']='3'
B=np.array([gaussian_filter(x,1.2) for x in X])
def norm(a):
  a=a-a.mean((-1,-2),keepdims=True);return a/np.sqrt((a**2).sum((-1,-2),keepdims=True)+1e-6)
def shifts(S,R=4):
  return [np.roll(S,(dy,dx),(1,2)) for dy in range(-R,R+1) for dx in range(-R,R+1)]
def align(S,t):
  sh=shifts(S);sc=np.array([(norm(q)*norm(t)).sum((1,2)) for q in sh]);k=sc.argmax(0)
  return np.array([sh[j][i] for i,j in enumerate(k)]),sc.max(0)
def tmpl(S):
  t=S.mean(0)
  for _ in range(3):A,_s=align(S,t);t=A.mean(0)
  return t
rng=np.random.default_rng(0)
Tm={}
for d in '01246789':
  S=B[lab==d]
  if len(S)>4:Tm[d]=tmpl(S[:250])
S3=B[lab=='3'][:600];t=tmpl(S3)
# split 3/5 by left-notch darkness, then iterate
A,_=align(S3,t);notch=A[:,20:29,5:9].mean((1,2))
c=notch>np.median(notch)
for _ in range(8):
  t3,t5=A[~c].mean(0),A[c].mean(0);w=(t5-t3);p=(A*w).sum((1,2));th=((t3*w).sum()+(t5*w).sum())/2;c=p>th
Tm['3'],Tm['5']=t3,t5
json.dump({'n3':int((~c).sum()),'n5':int(c.sum())},open('work/n35.json','w'));print('3:',(~c).sum(),'5:',c.sum())
ds=sorted(Tm);TT=norm(np.array([Tm[d] for d in ds])) # K,58,34
import pickle
pickle.dump((ds,TT,Tm),open('work/tm.pkl','wb'))
print('templates',ds)
