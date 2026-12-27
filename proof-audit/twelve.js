'use strict'
const {min,max,ceil,floor}=Math, assert=require('node:assert')
const S=25200, pair=x=>x*(x-1)/2, triple=x=>x*(x-1)*(x-2)/6
const bound=[434,422,409,396,382,367,352,336,320,304,287,269,251]
const check=x=>{if(!Number.isSafeInteger(x))throw Error(String(x));return x}
const gap=(h,a)=>pair(h)-pair(a+1)
function pay(f,n,a,root,sharp){
 let h=f.length, b=h?f[h-1]:1, d=root?37:min(37,b), g=d+1-2*h, loss=gap(h,a)
 let bonus=0
 if(h&&g>0){
   let denom=3*g*d*d*(d+1-h)
   let err=h*(h-1)*(3*d*d*(d+h-1)+g*g*(d+1-h))
   bonus=max(0,loss-ceil(err/denom))
 }
 let count=12,sum=n+66-pair(h)+bonus
 for(let x of f)sum+=x
 for(let x of f){if(count*x<=sum)break;sum-=x;count--}
 assert(count>0)
 let cut=sharp?floor(2*loss*S*(b*b-1)/(b*b)):0
 let q=floor(check(S*sum**3)/(count*count))+3*b*cut
 let p=floor(S*sum**2/count)+cut
 for(let i=12-count;i<h;i++){p-=S*f[i]**2;q-=S*f[i]**3}
 for(let x of f)q-=3*S*(h-1)*x
 return [p-S*((12-h)*h*h+2*pair(h)),q-S*((12-h)*h**3+6*triple(h)+h*max(0,h-1-b)**3),max(0,2*h-2)]
}
function add(h,j,u,p,loss,tight=false){
 let near=2*u*p+(j-u)*max(p,min(4,2*p)),far=(h-j)*min(4,2*p)
 return [p*p+2*(near+far),p**3+6*(u*pair(p)+min(p,2)*(h*h-loss)+max(0,p-2)*(tight?tight+pair(u):j+pair(j)+min(pair(u),pair(h)-loss)))]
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
function run(R,U,start,ex=[],bands=[]){
 const sharp=true, memo=new Map(), hull=new Map(),counts=Array(13).fill(0)
 function frontier(n,h,p){
    const key=(n*14+h)*144+p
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
    let id=((n*14+h)*144+p)*23+c
    if(memo.has(id))return memo.get(id)
    let A=U+c,B=U*A+c*c,m=0
    for(const [x,y] of frontier(n,h,p))m=max(m,A*y+B*x)
    m+=n*(A*(1+6*h*h)+B*(1+4*h))
    if(p<=36&&h<12){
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
    let m=h?ceil(h/(h-a)):0,d=2*(v+h-max(1,m)),cost=min(3+v+2*(h-m),3+d,p+h+1,p+h+2-m),P=3*cost,save=min(2*P,P+6*max(0,m*m-1),6*h*m)
    function step(i,j){
      let t=j?triangles(v,h,p,max(1,i),j,false):0
      if(!i)t=max(t,0)
      if(t===-Infinity)return true
      let w=check(S*(c*c+l+2*d+2*j+(1+4*h-(h?2:0))*v)-x)
      let z=check(y+S*(c**3-l-3*d*cost+save*v-(1+6*(h*h-gap(h,a)))*v-6*(j+t)))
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

 const L=[0],cache=new Map(),store=[]
 for(let b=1;b<=R;b++)L.push(U>54?0:min(...rows.filter(([r])=>r>=R&&r<=U).map(([r,t,v])=>v[b+r-R-1])))
 function sharpen(n,p){
    if(!store[p]){
      let list=store[p]=[]
      for(let v=max(0,8*p-4*U+8);v<=8*p;v+=4){
         let B=U+2+v-2*(p-2),K=p+B+v-2*U
         if(min(K,B)<=0)continue
         let arr=[]
         for(let s=1;s<=U+1;s++)for(let j=max(12,s);j<=s*(p-1);j++){
            let w=(j-s)%(p-2),pen=(s-floor((j-s)/(p-2)))*(p-2)+w*(p-3-w)
            arr[j]=min(arr[j]??Infinity,K*pen+2*v*L[max(0,R+1-s)])
         }
         for(let c=2*p;c<=4*p;c+=4){
            let A=4*((p+B+v)*(p-2)-6-3*v+2*c)+B*B,J=Infinity
            arr.forEach((fee,u)=>J=min(J,4*((1+v)*u*u+fee)-A*u))
            list.push([B,c,J-4*c*c,32+16*v])
         }
      }
    }
    let t=n+54
    return store[p].some(([B,c,y,z])=>check(12*(2*t*t+12*B*t+288*c)**2+20736*n*(y-z*(n-1)))>=0)
 }

 let cuts=[0,0,1,20,29,42,56,74,93,114,137,161,181]
 const dp=new Map(),dist=new Map()
 function tree(T,q,n){
    if(q===1)return 0
    let key=(T*14+q)*182+n
    if(dist.has(key))return dist.get(key)
    let sum=tree(T,q-1,n)+2
    for(let d=2;d<=R;d++){
      if(cuts[min(d,12)]>n||12*n*n<=121*(d-2)**3)break
      if(ends.some(([i,j,v])=>i+j<=T&&q*i<=T&&v[min(d,12)]<=n))sum++
    }
    dist.set(key,sum);return sum
 }
 function need(h,a,full,g=0){
    if(!h)return R+2
    let c=h-a,b=R-a+g,id=((b*14+c)*14+h)*2+Number(full)
    if(dp.has(id))return dp.get(id)
    let v=Infinity
    for(let q=full?c:1;q<=c;q++){
       let y=max(0,b-2*(q-1))
       if(U<=54)while(y<=181&&L[max(0,b-tree(a+q,q,y))]>y)y++
       v=min(v,y-11*(c-q))
    }
    v=max(v,b-2*(c-1),0)
    dp.set(id,v);return v
 }
 function allowed(f,n,a,g){
   let h=f.length
   if(n<need(h,a,h&&f[h-1]>=12,g))return false
   return f.filter(z=>z>n+2*(h-1)).length<=2*a&&(n>=63-2*h||f.filter(z=>z>=12).length<=2*a)
 }
 function limit(n,h,p,a,c,g=0){
    p=min(n,p)
    if(n<need(h,a,false,g))return -Infinity
    if(!n)return 0
    if(!p)return -Infinity
    let key=(((n*14+h)*144+p)*23+c)*14+a
    key=14*key+g; if(cache.has(key))return cache.get(key)
    let l=h?max(0,R+2-2*h+a+g):R+1,v=n-l,A=U+c,B=U*A+c*c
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

    if(p<=36&&h<=12&&c<=(R<37?6:4)){
       let top=limit(n,h,p-1,a,c,g)
       for(let w=a;w<=h&&top<ans;w++){
          if(p>=12&&n-p<61-2*h&&2*w<h+1)continue
          let j=w>a?w:0, both=R<37&&h>=2&&h<8&&w>a
          for(let e=0;e<=Number(both);e++){
            let l=g+e
            if(n-p<need(h+1,w,p>=12,l))continue
            let t=both&&!e?w-a:0
            let [u,v]=add(h,j,min(j,36-p,t||j),p,gap(h,a),t)
            let rem=limit(n-p,h+1,p,w,c,h<8?min(4,l):0)
            if(rem!==-Infinity)top=max(top,check(rem+S*(A*v+B*u)))
          }
       }
       ans=min(ans,top)
    }
    cache.set(key,ans);return ans
 }
 function blocked([x,y,c],n,h,p,a,g){
    const l=h?max(0,R+2-2*h+a+g):R+1
    if(n<l||x>=S*(n*(n+4*h)-(l?l*l-6*l+2:0)))return true
    let A=U+c,B=U*A+c*c
    return check(check(A*y)+check(B*x))>=limit(n,h,p,a,c,g)||(R>=51&&l>0&&cubic(n,h,p,a,l,n-l,x,y,c))
 }
 let greedy=false
 const cutMap=new Map()
 function fourthcut(n,h,p,b){
    if(!h||h>4||p>36||b<12)return false
    b=min(b,37)
    let key=((h*435+n)*37+p)*38+b
    if(cutMap.has(key))return cutMap.get(key)
    let H=min(U+2,floor((2*n+18*h-1)/11))
    for(let v of [max(0,ceil((H+p-8)/2)),2*p,p,3*p,0]){
       let B=p<2?H+v:max(0,H+v-2*(p-2),2*H-4-p-v)
       let z=4*((p+B+v)*(p-2)-6-3*v)+B*B
       let num=check(32*n*((8+4*v)*(n-1)*64*(1+v)+z*z))
       for(let x=8;x<=60;x++){
           let F=2*x*x+B*x,d=8*x+2*B,t=(x+1)*d-F,g=h===1?t:t-h*d
           if(g<=0)continue
           let e=max(0,t+g-(b-h+1)*d)
           let cost=ceil(16*(12-h)*t/d)+ceil(4*h*e*e/(d*g))+ceil(32*h*n*d/g)+ceil(num/(64*(1+v)*F*(4*x+B)))
           if(cost<=16*(n+66-pair(h))){cutMap.set(key,true);return true}
       }
    }
    cutMap.set(key,false);return false
 }
 function walk(f,n,H,last,a,bounds,g=0){
    let h=f.length
    if(!allowed(f,n,a,g))return;assert(n>0);bounds.push(pay(f,n,a,!greedy&&bounds.length===0,sharp))
    let low=!greedy&&bounds.length===1&&h<2?(ex[h]||0)+1:1;for(let p=min(h?n:n-L[R],last,n-R+2*h-a-g);p>=max(low,h?1:13);p--){
       counts[h]++;if(!h&&(96*p<=4*n+720||quartic(n,p,U)||U<=54&&sharpen(n,p)))return
       if(fourthcut(n,h,p,f[h-1]))return; if(bounds.some(b=>blocked(b,n,h,p,a,g)))return
       let next=f.concat(h?min(p,f[h-1]):p)
       let over=next.filter(z=>z>n-p+2*h).length
       for(let w=max(a,ceil(over/2));w<=min(h,n-p-R+2*h);w++){
         let split=(R<=30||R>=51)&&h>=2&&w>a;for(let i=0;i<=Number(split);i++){if(!allowed(next,n-p,w,g+i))continue;let j=w>a?w:0
         let [s,t]=add(h,j,min(j,H-p,split&&!i?w-a:j),p,gap(h,a),split&&!i?w-a:0)
         let child=bounds.map(([x,y,c])=>[x-S*s,y-S*t,c])
         if(child.some(b=>blocked(b,n-p,h+1,p,w,g+i)))continue
         if(h===12)throw Error(JSON.stringify({f,n,p,H,a,w,R}))
         walk(next,n-p,min(H,h+p),p,w,child,g+i)}
       }
    }
 }
 for(let h=start;h<=12;h++)for(let a=0;a<max(1,h);a++){
   for(let d=37;d<=(h===12?143:37);d++){
     let f=Array.from({length:h},(_,i)=>d-min(a,i)),H=h===12?d:36
     for(let n=max(0,R+2-2*h+a);n<=bound[h];n++){
        if(f.filter(z=>z>n+2*(h-1)).length<=2*a)walk(f,n,H,H,a,[])
     }
   }
 }
 greedy=true
 for(let [lo,hi,y,first] of bands)for(let h=2;h<=12;h++)for(let b=lo;b<=(h===12?hi:lo);b++){
   let last=h===12?b:lo-1,f=[max(first,b),...Array(h-1).fill(b)]
   for(let a=0;a<h;a++)for(let n=max(0,R+2-2*h+a);n<=y-(h-1)*lo;n++)walk(f,n,min(36,hi+1,h+last),last,a,[])
 }
 console.log(R,U,counts.join(','),memo.size)
}

function quartic(n,p,U){
 let H=min(U+2,floor((2*n-1)/11)),t=n+54
 for(let v of [max(0,ceil((H+p-8)/2)),p,2*p,3*p,4*p,5*p]){
    let B=max(H+v-2*(p-2),2*H-4-v-p);if(B<4)continue;let c=B-4,A=4*((p+B+v)*(p-2)-6-3*v+2*c)+B*B
    let f=2*t*t+12*B*t+288*c
    let diff=12*f*f-288**2*n*(c*c+(8+4*v)*(n-1))
    if(BigInt(check(diff))*BigInt(64*(1+v))>=BigInt(288**2*n)*BigInt(A)**2n)return true
 }
 return false
}
const rows=require('./schur12.json'),ends=require('./contacts12.json')
module.exports=run