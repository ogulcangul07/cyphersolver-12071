"""Apply solution/key2.txt to transcription/o*.txt and compare with solution/decryption2.txt."""
import re, sys, pathlib
sys.stdout.reconfigure(encoding='utf8')
R = pathlib.Path(__file__).resolve().parent.parent
K = dict(l.split('\t') for l in (R/'solution/key2.txt').read_text(encoding='utf8').split('\n') if '\t' in l)

def letter(q):
    if '?' in q or not q.isdigit(): return '?'
    v = K.get(''.join(sorted(q)))
    return '‹'+q+'›' if v is None else v.replace('L', 'لا')

def run():
    out = []
    for p in ('0892', '0893', '0891'):
        out.append(f'===== {p}')
        for i, line in enumerate((R/f'transcription/o{p}.txt').read_text().splitlines(), 1):
            s = ''
            for g in line.split():
                if re.fullmatch(r'\d{5}', g): s += letter(g[:2])+letter(g[3:])
                else: s += '…' if g == '_' else '⟨'+g+'⟩'
            out.append(f'{i:2} {s}')
    return '\n'.join(out)+'\n'

if __name__ == '__main__':
    same = run() == (R/'solution/decryption2.txt').read_text(encoding='utf8')
    print('replay identical to decryption2.txt:', same)
    sys.exit(not same)
