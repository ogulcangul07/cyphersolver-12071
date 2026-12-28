import sys,glob,collections as C
sys.stdout.reconfigure(encoding='utf8')
AL=open('work/al.txt',encoding='utf8').read();sy=open('work/sy2.txt').read().split()
R=sorted((l.split() for f in glob.glob('work/u*.out') for l in open(f)),key=lambda r:-float(r[0]))
ks=[list(map(int,r[4:])) for r in R];b=ks[0]
print('top scores',[r[0] for r in R[:8]],'same as best:',sum(k==b for k in ks))
ct=[int(x) for x in open('work/ct2.txt').read().split()[2:]];n=C.Counter(x for x in ct if x>=0)
L=lambda x:{' ':'_','L':'لا'}.get(AL[x],AL[x])
print('  '.join(f'{s}={L(b[i])}({n[i]})' for i,s in enumerate(sy)))
open('work/key2.txt','w',encoding='utf8').write('\n'.join(f'{s}\t{AL[b[i]]}' for i,s in enumerate(sy)))
