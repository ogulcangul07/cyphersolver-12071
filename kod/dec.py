import re,sys
sys.stdout.reconfigure(encoding='utf8')
AL=open('work/al.txt',encoding='utf8').read();sy=open('work/sy.txt').read().split()
best=max((l.split() for i in range(1,17) for l in open(f'work/a{i}.out')),key=lambda r:float(r[0]))
K={s:AL[int(x)].replace('L','لا') for s,x in zip(sy,best[4:])}
for p in('0892','0893','0891'):
  print('=====',p)
  for i,l in enumerate(open(f'work/o{p}.txt'),1):
    o=''
    for g in l.split():
      if re.fullmatch(r'\d{5}',g):o+=''.join(K.get(q,f'<{q}>') for q in(g[:2],g[3:]))
      else:o+=f'<{g}>'
    print(i,re.sub(' +',' ',o))
