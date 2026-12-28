import numpy as np,re,pickle,sys
from scipy.ndimage import gaussian_filter
from scipy.signal import fftconvolve
page=sys.argv[1];ds,TT,Tm=pickle.load(open('work/tm.pkl','rb'))
z=np.load(f'work/s{page}.npz');b=gaussian_filter(z['b'].astype(np.float32),1.2);pk=z['pk']
T=[l.split() for l in open(f'work/t{page}.txt')]
H,W=58,34;P=26.4
out=[];dis=0;tot=0
one=np.ones((H,W),np.float32)
def maps(y):
  a=b[max(0,y-28-6):y+30+6]
  if a.shape[0]<70:a=np.pad(a,((0,70-a.shape[0]),(0,0)))
  a=np.pad(a,((0,0),(40,40)))
  s=fftconvolve(a,one,'valid');s2=fftconvolve(a*a,one,'valid');sd=np.sqrt(np.maximum(s2-s*s/(H*W),1e-3))
  r=np.array([fftconvolve(a,t[::-1,::-1],'valid')/sd for t in TT])   # K,dy,x
  r[:,s<150]=0
  return r
i35=[ds.index('3'),ds.index('5')]
def emis(r,x,d):   # best score near x for each digit
  x=int(round(x))+40-17
  if x-3<0 or x+4>r.shape[2]:return np.zeros(len(ds))
  return r[:,:,x-3:x+4].max((1,2))
for ri,(y,row) in enumerate(zip(pk,T)):
  r=maps(y);n=len(row)
  toks=[(ci,t) for ci,t in enumerate(row) if re.fullmatch(r'\d{5}',t)]
  mx=r.max(1)  # K,x
  # score of token t starting with center of first digit at x
  Xs=np.arange(20,b.shape[1]-20);SC=[]
  for ci,t in toks:
    sc=np.zeros(len(Xs))
    for d,ch in enumerate(t):
      k=i35 if ch in '35' else [ds.index(ch)] if ch in ds else [0]
      e=mx[k].max(0);from_=np.clip(np.round(Xs+d*P).astype(int)+40-17,0,len(e)-1);sc+=e[from_]
    SC.append(sc)
  # DP: monotone, consecutive tokens ~ 6P apart (>=5.6P); penalty by deviation from (dci*step)
  step=6.02*P if page!='0891' else 6.05*P
  D=SC[0].copy();bk=[]
  for a in range(1,len(toks)):
    g=toks[a][0]-toks[a-1][0];N=np.full(len(Xs),-9.);K=np.zeros(len(Xs),int)
    for off in range(int(5.6*P),int(15*P),2):
      pen=0.0015*max(0,abs(off-g*step)-6)
      c=np.full(len(Xs),-9.);c[off:]=D[:-off]-pen
      m=c>N;N[m]=c[m];K[m]=off
    bk.append(K);D=N+SC[a]
  j=int(D.argmax());pos=[j]
  for K in bk[::-1]:j=j-K[j];pos.append(j)
  pos=pos[::-1]
  res=list(row)
  for (ci,t),p,sc in zip(toks,pos,SC):
    s='';mg=[]
    for d,ch in enumerate(t):
      e=emis(r,Xs[p]+d*P,d);o=np.argsort(-e);g=ds[o[0]]
      m35=e[i35[1]]-e[i35[0]]
      if ch in '35':s+='5' if m35>0 else '3';mg.append(round(float(m35),3))
      else:s+=ch
      tot+=1
      same=(g==ch) or (g in '35' and ch in '35')
      if not same:dis+=1;print('DIS',page,ri+1,ci+1,t,'pos',d+1,'mine',ch,'ocr',g,'%.3f vs %.3f'%(e[o[0]],e[ds.index(ch)] if ch in ds else 0))
    res[ci]=s;out.append((page,ri,ci,s,mg))
  T[ri]=res
open(f'work/o{page}.txt','w').write('\n'.join(' '.join(r) for r in T))
pickle.dump(out,open(f'work/o{page}.pkl','wb'));print(page,'digits',tot,'disagree',dis)
