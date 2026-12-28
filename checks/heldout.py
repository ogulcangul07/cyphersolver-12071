"""Held-out test: key recovered from Telegram A only, applied unchanged to Telegram B.

data/runs/h*.out are the eight solver runs on Telegram A alone (data/ct_rest.txt) with a
language model built from the BOUN treebank only. The best-scoring run is used; Telegram B
played no part in choosing it.
"""
import collections as C, pathlib, random, re, sys
import numpy as np
sys.stdout.reconfigure(encoding='utf8')
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import count_words as W
R = pathlib.Path(__file__).resolve().parent.parent
D = R/'data'
AL = (D/'al.txt').read_text(encoding='utf8'); V = 34
sy = (D/'sy.txt').read_text().split()
runs = lambda k: sorted((f.read_text().split() for f in (D/'runs').glob(k+'[0-9]*.out')), key=lambda r: -float(r[0]))
H = runs('h'); hk = list(map(int, H[0][4:]))
print('Telegram A only, 8 starts, scores:', ' '.join(r[0] for r in H))

final = dict(l.split('\t') for l in (R/'solution/key2.txt').read_text(encoding='utf8').split('\n') if '\t' in l)
held = {s: AL[hk[i]] for i, s in enumerate(sy)}
groups = [g for l in (R/'transcription/o0891.txt').read_text().splitlines() for g in l.split()]
pairs = [q for g in groups if re.fullmatch(r'\d{5}', g) for q in (g[:2], g[3:])]
known = [q for q in pairs if ''.join(sorted(q)) in final]
hit = sum(held.get(q) == final[''.join(sorted(q))] for q in known)
print(f'Telegram B, two-digit codes: {hit} of {len(known)} get the same letter as in the final key ({100*hit/len(known):.1f}%)')
print('  codes in B that the A-only key lacks or reads differently:',
      ' '.join(sorted({q for q in known if held.get(q) != final[''.join(sorted(q))]})))

dk = lambda k: {q for q in set(known) if k.get(q) == final[''.join(sorted(q))]}
print(f'  different codes: {len(dk(held))} of {len(set(known))}')

def stream(key):
    """Letters of Telegram B under a key, each with the number of its two-digit code."""
    out, n = [], 0
    for g in groups:
        if re.fullmatch(r'\d{5}', g):
            for q in (g[:2], g[3:]):
                v = key(q); n += 1
                if v != ' ': out += [(c, n) for c in (v.replace('L', 'لا') if v else '?')]
        else:
            for _ in range(2 if len(g) >= 3 else 1): n += 1; out.append(('?', n))
    return out
fs = stream(lambda q: final.get(''.join(sorted(q))))
assert [c for c, _ in fs] == W.raw(('0891',)), 'transcription and decryption2.txt do not run in step'
# every word the final key reads, as the exact run of codes that spells it
words = [(W.norm(w), fs[p[0]][1], fs[p[-1]][1]) for w, p in W.main('Telegram B', 1, ('0891',))]
def count(key):
    t = stream(key)
    return sum(''.join(c for c, n in t if a <= n <= b) == w for w, a, b in words)
rng = random.Random(7); ctl = []
for _ in range(300):
    v = list(held.values()); rng.shuffle(v); q = dict(zip(held, v)); ctl.append(count(q.get))
print(f'Telegram B, words read letter for letter at their own place: {count(held.get)} of the {len(words)} that the final key gives; '
      f'300 shuffled keys: mean {np.mean(ctl):.1f}, most {max(ctl)}')
# harder control: letters are exchanged only between codes of similar frequency in Telegram B
fr = C.Counter(pairs); order = sorted(held, key=lambda q: -fr[q]); ctl = []
for _ in range(300):
    q = {}
    for i in range(0, len(order), 8):
        k = order[i:i+8]; v = [held[x] for x in k]; rng.shuffle(v); q.update(zip(k, v))
    ctl.append(count(q.get))
print(f'  300 keys shuffled only among codes of similar frequency: mean {np.mean(ctl):.1f}, most {max(ctl)}')

L = np.fromfile(D/'lm_boun.bin', np.float32).reshape((V,)*4)
c = list(map(int, (D/'ct_891.txt').read_text().split()[2:]))
def score(k):
    return float(np.mean([L[k[c[i-3]], k[c[i-2]], k[c[i-1]], k[c[i]]] for i in range(3, len(c)) if min(c[i-3:i+1]) >= 0]))
rng = random.Random(5); perm = []
for _ in range(300):
    q = hk[:]; rng.shuffle(q); perm.append(score(q))
print(f'Language score of B: A-only key {score(hk):.3f}; 300 keys with the same letters shuffled: mean {np.mean(perm):.3f}, best {max(perm):.3f}')
