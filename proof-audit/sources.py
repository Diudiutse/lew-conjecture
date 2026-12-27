from pathlib import Path
import ast,re,json
from hashlib import sha256
from functools import cache
root=Path(__file__).resolve().parent
def sha(p):return sha256(p.read_bytes()).hexdigest()
@cache
def direct(p):
    src=p.read_text('utf-8-sig')
    deps=set()
    if p.suffix=='.py':
        for n in ast.walk(ast.parse(src)):
            for m in ([n.module] if isinstance(n,ast.ImportFrom) else [i.name for i in n.names] if isinstance(n,ast.Import) else []):
                if m and (root/(m+'.py')).exists():deps.add(root/(m+'.py'))
    for f in re.findall(r"['\"](?:\./)?([\w-]+\.(?:js|py|json))['\"]",src):
        if (root/f).exists():deps.add(root/f)
    if p.suffix=='.js':
        for f in re.findall(r"""require\(['"]\./(\w+)['"]\)""",src):deps.add(root/(f+'.js'))
    if p.name in ('contacts.py','contacts.js','tables.py','multischur.js'):
        key='contacts' if p.stem=='contacts' else 'schur'
        deps.update(root/(key+str(k)+'.json') for k in (11,12))
    return deps-{p}
def closure(p):
    seen=set();stack=[p]
    while stack:
        q=stack.pop()
        if q in seen:continue
        stack+=list(direct(q))
        seen.add(q)
    return seen
if __name__=='__main__':
    used=set()
    for f in sorted((root/'logs').glob('*.json')):
        rec=json.loads(f.read_text('utf-8-sig'))
        p=root/rec['file']
        if rec['exit']!=0 or not p.exists() or sha(p)!=rec['sha256']:
            print('reject',p.name,rec['exit']);continue
        deps=closure(p);used|=deps
        changed=[q.name for q in deps if q.stat().st_mtime>f.stat().st_mtime]
        if changed:print('later',p.name,*changed)
    print('unused',*(f.name for f in sorted(root.iterdir()) if f.suffix in ('.py','.js','.json') and f not in used))
