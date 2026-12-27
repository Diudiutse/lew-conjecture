'use strict'
const {transfer,cell}=require('./multischur.js'),k=+process.argv[2],K=32*k
const {min,max,ceil,floor}=Math,assert=require('node:assert'),rows=require('./contacts'+k+'.json')
let cut=min(...Array.from({length:K/2},(_,z)=>cell(z,k)[0][0]))
console.log('cut',cut)
function start(t){return t>1?ceil(cut/(2*t)):1+floor((k-1)**2/2)}
const idx=(n,a)=>151*n+a
for(let u=1;u<=k;u++){
 const targets=rows.filter(([i,j])=>j===u)
 assert(targets.length==min(u,k+1-u))
 let data=new Map()
 for(let a=start(u);a<=150;a++){
    let p=transfer(a,k,k,2*u*a)[0]
    if(p<=K)data.set(idx(a,a),new Uint16Array(9).fill(p))
 }
 for(let d=2;d<=12;d++){
   let next=new Map()
   for(let [id,prev] of data){
      let n=floor(id/151),b=id%151
      for(let [i,j,T] of targets){
         if(n<T[d]&&aOK(i))throw Error(JSON.stringify({k,u,d,n,b,i}))
      }
      function aOK(i){return b>=start(i)&&transfer(0,b,n+k,2*i*b)[prev[8]]<=K}
      if(d===12)continue
      for(let a=ceil(cut/b);a+n<=150;a++){
         let key=idx(a+n,a),A=next.get(key)
         for(let z=8;z>=1;z--){
            let e=floor(a*b*z/8),c=min(8,9+ceil(32/b)-z)
            if(e<cut)break
            if(prev[c]>K)continue
            let val=transfer(a,b,n+k,e)[prev[c]]
            if(val>K)continue
            if(!A){A=new Uint16Array(9).fill(K+1);next.set(key,A)}
            for(let i=z;i<=8&&A[i]>val;i++)A[i]=val
         }
      }
   }
   data=next
 }
 console.log(k,u,targets.length)
}
