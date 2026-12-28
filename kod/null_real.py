import sys,re,glob,collections
sys.path.insert(0,'tools');sys.stdout.reconfigure(encoding='utf8')
from check_real import P,fit,codes,d
MAP=str.maketrans({'ي':'ی','ى':'ی','ک':'ك','گ':'ك','ئ':'ء','ؤ':'و','أ':'ا','إ':'ا','آ':'ا','ة':'ه','ذ':'ز','ظ':'ط','ژ':'ز'})
toks=[]
for p in glob.glob('corp/*.conllu'):
    for l in open(p,encoding='utf8'):
        if l.startswith('# text_arabic'):
            toks+= [w for w in (re.sub(r'[^\u0621-\u06CC]','',w.translate(MAP)).replace('لا','L') for w in l.split('=',1)[1].split()) if w]
txt=''.join(toks);starts=[];n=0
for w in toks: starts.append(n);n+=len(w)
print(len(toks),'corpus words')
for k,(g,t) in P.items():
    s=t.replace('لا','L').rstrip('_');off=0
    q=[x for y in g.split() for x in (y[:2],y[3:])][:len(s)]
    if k=='R06': s=s[1:];q=q[1:]
    if k=='R12': s=s[1:];q=q[1:]
    if k=='R15': s=s[1:];q=q[1:]
    if k=='R02': s=s[:-1];q=q[:-1]
    tab=[{ch:d(x,ch) for ch in set(txt)} for x in q]
    ours=sum(d(a,b) for a,b in zip(q,s));hits=collections.Counter()
    for a in starts:
        c=0
        for i,ch in enumerate(txt[a:a+len(s)]):
            c+=tab[i][ch]
            if c>ours:break
        else: hits[txt[a:a+len(s)]]+=1
    hits.pop(s,None)
    print(k,s,'cost',ours,'other corpus strings fitting as well:',len(hits),[h for h,_ in hits.most_common(6)])
