import numpy as np,re
from PIL import Image
from scipy.ndimage import gaussian_filter
X=[];M=[]
for page in('0891','0892','0893'):
  z=np.load(f'work/s{page}.npz');b=z['b'];pk=z['pk']
  T=[l.split() for l in open(f'work/t{page}.txt')]
  bad=0
  for r,(y,row) in enumerate(zip(pk,T)):
    s=b[max(0,y-24):y+25]
    col=s.sum(0)>2
    runs=[];i=0
    while i<len(col):
      if col[i]:
        j=i
        while j<len(col) and col[j:j+15].any():j+=1
        # trim
        while not col[j-1]:j-=1
        if j-i>60:runs.append((i,j))
        i=j+1
      else:i+=1
    runs=[q for q in runs if 105<=q[1]-q[0]<=160]
    tk=[t for t in row if re.fullmatch(r'\d{5}',t)]
    if len(runs)!=len(tk):
      bad+=1;print(page,r+1,'runs',len(runs),'tokens',len(tk));continue
    k=0
    for ci,t in enumerate(row):
      if not re.fullmatch(r'\d{5}',t):continue
      i,j=runs[k];k+=1
      c=(i+j)/2;p=26.4
      # first/last narrow '1' correction
      if t[0]=='1' and t[4]!='1':c-=3
      if t[4]=='1' and t[0]!='1':c+=3
      for d in range(5):
        cx=int(round(c+(d-2)*p));y0=y-28;x0=cx-17
        if y0<0 or x0<0 or x0+34>b.shape[1] or y0+58>b.shape[0]:continue
        X.append(b[y0:y0+58,x0:x0+34]);M.append((page,r,ci,d,t[d]))
  print(page,'rows skipped',bad)
X=np.array(X);np.savez('work/cells.npz',X=X,M=np.array(M));print(X.shape)
