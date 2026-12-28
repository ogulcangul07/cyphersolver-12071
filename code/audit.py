import re,sys,collections as C
sys.stdout.reconfigure(encoding='utf8')
AL=open('work/al.txt',encoding='utf8').read();sy=open('work/sy.txt').read().split()
best=max((l.split() for i in range(1,17) for l in open(f'work/a{i}.out')),key=lambda r:float(r[0]))
K={s:AL[int(x)] for s,x in zip(sy,best[4:])}
S=[]
for p in('0891','0892','0893'):
  for l in open(f'work/o{p}.txt'):
    for g in l.split():
      if re.fullmatch(r'\d{5}',g):S+=[(g[:2],p),(g[3:],p)]
      else:S.append(('#',p))
codes=[c for c,_ in S];cnt=C.Counter(codes)
def L(c):return {' ':'_','L':'لا'}.get(K.get(c,'?'),K.get(c,'?'))
def ctx(i,w=7):return ''.join(L(codes[j]) if codes[j]!='#' else '#' for j in range(max(0,i-w),i))+' ['+L(codes[i])+'] '+''.join(L(codes[j]) if codes[j]!='#' else '#' for j in range(i+1,min(len(codes),i+w+1)))
print('== reversal check')
seen=set()
for c in sorted(cnt,key=lambda c:-cnt[c]):
  if c=='#' or c in seen:continue
  r=c[::-1];seen|={c,r}
  a,b=L(c),L(r)
  flag='' if (a==b or c==r) else '  <-- differ' if cnt[r] else '  (reverse absent)'
  print(f'{c}:{a}({cnt[c]})  {r}:{b}({cnt[r]}){flag}')
print('== contexts for differing / rare codes')
want=[c for c in cnt if c!='#' and (cnt[c]<5 or (c[::-1] in cnt and c!=c[::-1] and L(c)!=L(c[::-1]) ))]
for c in sorted(want,key=lambda c:cnt[c]):
  idx=[i for i,x in enumerate(codes) if x==c][:6]
  print(c,cnt[c],'cur',L(c),'rev',c[::-1],L(c[::-1]),'|',' || '.join(ctx(i) for i in idx))
# middle digit as padding?
G=[g for p in('0891','0892','0893') for l in open(f'work/o{p}.txt') for g in l.split() if re.fullmatch(r'\d{5}',g)]
print('== middle digit by 2nd digit');T=C.defaultdict(C.Counter)
for g in G:T[g[1]][g[2]]+=1
for k in sorted(T):print(k,T[k].most_common(5))
T=C.defaultdict(C.Counter)
for g in G:T[g[3]][g[2]]+=1
print('== by 4th');[print(k,T[k].most_common(5)) for k in sorted(T)]
