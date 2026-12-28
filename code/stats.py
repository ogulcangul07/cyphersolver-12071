import re,collections as C,sys
def load(f):
  return [l.split() for l in open(f)]
P={p:load(f'work/t0{p}.txt') for p in('891','892','893')}
for p,L in P.items():print(p,len(L),[len(r) for r in L])
G=[g.replace('5','3') for L in P.values() for r in L for g in r if re.fullmatch(r'\d{5}',g)]
print('full groups',len(G))
for i in range(5):print(i+1,sorted(C.Counter(g[i] for g in G).items()))
import math
def ic(x):
  c=C.Counter(x);n=len(x);return sum(v*(v-1) for v in c.values())/n/(n-1)
def H(x):
  c=C.Counter(x);n=len(x);return -sum(v/n*math.log2(v/n) for v in c.values())
for n,(a,b) in {'12':(0,1),'23':(1,2),'34':(2,3),'45':(3,4),'13':(0,2),'24':(1,3)}.items():
  x=[g[a]+g[b] for g in G];print(n,'kinds',len(set(x)),'IC %.4f H2 %.2f indep %.2f'%(ic(x),H(x),H([g[a] for g in G])+H([g[b] for g in G])))
A=C.Counter(g[:2] for g in G);B=C.Counter(g[3:] for g in G)
print(A.most_common(45));print(B.most_common(45))
