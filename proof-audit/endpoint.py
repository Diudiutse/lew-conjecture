from pathlib import Path
from schedules import schedule, check_windows
import json
from fractions import Fraction as F
root=Path(__file__).resolve().parent
bands={}
def add(name,k,n,cap):
    bands.setdefault(name,[]).append((k,n,cap))
add("group23",23,47,47)
add("sm23_44",23,44,46)
add("sm23_42",23,42,43)
for n in (42,41,40,39):add("sync22",22,n,47 if n==42 else n)
for k,r in enumerate([46,47,48,48,49,50,51,52,53],13):
    add("sync"+str(13+3*((k-13)//3)),k,40 if k<=19 else 42,r)
add('match',21,37,41)
for k,n,r in [(20,37,41),(20,35,36),(19,36,39),(19,34,35)]:
    add(f'm{k}_{n}_{r}',k,n,r)
for k in range(13,20):
    name=['sm13_34']*3+['sm16_34']*2+['sm18_33','sm19_33']
    add(name[k-13],k,34 if k<=16 else 33,33 if k==19 else 39)
    n=33 if k<=16 else 32
    add('compact'+str(k) if k<19 else 'ref19',k,n,n)
for k,n,r in [(18,31,31),(17,31,31),(17,30,30),(16,31,32),(16,30,30),(13,32,32),(14,31,32),(15,31,32)]:
    add(f'du{k}_{n}',k,n,r)
for k in (13,14,15):
    for n in ([31,30] if k==13 else [30,29]):add(f'rw{k}_{n}',k,n,max(n,30))
for k,n,r in [(13,29,29),(14,28,28),(15,28,28),(15,27,27),(15,26,26),(14,25,27),(14,24,24),(13,24,28)]:
    add(f'mix{k}_{n}',k,n,r)
def check(name,items):
    rec=json.loads((root/'logs'/(name+'.json')).read_text('utf8'))
    assert rec['exit']==0
    lines=[line.split() for line in rec['stdout'].splitlines() if line.strip()]
    calls=schedule(root/(name+".py"))
    assert len(calls)==len(lines),name
    pos=0
    for k,n,r in items:
        g=F(k-1,k)
        for end,j in zip([97,99,100,101,103,110,123,135,150,175,200,0],[210,205,202,207,210,205,213,226,248,251,262,260]):
            p=0
            while p<1:
                a,b,c,d,e,f,x,y,count=map(F,lines[pos])
                assert (a,b,c,d,e,f,x)==(k,F(n,k),g,F(end,100),100,j,p) and p<y<=1 and count>0 and count.denominator==1,(name,pos,lines[pos])
                assert k<=n<=r and tuple(calls[pos])==(a,b,c,d,e,f,r,x,y),(name,pos,r,calls[pos])
                p=y;pos+=1
            g=F(end,100)
    assert pos==len(lines)
    return pos
if __name__=='__main__':
    assert __debug__
    print(check_windows(bands),"distinct rank-dimension pairs")
    total=0
    for name,items in bands.items():
        total+=check(name,items)
    print(len(bands),sum(map(len,bands.values())),total)
