import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter
from sklearn.decomposition import PCA
from sklearn.mixture import GaussianMixture
z=np.load('work/cells.npz');X=z['X'].astype(np.float32);M=z['M'];lab=np.array([m[4] for m in M]);lab[lab=='5']='3'
B=np.array([gaussian_filter(x,1.2) for x in X])
def align(S,it=4,R=4):
  t=S.mean(0);best=S.copy()
  for _ in range(it):
    sc=[];sh=[]
    for dy in range(-R,R+1):
      for dx in range(-R,R+1):
        r=np.roll(S,(dy,dx),(1,2));sc.append((r*(t-t.mean())).sum((1,2)));sh.append((dy,dx))
    k=np.argmax(sc,0);best=np.array([np.roll(s,sh[i],(0,1)) for s,i in zip(S,k)]);t=best.mean(0)
  return best
m=lab=='3';A=align(B[m]);F=A.reshape(len(A),-1);P=PCA(6).fit(F);Y=P.transform(F)
print('n',m.sum(),'expl',P.explained_variance_ratio_.round(3))
g=GaussianMixture(2,n_init=5,random_state=0).fit(Y[:,:4]);c=g.predict(Y[:,:4])
print('sizes',np.bincount(c),'conf>.95',(g.predict_proba(Y[:,:4]).max(1)>.95).mean())
for k in range(5):
  q=Y[:,k];h=np.histogram(q,25)[0];print('pc',k+1,h.tolist())
tiles=[A[c==k].mean(0) for k in(0,1)]+[A.mean(0)]+[((P.components_[k]-P.components_[k].min())/np.ptp(P.components_[k])).reshape(58,34) for k in range(4)]
im=np.hstack([255-255*np.clip(t,0,1) for t in tiles]);Image.fromarray(im.astype(np.uint8)).resize((im.shape[1]*6,im.shape[0]*6)).save('work/clu.png')
d=np.array([int(x[3]) for x in M[m]])
for k in range(5):print('pos',k+1,'cluster counts',np.bincount(c[d==k],minlength=2))
