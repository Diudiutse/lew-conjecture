import json,subprocess
for k in [11,12]:
    row=json.load(open(f'contacts{k}.json'))
    assert {(i,j) for i,j,T in row}=={(i,j) for j in range(1,k+1) for i in range(1,min(j,k+1-j)+1)}
    assert all(len(T)==13 and max(T)<=151 for i,j,T in row)
    subprocess.run(['node','contacts.js',str(k)],check=True)
