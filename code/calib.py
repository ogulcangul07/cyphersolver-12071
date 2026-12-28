import re,json,random,sys,glob,os
sys.stdout.reconfigure(encoding='utf8')
S='.'
key={};codes={}
for l in open(f'{S}/work/key2.txt',encoding='utf8'):
    c,v=l.rstrip('\n').split('\t');key[''.join(sorted(c))]=v
    if v!=' ':codes.setdefault(v,[]).append(c)
ALPH=set(codes)
def norm(w): return w.replace('لا','L')
def reading(path):
    t=open(path,encoding='utf8').read();t=re.sub(r'<!--.*?-->','',t,flags=re.S);m=re.search(r'## Reading\s*\n(.*?)(\n## |\Z)',t,re.S);return m.group(1).split()
docs={os.path.basename(p)[:-3]:reading(p) for p in sorted(glob.glob(f'{S}/corp/aziz_*.md')+glob.glob(f'{S}/corp/af_*.md'))}
def clean(w): return re.fullmatch(r'[\u0621-\u06CC]+',w) and len(norm(w))>=3 and set(norm(w))<=ALPH
rnd=random.Random(1921)
cands=[(d,i) for d,ws in docs.items() for i,w in enumerate(ws) if clean(w)]
rnd.shuffle(cands)
items=[];used={}
for d,i in cands:
    if any(abs(i-j)<11 for j in used.get(d,[])): continue
    used.setdefault(d,[]).append(i);items.append((d,i))
    if len(items)==48:break
print({d:len(v) for d,v in used.items()},len(items))
def garble(w,nerr):
    L=norm(w);cs=[rnd.choice(codes[ch]) for ch in L]
    for _ in range(100):
        rc=list(cs);pos=rnd.sample(range(len(L)),nerr)
        for p in pos:
            c=list(rc[p]);k=rnd.randrange(2);c[k]=str(rnd.choice([x for x in '123456789' if x!=c[k]]));rc[p]=''.join(c)
        out=[key.get(''.join(sorted(c)),'?') for c in rc]
        if ' ' in out or any(out[p]==L[p] for p in pos): continue
        return rc,''.join(out).replace('L','لا')
    raise Exception
out=[];pub=[]
for n,(d,i) in enumerate(items):
    ws=docs[d];w=ws[i];kind='G' if n<36 else 'M'
    ctxL=' '.join(ws[max(0,i-12):i]);ctxR=' '.join(ws[i+1:i+13])
    if kind=='G':
        rc,g=garble(w,2 if n%4==3 else 1);tgt=f'⟦{g}⟧'
    else: rc=None;tgt='⟦…⟧'
    iid=f'q{n+1:02d}'
    out.append(dict(id=iid,pos=i,doc=d,kind=kind,truth=w,codes=rc,shown=tgt))
    pub.append(f'{iid}: {ctxL} {tgt} {ctxR}')
for a in out: a['leak']=any(b is not a and b['doc']==a['doc'] and abs(a['pos']-b['pos'])<=12 for b in out)
json.dump(out,open(f'{S}/calib/items.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
open(f'{S}/calib/items_pub.txt','w',encoding='utf8').write('\n\n'.join(pub))
print(len(pub));print(pub[0]);print(pub[-1])
