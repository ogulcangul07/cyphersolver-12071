import numpy as np,sys,re
from PIL import Image
from scipy.ndimage import shift,gaussian_filter1d
page=sys.argv[1]
box={'0891':(560,1000,2760,2700),'0892':(660,1440,2680,3420),'0893':(540,1300,2560,3660)}[page]
im=np.asarray(Image.open(f'nara/{page}.jpg').convert('L')).astype(float)
x0,y0,x1,y1=box;a=im[y0:y1,x0:x1];b=(a<90).astype(np.float32)
W=b.shape[1]
def shear(b,s):
  o=np.zeros_like(b)
  for k in range(0,W,20):
    d=int(round(s*(k-W/2)));o[:,k:k+20]=np.roll(b[:,k:k+20],d,0)
  return o
best=max(np.arange(-.01,.06,.001),key=lambda s:np.var(np.diff(shear(b,s)[:,150:].sum(1))))
b=shear(b,best);pr=gaussian_filter1d(b[:,150:].sum(1),6)
pk=[i for i in range(20,len(pr)-20) if pr[i]==pr[i-20:i+21].max() and pr[i]>120]
T=[l.split() for l in open(f'work/t{page}.txt')]
print(page,'shear',round(best,3),'rows',len(pk),'expected',len(T),'pitch',np.round(np.diff(pk)).tolist())
np.savez(f'work/s{page}.npz',b=b,pk=pk)
Image.fromarray((255-b*255).astype(np.uint8)).save(f'work/s{page}.png')
