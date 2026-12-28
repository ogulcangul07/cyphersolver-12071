import pickle,collections as C,numpy as np,re
O=[]
for p in('0891','0892','0893'):O+=pickle.load(open(f'work/o{p}.pkl','rb'))
# map margins
D=C.defaultdict(list);mid=[];pairs=[]
for pg,ri,ci,s,mg in O:
  it=iter(mg);m=[next(it) if ch in '35' else None for ch in s]
  for a in(0,3):
    q=s[a:a+2];key=q.replace('5','3');pairs.append(q)
    D[key].append(tuple(m[a:a+2]))
  if m[2] is not None:mid.append(m[2])
allm=[x for v in D.values() for t in v for x in t if x is not None]
print('all margins hist',np.histogram(allm,20)[0].tolist(),np.histogram(allm,20)[1].round(2).tolist())
print('middle digit 3/5 margin hist',np.histogram(mid,20,(-.3,.3))[0].tolist())
for k,v in sorted(D.items(),key=lambda x:-len(x[1])):
  if '3' in k and len(v)>=8:
    for i in(0,1):
      if k[i]=='3':
        h=np.histogram([t[i] for t in v],[-9,-.15,-.1,-.06,-.03,0,.03,.06,.1,.15,9])[0]
        print(k,'digit',i+1,'n',len(v),h.tolist())
c=C.Counter(pairs);print(len(c),c.most_common(70))
mc=C.Counter(s[2] for *_,s,_ in O);print('mid',mc)
