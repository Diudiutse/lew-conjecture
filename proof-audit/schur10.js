'use strict'
const rows=require('./schur10.json'),assert=require('node:assert')
const {floor,min,max,ceil,sqrt}=Math,Q=32,K=320,C=j=>j*(j-1)/2
function cell(z,s){
 let l=1
 while(l<10&&C(l+1)<=s)l++
 let data=[]
 for(let v=0;v<32;v++){
  if(v>z+1||10*(v+1)<z)continue
  let D=9*(z+1)*(319-z)-max(0,10*v-z-1)**2
  if(D<=0)continue
  let val=10000
  for(let x=z;x<=z+1;x++){
   let a=floor(x/32),B=32*C(a+1)+(9-a)*x
   let y=B-a*x+32*C(a+1)+s*max(0,32-x)
   if(z+1<=32*l){
     let t=32*s-ceil((s+C(l))*x/l)
     for(let j=0;j<l;j++)t=min(t,32*s-j*x-(s-C(j+1))*(v+1))
     y=max(y,B+t)
   }
   val=min(val,y)
  }
  let E=1+floor(90*val*val/(4*D))
  data.push([E,val*val])
 }
 data.sort((a,b)=>a[0]-b[0])
 return data.filter(([e,w],i)=>data.slice(0,i).every(x=>x[1]>w))
}
const table=new Map(),mem=new Map()
function size(n){return n>=45?45:n>=30?30:min(21,n)}
function transfer(a,b,n,e){
 let s=size(n),t=size(a+10),id=(((a*150+b)*50+s)*22000+e)
 if(mem.has(id))return mem.get(id)
 const A=[0,1,2,3].map(()=>new Int32Array(K+1).fill(1000000))
 for(let u=0;u<K;u++){
    let z=min(u,K-u-1),d=u<160?s:t,idx=d*160+z
    if(!table.has(idx))table.set(idx,cell(z,d))
    let v=Infinity
    for(let [m,w] of table.get(idx)){if(m>e)break;v=w}
    if(v>=e*1024*(a?min(a,b):b))continue
    let F=floor(v/(8*e)),i=u+1-ceil(F/16)
    if(i<0||F>16*(320-u))continue
    A[0][i]=min(A[0][i],16*u+F)
    A[1][i]=min(A[1][i],12*u+floor(9*F/4))
    A[2][i]=min(A[2][i],4*F)
    A[3][i]=min(A[3][i],9*F-48*(u+1))
 }
 let p=1e6,q=p,r=p,o=p,ret=new Uint16Array(321)
 for(let i=320;i>=0;i--){
   p=min(p,A[0][i]);q=min(q,A[1][i]);r=min(r,A[2][i]);o=min(o,A[3][i])
   ret[i]=min(321,ceil(max(p,q+4*i,r+16*i,o+64*i)/16-15/16))
 }
 if(mem.size>108000)mem.clear()
 mem.set(id,ret);return ret
}
function grow(distance,N){
 let tab=[[]],best=[0]
 for(let n=1;n<=N;n++){
  let row=tab[n]=[],peak=0
  for(let a=1;a<=n;a++){
    let rest=n-a,delta=distance?1:n,bag=new Uint16Array(321)
    if(!rest)bag[0]=delta
    for(let b=1;b<=rest;b++){
      let child=tab[rest][b]
      if(!child.length)continue
      let step=transfer(a,b,rest+(distance?10:0),a*b)
      for(let i=0;i<child.length;i+=2){
        let p=step[child[i]]
        if(p>320)break
        bag[p]=max(bag[p],child[i+1]+delta)
      }
    }
    let arr=row[a]=[],v=0
    for(let u=0;u<=320;u++)if(bag[u]>v){v=bag[u];arr.push(u,v)}
    peak=max(peak,v)
  }
  best[n]=peak
 }
 return {tab,best}
}
let {tab}=grow(false,112)
for(let [r,T,L] of rows){
 for(let b=1;b<=r;b++){
   let q=r+3-b
   for(let n=T;n<L[b-1];n++)for(let a=b==r?41:1;a<=n;a++){
     let base=tab[n][a]
     if(!base.length||base.at(-1)<b*T)continue
     let first=transfer(0,a,n,(q-1)*a)
     if(first[base[0]]>320)continue
     assert(n>a)
     for(let j=1;j<=n-a;j++){
       let V=tab[n-a][j]
       if(!V.length||V.at(-1)+n<b*T)continue
       let e=min(min(a,2*q)*j,floor((a+sqrt(a*a+4*a*q*j*(j-1)))/2))
       assert(e===min(a,2*q)*j||(e+1)*(e+1-a)>a*q*j*(j-1))
       let k=1
       while(V[k]+n<b*T)k+=2
       let x=transfer(a,j,n-a,e)[V[k-1]]
       assert(x>320||first[x]>320,JSON.stringify({n,a,j,r,b}))
     }
   }
 }
 console.log(r,T,L.join(','))
}
let path=grow(true,146).best,ds=[1,17,23,34,47,62,78,95,113,132,147]
for(let i=0;i<ds.length;i++)assert(max(...path.slice(0,ds[i]))<=i)
console.log(ds.join(','))
