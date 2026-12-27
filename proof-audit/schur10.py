import json,subprocess
from omit import gap
rows=json.load(open('schur10.json'))
assert len(rows)==15
for i,(r,t,L) in enumerate(rows,16):
    assert r==i and len(L)==r and gap(10,r,t-1)>=0 and min(L)>=t
subprocess.run(['node','schur10.js'],check=True)
