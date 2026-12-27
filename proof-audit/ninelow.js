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
 return [p*p+2*(near+far),p**3+6*(u*pair(p)+min(p,2)*(h*h-loss)+max(0,p-2)*(j+pair(j)+min(pair(u),pair(h)-loss)))]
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

 const L=rows[R-16], cache=new Map()
 function need(h,a,full){
    if(!h)return R+2
    let z=h-a-1, v=z?max(0,R+2-2*h+a):L[R-h]
    if(full){
       if(h>2*a)v=max(v,35-2*h)
       for(let d=3;z&&d<=R;d++){
          let b=R-a-z*d
          if(b<1)break
          let n=0
          while(9*n*n<=64*(d-2)**3)n++
          v=max(v,min(n,L[b-1]))
       }
    }
    return v
 }
 function allowed(f,n,a){
   let h=f.length
   if(n<need(h,a,h&&f[h-1]>=9))return false
   return f.filter(z=>z>n+2*(h-1)).length<=2*a&&(n>=35-2*h||f.filter(z=>z>=9).length<=2*a)
 }
 function limit(n,h,p,a,c){
    p=min(n,p)
    if(n<need(h,a,false))return -Infinity
    if(!n)return 0
    if(!p)return -Infinity
    let key=(((n*11+h)*108+p)*17+c)*11+a
    if(cache.has(key))return cache.get(key)
    let l=h?max(0,R+2-2*h+a):R+1,v=n-l,A=U+c,B=U*A+c*c
    let ans=-Infinity
    for(let t=h?ceil(h/(h-a)):0;t<=(h?a+1:0);t++){
       let near=t<2?0:floor(a/(t-1))*pair(t)+pair(1+a%(t-1))
       let fee=6*A*(pair(h)-near)
       let P=2*B+3*A*min(3+v+2*(h-t),3+2*(v+h-max(t,1)),2+p+h-t,p+h+1)
       let save=min(2*P,P+6*A*max(0,t*t-1),4*t*B+6*A*h*t)
       let price=batch(v,h,p,c)-fee*v+l*(A+B)+2*(v+h-max(1,t))*P-v*save
       let rhs=check(S/12*l*(9*A+2*B)**2)
       let m=check(S*(batch(n,h,p,c)-fee*n))
       ans=max(ans,l?min(m,check(S*price+ceil(rhs/A))):m)
    }
    if(p<=27&&h<10&&c<=4){
       let top=limit(n,h,p-1,a,c)
       for(let w=a;w<=h&&top<ans;w++){
          if(n-p<need(h+1,w,p>=9))continue
          let j=w>a?w:0
          let [u,v]=add(h,j,min(j,27-p),p,gap(h,a))
          let rem=limit(n-p,h+1,p,w,c)
          if(rem!==-Infinity)top=max(top,check(rem+S*(A*v+B*u)))
       }
       ans=min(ans,top)
    }
    cache.set(key,ans);return ans
 }
 function blocked([x,y,c],n,h,p,a){
    const l=h?max(0,R+2-2*h+a):R+1
    if(n<l||x>=S*(n*(n+4*h)-(l?l*l-6*l+2:0)))return true
    let A=U+c,B=U*A+c*c
    return check(check(A*y)+check(B*x))>=limit(n,h,p,a,c)
 }
 function walk(f,n,H,last,a,bounds){
    let h=f.length
    if(!allowed(f,n,a))return;bounds.push(pay(f,n,a,bounds.length===0,sharp))
    for(let p=min(n,last,n-R+2*h-a);p>=(h?1:15);p--){
       counts[h]++;if(!h&&((R<=17&&p<=18&&n>=[105,123,140,154][p-15]||72*p<=4*n+405)||quartic(n,p,U)))return
       if(bounds.some(b=>blocked(b,n,h,p,a)))return
       let next=f.concat(h?min(p,f[h-1]):p)
       let over=next.filter(z=>z>n-p+2*h).length
       for(let w=max(a,ceil(over/2));w<=min(h,n-p-R+2*h);w++){
         if(!allowed(next,n-p,w))continue;let j=w>a?w:0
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
const rows=[
 [15,15,20,24,28,31,34,38,40,43,46,49,52,56,60,80],
 [15,15,20,24,28,31,34,37,40,43,46,48,51,55,58,62,82],
 [14,14,19,23,27,30,33,36,38,41,44,46,49,52,55,58,62,82],
 [14,14,19,23,26,30,33,35,38,41,43,46,48,51,54,57,60,64,84],
 [13,14,18,22,25,28,31,34,36,39,41,44,46,48,51,53,56,59,63,83]]
for(let r=16;r<=20;r++)run(r,r)
