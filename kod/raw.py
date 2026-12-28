import re,sys
sys.stdout.reconfigure(encoding='utf8')
K={l.split('\t')[0]:l.rstrip('\n').split('\t')[1] for l in open('work/key2.txt',encoding='utf8')}
def L(q):
    if '?' in q or not q.isdigit():return '?'
    v=K.get(''.join(sorted(q)));return '?' if v is None else {' ':'_','L':'لا'}.get(v,v)
for p in ('0892','0893','0891'):
    print('=====',p)
    for i,l in enumerate(open(f'work/o{p}.txt'),1):
        print(i,' '.join((g+'='+L(g[:2])+'|'+L(g[3:])) if len(g)==5 else g for g in l.split()))
