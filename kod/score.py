import json,re,sys,glob,os,collections
sys.stdout.reconfigure(encoding='utf8')
S='.'
key={};codes={}
for l in open(f'{S}/work/key2.txt',encoding='utf8'):
    c,v=l.rstrip('\n').split('\t');key[''.join(sorted(c))]=v
    if v!=' ':codes.setdefault(v,[]).append(''.join(sorted(c)))
MAP=str.maketrans({'ي':'ی','ى':'ی','ک':'ك','گ':'ك','ئ':'ء','ؤ':'و','أ':'ا','إ':'ا','آ':'ا','ة':'ه','ذ':'ز','ظ':'ط','ژ':'ز','ۀ':'ه'})
def nz(w):
    w=re.sub(r'[\u064B-\u065F\u0670\u0640\[\]\-·]','',w).translate(MAP);return w.replace('لا','L')
def dist(a,b):
    if a==b: return 0
    a,b=sorted(a),sorted(b)
    return 1 if (a[0]==b[0] or a[1]==b[1] or a[0]==b[1] or a[1]==b[0]) else 2
def cost(word,rc):
    w=nz(word)
    if len(w)!=len(rc) or not set(w)<=set(codes): return 99
    return sum(min(dist(c,r) for c in codes[ch]) for ch,r in zip(w,rc))
items=json.load(open(f'{S}/calib/items.json',encoding='utf8'))
def load(run):
    t=open(f'{S}/calib/{run}/sonuc.json',encoding='utf8').read()
    j=json.loads(t);r=j.get('result') or j.get('response') or j.get('text') or ''
    if isinstance(r,dict): a=r
    else:
        m=re.search(r'\{.*\}',r,re.S);a=json.loads(m.group(0))
    return {x['id']:x['candidates'] for x in a['answers']},j
# vocabulary baseline
voc=collections.Counter()
for p in glob.glob(f'{S}/corp/*.conllu'):
    for l in open(p,encoding='utf8'):
        if l.startswith('# text_arabic'): voc.update(nz(w) for w in l.split('=',1)[1].split())
def readwords(path):
    t=open(path,encoding='utf8').read();t=re.sub(r'<!--.*?-->','',t,flags=re.S);m=re.search(r'## Reading\s*\n(.*?)(\n## |\Z)',t,re.S)
    return [nz(w) for w in m.group(1).split() if re.fullmatch(r'[\u0621-\u06CC]+',w)]
rw={os.path.basename(p)[:-3]:readwords(p) for p in glob.glob(f'{S}/corp/aziz_*.md')+glob.glob(f'{S}/corp/af_*.md')}
def baseline(it):
    v=collections.Counter(voc)
    for d,ws in rw.items():
        if d!=it['doc']: v.update(ws)
    rc=it['codes'];best=[]
    for w,f in v.items():
        c=cost(w,rc)
        if c<=2: best.append((c,-f,w))
    best.sort();return [w for _,_,w in best[:3]]
def evaluate(ans,label):
    res=collections.defaultdict(lambda:[0,0,0,0,0])  # n,top1,top3,filtered1,baseline1
    rows=[]
    for it in items:
        k=it['kind']+('-leak' if it['leak'] else '-clean');t=nz(it['truth']);cs=[nz(c) for c in ans.get(it['id'],[])]
        r=res[k];r[0]+=1;r[1]+=bool(cs) and cs[0]==t;r[2]+=t in cs[:3]
        if it['kind']=='G':
            fc=sorted(cs[:3],key=lambda c:cost(c,it['codes']));ok=[c for c in fc if cost(c,it['codes'])<=2]
            r[3]+=bool(ok) and ok[0]==t
            b=baseline(it);r[4]+=bool(b) and b[0]==t
            rows.append((it['id'],it['kind'],it['truth'],it['shown'],cs[:3],[cost(c,it['codes']) for c in cs[:3]],b[:1]))
        else: rows.append((it['id'],it['kind'],it['truth'],it['shown'],cs[:3],None,None))
    print(label)
    for k,r in sorted(res.items()):
        print(f"  {k}: n={r[0]} top1={r[1]} top3={r[2]}"+(f" carbon+cipher-filter top1={r[3]} dictionary-baseline top1={r[4]}" if k[0]=='G' else ''))
    return rows
if __name__=='__main__':
    ans,j=load(sys.argv[1]);rows=evaluate(ans,sys.argv[1])
    if len(sys.argv)>2:
        for r in rows: print(r)
