from pathlib import Path
import csv,json
root=Path(__file__).resolve().parent
def table(f):return list(csv.reader((root/f).open(encoding='utf-8-sig')))[1:]
data={}
for k,deps,file,caption,s in table('ledger.csv'):
    body=(root/file).read_text('utf8').split('## '+k+' ',1)[1].split('\n## ',1)[0].strip()
    data[k]=[caption,s+' / '+file,deps.split(),file,body]
data['External:3.1']=['Graph Laplacian partial sums','Kothari–Tudose, Theorem 3.1',[],'https://arxiv.org/pdf/2606.12197','For the precise use of this external theorem see Graph.']
data['Graph'][2].append('External:3.1')
for k,targets,entry,deps,log,h,n,band in table('certificates.csv'):
    key='C:'+k
    data[key]=[entry,'Computational certificate',[],entry,'Log SHA-256\n'+h+'\n\nInputs\n'+deps.replace(' ','\n')+('\n\nRank / first dimension / last dimension\n'+band+'\nOuter intervals '+n if n else '')]
    for v in targets.split():data[v][2].append(key)
for k in data:
    assert all(t in data for t in data[k][2])
    data[k].append([t for t in data if k in data[t][2]])
html="""<!doctype html><html lang=en><meta charset=utf-8><meta name=viewport content="width=device-width, initial-scale=1"><title>Lew 1.5 · Proof dependencies</title>
<style>
*{box-sizing:border-box}body{margin:0;background:#f4f5f1;color:#162e31;font:16px/1.65 system-ui,sans-serif}header{padding:20px 4vw;background:#133b3d;color:white;display:flex;justify-content:space-between;flex-wrap:wrap;gap:12px}input{padding:10px;width:310px;max-width:88vw;border:0;border-radius:5px;font-size:16px}main{max-width:1200px;margin:auto;padding:24px}article{background:white;padding:25px;border-radius:12px;border:1px solid #dde6e3}a{color:#006a65}nav a,#results a{display:inline-block;margin:4px;padding:7px 11px;background:#e0ece8;border-radius:6px;text-decoration:none}nav a.c,#results a.c{background:#dfebf8;color:#184370}a:hover{outline:2px solid #ad793b}h1{font-size:24px;margin:5px 0}h2{font-size:16px;margin:18px 0 6px}pre{white-space:pre-wrap;overflow-wrap:anywhere;font:16px/1.9 system-ui,sans-serif}small{color:#547072}header a{color:#fff}#results{max-height:34vh;overflow:auto}p{margin:6px 0}summary{cursor:pointer}</style>
<header><div><b>Lew 1.5  Proof dependencies</b>  <a href="#Lew">Main theorem</a><br>COUNT proof steps  CERT certificates  1 external theorem</div><input id="search" placeholder="Search by ID, statement or file"></header>
<main><div id="results"></div><nav id="before"></nav><article><small id="src"></small><h1 id="head"></h1><p id="links"></p><pre id="proof"></pre></article><nav id="after"></nav><details><summary id="all"></summary><nav id="anc"></nav></details></main>
<script>
const data=PAYLOAD;
const el=id=>document.getElementById(id);
function link(id,text){let a=document.createElement('a');a.textContent=text;a.href=id;return a}
function show(id,list,title=''){let d=el(id);d.replaceChildren();if(title){let h=document.createElement('h2');h.textContent=title;d.append(h)}
for(let k of list){let a=link('#'+k,k+' · '+data[k][0]);if(k.startsWith('C:'))a.className='c';d.append(a)}}
function render(){let k=location.hash.slice(1);if(!Object.hasOwn(data,k))k='Lew';
let [t,s,p,f,b,n]=data[k];el('head').textContent=k+'  '+t;el('src').textContent=s;el('proof').textContent=b;el('links').replaceChildren(link(f,'Open '+f));
if(k.startsWith('C:'))el('links').append('  ',link('logs/'+(k==='C:com3'?'case_com3':k.slice(2))+'.json','View log'));
show('before',p,'Prerequisites');show('after',n,'Used by');const seen=new Set;
function walk(x){for(let j of data[x][2])if(!seen.has(j)){seen.add(j);walk(j)}}walk(k);
el('all').textContent='All prerequisites ('+seen.size+')';show('anc',Object.keys(data).filter(j=>seen.has(j)));el('search').value='';show('results',[]);scrollTo(0,0)}
el('search').oninput=e=>{let q=e.target.value.trim().toLowerCase();show('results',q?Object.keys(data).filter(k=>[k,...data[k].slice(0,2)].join(' ').toLowerCase().includes(q)):[])};window.onhashchange=render;render();
</script></html>"""
(root/'graph.html').write_text(html.replace('COUNT',str(len(table('ledger.csv')))).replace('CERT',str(len(table('certificates.csv')))).replace('PAYLOAD',json.dumps(data,ensure_ascii=False).replace('<',r'\u003c')), 'utf8')
