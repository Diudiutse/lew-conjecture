'use strict'
const {min,max,ceil,floor}=Math, assert=require('node:assert')
const S=25200, pair=x=>x*(x-1)/2, triple=x=>x*(x-1)*(x-2)/6
const bound=[253,245,236,226,216,206,195,184,173,161]
const check=x=>{if(!Number.isSafeInteger(x))throw Error(String(x));return x}
const gap=(h,a)=>pair(h)-pair(a+1)
function pay(f,n,a,root,sharp){
 let h=f.length, b=h?f[h-1]:1, d=root?28:min(28,b), g=d+1-2*h, loss=gap(h,a)
 let bonus=0
 if(h&&g>0){
   let denom=3*g*d*d*(d+1-h)
   let err=h*(h-1)*(3*d*d*(d+h-1)+g*g*(d+1-h))
   bonus=max(0,loss-ceil(err/denom))
 }
 let count=9,sum=n+36-pair(h)+bonus
 for(let x of f)sum+=x
 for(let x of f){if(count*x<=sum)break;sum-=x;count--}
 assert(count>0)
 let cut=sharp?floor(2*loss*S*(b*b-1)/(b*b)):0
 let q=floor(check(S*sum**3)/(count*count))+3*b*cut
 let p=floor(S*sum**2/count)+cut
 for(let i=9-count;i<h;i++){p-=S*f[i]**2;q-=S*f[i]**3}
 for(let x of f)q-=3*S*(h-1)*x
 return [p-S*((9-h)*h*h+2*pair(h)),q-S*((9-h)*h**3+6*triple(h)+h*max(0,h-1-b)**3),max(0,2*h-2)]
}
function add(h,j,u,p,loss){
 let near=2*u*p+(j-u)*max(p,min(4,2*p)),far=(h-j)*min(4,2*p)
 return [p*p+2*(near+far),p**3+6*(u*pair(p)+p*(h*h-loss))]
}
function triangles(n,h,p,i,e,sharp){
 let r=pair(n)-i,x=i*2,s=min(n,p)
 while(s>1&&(s-2)*(n-s)>r)--s
 if(s<2)return -Infinity
 let total=max(0,triple(n)-(n-2)*r,ceil((x*x-n*n*i)/(3*n)),ceil((x*x-n*(x+8*r))/(6*n)))
 let plus=floor(e*(s-2)/3)
 let j=2+max(0,ceil(3*(total-plus)/e))
 while(j<=n&&(j-2)*(n-j)>r)++j
 if(j>n||pair(j)>e)return -Infinity
 plus=min(plus,floor(((e-pair(j))*(s-2)+n-j)/3))
 let neg=max(triple(j),total-plus),cross=e-max(0,pair(j)-3)
 if(sharp){
   let d=s-1,z=d*floor(x/(n*d))
   let L=max((2*z+d)*x-n*z*(z+d),ceil(x*x/n)+(s-2)*x-6*plus)-2*d*e
   neg=max(neg,ceil((L-8*r)/6),ceil((L-4*r)/(3*s)))
   cross=min(cross,n*d)
 }
 return plus-neg+h*cross
}
function run(R,U){
 const sharp=true, memo=new Map(), hull=new Map(),counts=Array(10).fill(0)
 function frontier(n,h,p){
    const key=(n*11+h)*108+p
    if(hull.has(key))return hull.get(key)
    let list=[],peak=-Infinity
    let size=1+floor(pair(n)/660)
    if(p>=2)for(let j=pair(n);j>=1;j-=size){
       let y=6*(j+triangles(n,h,p,max(1,j-size+1),j,sharp))
       if(y>peak){list.push([2*j,y]);peak=y}
    }
    hull.set(key,list);return list
 }
 function batch(n,h,p,c){
    if(n===0)return 0
    let id=((n*11+h)*108+p)*17+c
    if(memo.has(id))return memo.get(id)
    let A=U+c,B=U*A+c*c,m=0
    for(const [x,y] of frontier(n,h,p))m=max(m,A*y+B*x)
    m+=n*(A*(1+6*h*h)+B*(1+4*h))
    if(p<=27&&h<9){
       let alt=0
       for(let s=min(n,p);s>=1&&alt<m;s--){
         const [x,y]=add(h,h,h,s,0)
         alt=max(alt,A*y+B*x+batch(n-s,h+1,s,c))
       }
       m=min(m,alt)
    }
    memo.set(id,check(m));return m
 }
 function cubic(n,h,p,a,l,v,x,y,c){
    let d=2*(v+h-1),cost=min(3+v+2*h,3+d,p+h+1)
    function step(i,j){
      let t=j?triangles(v,h,p,max(1,i),j,false):0
      if(!i)t=max(t,0)
      if(t===-Infinity)return true
      let w=check(S*(c*c+l+2*d+2*j+(1+4*h)*v)-x)
      let z=check(y+S*(c**3-l-3*d*cost-(1+6*(h*h-gap(h,a)))*v-6*(j+t)))
      let disc=check(S*l*(l+12)+4*w)
      if(4*z>=27*S*l){
        if(disc<=0)return true
        let r=16n*BigInt(z)+BigInt(S*l*(l*l-108))-3n*BigInt(l)*BigInt(disc)
        if(r>=0n&&BigInt(S)*r*r>=4n*BigInt(disc)**3n)return true
      }
      let mid=(i+j)>>1
      return i<j&&step(i,mid)&&step(mid+1,j)
    }
    return step(0,p===1?0:pair(v))
 }
 function blocked([x,y,c],n,h,p,a){
    const l=h?max(0,R+2-2*h+a):R+1,v=n-l
    if(v<0)return true
    if(!l)return x>=S*n*(n+4*h)
    if(x>=S*(n*(n+4*h)-l*l+6*l-2))return true
    if(false)return cubic(n,h,p,a,l,v,x,y,c)
    let A=U+c,B=U*A+c*c, goal=check(check(A*y)+check(B*x))
    let first=h?ceil(h/(h-a)):0
    for(let t=first;t<=(sharp&&h?a+1:first);t++){
       let near=sharp?(t<2?0:floor(a/(t-1))*pair(t)+pair(1+a%(t-1))):pair(a+1)
       let fee=6*A*(pair(h)-near)
       if(goal>=check(S*(batch(n,h,p,c)-fee*n)))continue
       let P=2*B+3*A*min(3+v+2*(h-t),3+2*(v+h-max(t,1)),2+p+h-t,p+h+1)
       let save=min(P,t*(4*B+6*A))
       if(h)save=min(2*P,P+6*A*(pair(t)+t-1),4*t*B+6*A*(t+pair(h)-pair(h-t)))
       let price=batch(v,h,p,c)-fee*v+l*(A+B)+2*(v+h-max(1,t))*P-v*save
       let rhs=check(S/12*l*(9*A+2*B)**2)
       if(check(goal-check(S*price))<ceil(rhs/A)){
          if(R>=50)return cubic(n,h,p,a,l,v,x,y,c)
          return false
       }
    }
    return true
 }
 function walk(f,n,H,last,a,bounds){
    let h=f.length
    bounds.push(pay(f,n,a,bounds.length===0,sharp))
    for(let p=min(n,last,n-R+2*h-a);p>=(h?1:10);p--){
       counts[h]++;if(!h&&((R<=22&&72*p<=4*n+405)||quartic(n,p,U)))return
       if(bounds.some(b=>blocked(b,n,h,p,a)))return
       let next=f.concat(h?min(p,f[h-1]):p)
       let over=next.filter(z=>z>n-p+2*h).length
       for(let w=max(a,ceil(over/2));w<=min(h,n-p-R+2*h);w++){
         let j=w>a?w:0
         let [s,t]=add(h,j,min(j,H-p),p,gap(h,a))
         let child=bounds.map(([x,y,c])=>[x-S*s,y-S*t,c])
         if(child.some(b=>blocked(b,n-p,h+1,p,w)))continue
         if(h===9)throw Error(JSON.stringify({f,n,p,H,a,w,R}))
         walk(next,n-p,min(H,h+p),p,w,child)
       }
    }
 }
 for(let h=0;h<=9;h++)for(let a=0;a<max(1,h);a++){
   for(let d=28;d<=(h===9?107:28);d++){
     let f=Array.from({length:h},(_,i)=>d-min(a,i)),H=h===9?d:27
     for(let n=R+2-2*h+a;n<=bound[h];n++){
        if(f.filter(z=>z>n+2*(h-1)).length<=2*a)walk(f,n,H,H,a,[])
     }
   }
 }
 console.log(R,U,counts.join(','),memo.size)
}

function quartic(n,p,U){
 let H=min(U+2,ceil(n/4)),t=n+27
 for(let v of [p,2*p,3*p,4*p,5*p]){
    let B=H+v,c=B-4,A=4*((p+B+v)*(p-2)-6-3*v+2*c)+B*B
    let f=2*t*t+9*B*t+162*c
    let diff=9*f*f-162**2*n*(c*c+(8+4*v)*(n-1))
    if(BigInt(check(diff))*BigInt(64*(1+v))>=BigInt(162**2*n)*BigInt(A)**2n)return true
 }
 return false
}
for(const [r,u] of [[78,84],[70,77],[59,69],[50,58],[38,49],[32,37],[28,31],[26,27],[25,25],[24,24],[23,23],[22,22],[21,21]])run(r,u)
