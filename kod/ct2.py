import re,collections as C
seq=[]
for p in('0891','0892','0893'):
  for l in open(f'work/o{p}.txt'):
    for g in l.split():
      if re.fullmatch(r'\d{5}',g):seq+=[g[:2],g[3:]]
      else:seq.append(None)
  seq.append(None)
u=lambda q:None if (q is None or '0' in q) else ''.join(sorted(q))
c=C.Counter(u(q) for q in seq if u(q));sy=[q for q,n in c.most_common() if n>=2]
id={q:i for i,q in enumerate(sy)};out=[id.get(u(q),-1) if q else -1 for q in seq]
open('work/ct2.txt','w').write(f'{len(sy)} {len(out)}\n'+' '.join(map(str,out)));open('work/sy2.txt','w').write(' '.join(sy))
print(len(sy),'symbols; coverage',sum(c[q] for q in sy)/sum(c.values()))
