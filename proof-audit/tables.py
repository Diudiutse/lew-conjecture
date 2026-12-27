import json,subprocess
from omit import gap
for k,start in [(11,17),(12,19)]:
    rows=json.load(open(f'schur{k}.json'))
    assert len(rows)==55-start
    for i,(r,t,L) in enumerate(rows,start):
        assert i==r and len(L)==r and (t<=5 or gap(k,r,t-1)>=0) and min(L)>=t and max(L)<=181
    subprocess.run(['node','multischur.js',str(k)],check=True)
