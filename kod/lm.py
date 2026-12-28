import re,glob,collections as C,numpy as np,sys
sys.stdout.reconfigure(encoding='utf8')
AL=' ابپتثجچحخدذرزژسشصضطظعغفقكلمنوهیءL'
def nrm(t):
  t=t.replace('\u200c','').replace('\u200d','')
  t=re.sub('[\u064b-\u065f\u0670\u0640]','',t)
  for a,b in(('آ','ا'),('أ','ا'),('إ','ا'),('ٱ','ا'),('ي','ی'),('ى','ی'),('ئ','ء'),('ؤ','و'),('ک','ك'),('گ','ك'),('ڭ','ك'),('ڬ','ك'),('ة','ه'),('ۀ','ه'),('ە','ه'),('ہ','ه'),('ھ','ه')):t=t.replace(a,b)
  t=t.replace('لا','L');t=re.sub('[^'+AL[1:]+']+',' ',t);return re.sub(' +',' ',t)
txt=[]
for f in glob.glob('corp/BOUN*.conllu'):
  for l in open(f,encoding='utf8'):
    if l.startswith('# text_arabic ='):txt.append(nrm(l.split('=',1)[1]))
dip=[]
for f in glob.glob('corp/aziz_9*.md')+glob.glob('corp/af_*.md'):
  s=open(f,encoding='utf8').read().split('## Reading')[1].split('\n##')[0]
  s=re.sub('<!--.*?-->','',s,flags=re.S);s=re.sub(r'\[\.\.\.[^\]]*\]|\[…\]','  ',s);s=s.replace('[-]','').replace('[','').replace(']','').replace('·','').replace('?','')
  dip.append(nrm(s))
print('BOUN chars',sum(map(len,txt)),'diplomatic',sum(map(len,dip)))
ix={c:i for i,c in enumerate(AL)};V=len(AL)
def build(tx,wt):
  cn=[np.zeros((V,)*k) for k in(1,2,3,4)]
  for T,w in zip(tx,wt):
    for t in T:
      a=[ix[c] for c in (' '+t.strip()+' ')]
      for i in range(len(a)):
        for k in range(1,5):
          if i-k+1>=0:cn[k-1][tuple(a[i-k+1:i+1])]+=w
  p=(cn[0]+.5)/(cn[0]+.5).sum()
  for k in(1,2,3):
    c=cn[k];n=c.sum(-1,keepdims=True);t=(c>0).sum(-1,keepdims=True);lam=n/(n+t+1e-9)
    ml=c/np.maximum(n,1e-9);p=lam*ml+(1-lam)*np.broadcast_to(p,c.shape)
  return np.log(p).astype(np.float32),cn[0]
if __name__=='__main__':
  L,u=build([txt,dip],[1,1]);L.tofile('work/lm.bin');open('work/al.txt','w',encoding='utf8').write(AL)
  L2,_=build([txt],[1]);L2.tofile('work/lm_boun.bin')
  (u/u.sum()).astype(np.float32).tofile('work/uni.bin')
  # ciphertext to ids
  S=[]
  for p in('0891','0892','0893'):
    for l in open(f'work/o{p}.txt'):S+=l.split()+([] )
    S.append('BREAK')
  seq=[]
  for g in S:
    if re.fullmatch(r'\d{5}',g):seq+=[g[:2],g[3:]]
    else:seq.append(None)
  c=C.Counter(q for q in seq if q);sy=[q for q,n in c.most_common() if n>=5]
  print('symbols>=5',len(sy),'coverage',sum(c[q] for q in sy)/sum(c.values()))
  id={q:i for i,q in enumerate(sy)}
  out=[id.get(q,-1) if q else -1 for q in seq]
  open('work/ct.txt','w').write(f'{len(sy)} {len(out)}\n'+' '.join(map(str,out)));open('work/sy.txt','w').write(' '.join(sy))
