import re,sys,collections as C
sys.stdout.reconfigure(encoding='utf8')
K={l.split('\t')[0]:l.rstrip('\n').split('\t')[1] for l in open('work/key2.txt',encoding='utf8')}
seq=[]
for p in('0891','0892','0893'):
  for l in open(f'work/o{p}.txt'):
    for g in l.split():
      seq+=[g[:2],g[3:]] if re.fullmatch(r'\d{5}',g) else ['#']
  seq.append('#')
u=lambda q:''.join(sorted(q))
def L(q):
  if q=='#':return '#'
  v=K.get(u(q),'?');return {' ':'_','L':'لا'}.get(v,v)
want=sys.argv[1].split(',')
for w in want:
  idx=[i for i,q in enumerate(seq) if q!='#' and u(q)==w]
  print(f'== {w}={L(w)} n={len(idx)}')
  for i in idx[:14]:print('   ',seq[i],''.join(L(q) for q in seq[max(0,i-9):i]),'['+L(seq[i])+']',''.join(L(q) for q in seq[i+1:i+10]))
