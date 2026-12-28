import sys
sys.stdout.reconfigure(encoding='utf8')
AL=open('work/al.txt',encoding='utf8').read();sy=open('work/sy.txt').read().split()
h=open('work/ct.txt').read().split()[2:];ct=list(map(int,h))
R=sorted((l.split() for l in open(sys.argv[1])),key=lambda r:-float(r[0]))
keys=[list(map(int,r[4:])) for r in R]
for r,k in zip(R,keys):print(r[:3],'agree with best',sum(a==b for a,b in zip(k,keys[0])),''.join('_' if AL[x]==' ' else AL[x] for x in k))
print(' '.join(sy))
k=keys[0];t=''.join('?' if c<0 else AL[k[c]].replace('L','لا') for c in ct);print(t[:1800])
