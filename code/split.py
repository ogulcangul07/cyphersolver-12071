h=open('work/ct.txt').read().split();K=h[0];c=list(map(int,h[2:]))
n1=sum(2 if __import__('re').fullmatch(r'\d{5}',g) else 1 for l in open('work/o0891.txt') for g in l.split())+1
open('work/ct_rest.txt','w').write(f'{K} {len(c)-n1}\n'+' '.join(map(str,c[n1:])));open('work/ct_891.txt','w').write(f'{K} {n1}\n'+' '.join(map(str,c[:n1])))
