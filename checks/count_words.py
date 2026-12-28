"""Count the words that follow from the key alone.

Aligns the Ottoman reading with the uncorrected decryption. A word counts as read only if
(1) it has no bracket in the reading and (2) every letter of it stands in the raw output,
in order and with nothing in between. Spaces are ignored on both sides, because the cipher often
leaves them out. Prints every place where the two disagree.
"""
import re, sys, pathlib
sys.stdout.reconfigure(encoding='utf8')
R = pathlib.Path(__file__).resolve().parent.parent
norm = lambda s: s.replace('آ', 'اء').replace('أ', 'اء').replace('ئ', 'ء').replace('\u200c', '')

def raw(frames):
    out = []
    t = (R/'solution/decryption2.txt').read_text(encoding='utf8')
    for part in re.split(r'=+ (?=\d{4})', t):
        if part[:4] in frames:
            for line in part.split('\n')[1:]:
                line = re.sub(r'^ ?\d+ ', '', line)
                for m in re.finditer(r'‹..›|⟨[^⟩]*⟩|…|.', line):
                    g = m.group()
                    if g == ' ': continue
                    if g[0] == '⟨': out += ['?']*(2 if len(g) >= 5 else 1)   # 3 digits or more: two letters
                    else: out.append('?' if len(g) > 1 or g == '…' else g)
    return out

def words(which):
    t = (R/'solution/reading_12071.md').read_text(encoding='utf8')
    t = [s for s in re.findall(r'### [^\n]*(?:Osmanlı|Ottoman)[^\n]*\n(.*?)\n### ', t, re.S)][which]
    t = re.sub(r'/…/', ' ', t)
    assert not re.search(r'[^\s(]\[\.\.\. \d+\]|\[\.\.\. \d+\][^\s.,،؛)]', t), 'a fragment joined to [... N] would count as a word: write [...]'
    t = re.sub(r'\[\.\.\. (\d+)\]', lambda m: ' '+' '.join(['[@]']*int(m.group(1)))+' ', t)
    # a bracket can span a space: close and reopen it so each word keeps its own mark
    o, inside = '', False
    for ch in t:
        if ch == '[': inside = True
        elif ch == ']': inside = False
        elif ch.isspace() and inside: o += '] ['; continue
        o += ch
    return [w for w in (re.sub(r'[،.,؛:؟"“”]', '', x) for x in o.replace('[@]', ' [@] ').split()) if re.sub(r'[\[\]-]', '', w)]

def main(name, which, frames):
    W, r = words(which), raw(frames)
    q = []                                   # (letter, bracketed, word index)
    for i, w in enumerate(W):
        b = False
        for ch in norm(w):
            if ch == '[': b = True
            elif ch == ']': b = False
            elif ch not in '?-': q.append(('*' if ch == '@' else ch, b, i))
    n, m = len(q), len(r)
    INF = 10**9
    D = [[0]*(m+1) for _ in range(n+1)]
    for i in range(1, n+1): D[i][0] = D[i-1][0]+(1 if q[i-1][1] else 4)
    for j in range(1, m+1): D[0][j] = D[0][j-1]+2
    def sub(a, c): return 0 if a[0] == c else (1 if a[1] or c == '?' else 5)
    for i in range(1, n+1):
        for j in range(1, m+1):
            D[i][j] = min(D[i-1][j-1]+sub(q[i-1], r[j-1]), D[i-1][j]+(1 if q[i-1][1] else 4), D[i][j-1]+2)
    i, j, al = n, m, []
    while i or j:
        if i and j and D[i][j] == D[i-1][j-1]+sub(q[i-1], r[j-1]): al.append((i-1, j-1)); i -= 1; j -= 1
        elif i and D[i][j] == D[i-1][j]+(1 if q[i-1][1] else 4): al.append((i-1, None)); i -= 1
        else: al.append((None, j-1)); j -= 1
    al.reverse()
    pos = {a: b for a, b in al if a is not None}
    good, bad, loose, where = 0, [], [], []
    for k, w in enumerate(W):
        idx = [x for x in range(n) if q[x][2] == k]
        br = '[' in w or '?' in w
        p = [pos[x] for x in idx]
        got = [y for y in p if y is not None]
        span = ''.join(r[min(got):max(got)+1]) if got else '-'
        if norm(w) in span and len(span) > len(norm(w)):   # same letter twice, equal cost: take the unbroken run
            f = min(got)+span.find(norm(w)); p = list(range(f, f+len(norm(w))))
        exact = all(y is not None and r[y] == q[x][0] for x, y in zip(idx, p)) and all(b-a == 1 for a, b in zip(p, p[1:]))
        if not br and exact: good += 1; where.append((w, p))
        elif not br: bad.append((w, span))
        # letters outside brackets must stand in the raw output too
        if br and '?' not in w and any(not q[x][1] and (y is None or r[y] not in (q[x][0], '?')) for x, y in zip(idx, p)): loose.append((w, span))
    extra = []
    for t, (a, b) in enumerate(al):
        if a is None:
            prev = next((q[x][2] for x, _ in reversed(al[:t]) if x is not None), 0)
            extra.append(f'{r[b]} after {W[prev]}')
    holes = sum('[' in w or '?' in w for w in W)
    print(f'{name}: {len(W)} words, {holes} marked, {good} letter for letter from the key alone ({100*good/len(W):.1f}%)')
    print('  unmarked but not exact:', bad)
    print('  marked, but a letter outside the brackets is not in the raw output:', loose)
    print('  raw letters not in the reading:', extra)
    return where                             # exact words with their positions in the raw output

if __name__ == '__main__':
    main('Telegram A', 0, ('0892', '0893'))
    main('Telegram B', 1, ('0891',))
