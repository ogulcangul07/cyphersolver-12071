import sys,re,json,random
sys.stdout.reconfigure(encoding='utf8')
codes={}
for l in open('work/key2.txt',encoding='utf8'):
    c,v=l.rstrip('\n').split('\t');codes.setdefault('_' if v==' ' else v,[]).append(c)
def d(q,ch):
    return min(sum(a!=b and a!='?' for a,b in zip(q,x)) for c in codes.get(ch,['00']) for x in (c,c[::-1]))
def fit(groups,text):
    s=text.replace('لا','L');q=[x for g in groups.split() for x in (g[:2],g[3:])]
    if len(s)!=len(q):return None
    k=[d(a,b) for a,b in zip(q,s)];return sum(k),sum(x.count('?')<2 for x in q),sum(1 for x in q if x=='??'),k
P={ # id: (groups, reading; _ = word divider)
'R01':('13624 639??','ایدن'),
'R02':('????? ?41?? 91316 24367','حدودلریق'),
'R03':('283?8 1???9 16324 59624','فكرلرینی'),
'R04':('13624 25678 56614 78929 58624 35678','ایستدوكمزیپك'),
'R06':('59313 55242 16941 33??? 2867? 37826 13652 59642','ناءیروجهمقتضاسنی'),
'R07':('26358 13171','بزه_'),
'R08':('16324 59127','رینه'),
'R09':('18314 25917','روس_'),
'R10':('67313 16313 89131 59171','قاراخان_'),
'R11':('1???? 18593 65659 13659 31316 33613 46313','طرفندنانورپاشا'),
'R12':('13615 87313 29373 24317','احكومتی_'),
'R13':('15311 2313? 1????','اطهار_'),
'R14':('36941 16313 59678','بورانك'),
'R15':('24322 13737 13624 29646','یزاتایمش'),
'R16':('?7314 19324 51161','قومیسر'),
'R17':('29699 13656 59673','مخادنت')}
if __name__=='__main__':
    json.dump({k:v[1] for k,v in P.items()},open('real/opus.json','w',encoding='utf8'),ensure_ascii=False)
    for k,(g,t) in P.items():print(k,t,fit(g,t))
