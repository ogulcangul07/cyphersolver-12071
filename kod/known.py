import re,random,collections as C,csv
import numpy as np
S=[]
for p in('0891','0892','0893'):
  for l in open(f'work/o{p}.txt'):S+=l.split()
G=[g for g in S if re.fullmatch(r'\d{5}',g)]
pairs=[q for g in G for q in(g[:2],g[3:])]
az=[l.split('\t')[0] for l in open('corp/aziz_key.tsv',encoding='utf8') if l[:2].isdigit()]
div=['22','64','73','86']
c=C.Counter(pairs)
print('aziz: coverage %.3f'%(sum(c[q] for q in az)/len(pairs)),'dividers share %.3f'%(sum(c[q] for q in div)/len(pairs)),'(in 1922 ~0.16)')
# same with 1922 grouping (12)(34)5
p2=[q for g in G for q in(g[:2],g[2:4])];c2=C.Counter(p2)
print('aziz grouping 12/34: coverage %.3f'%(sum(c2[q] for q in az)/len(p2)),'dividers %.3f'%(sum(c2[q] for q in div)/len(p2)))
kb=[l.split('\t')[0] for l in open('key_B.tsv',encoding='utf8') if l[:3].isdigit()]
st=''.join(G);cnt=C.Counter(st);rng=random.Random(1)
for off in(0,1,2):
  t=[st[i:i+3] for i in range(off,len(st)-2,3)];h=sum(x in set(kb) for x in t)/len(t)
  z=[]
  for _ in range(500):
    pm=[rng.sample(range(10),10) for _ in range(3)] # relabel digits per position within key
    ks={''.join(rng.choice(st) for _ in range(3)) for _ in range(len(kb))};z.append(sum(x in ks for x in t)/len(t))
  print('key B, stream in threes, offset',off,'hit %.3f'%h,'random keys mean %.3f max %.3f'%(np.mean(z),max(z)))
for a,b in((0,3),(1,4),(2,5)):
  t=[g[a:b] for g in G];print('key B on digits',a+1,'-',b,'hit %.3f'%(sum(x in set(kb) for x in t)/len(t)))
