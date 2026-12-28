import re,sys
sys.stdout.reconfigure(encoding='utf8')
K={l.split('\t')[0]:l.rstrip('\n').split('\t')[1] for l in open('work/key2.txt',encoding='utf8')}
def L(q):
  if '?' in q or not q.isdigit():return '?'
  v=K.get(''.join(sorted(q)));return '‹'+q+'›' if v is None else {' ':' ','L':'لا'}.get(v,v)
out=open('work/decryption2.txt','w',encoding='utf8')
for p in('0892','0893','0891'):
  print('=====',p,file=out)
  for i,l in enumerate(open(f'work/o{p}.txt'),1):
    s=''
    for g in l.split():
      if re.fullmatch(r'\d{5}',g):s+=L(g[:2])+L(g[3:])
      elif g=='_':s+='…'
      else:s+='⟨'+g+'⟩'
    print(f'{i:2} {s}',file=out)
out.close();print(open('work/decryption2.txt',encoding='utf8').read())
