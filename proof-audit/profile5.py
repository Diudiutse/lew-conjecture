from stars5 import *
@cache
def graphical(v):
    if not v:return True
    r=v[0]
    if r>=len(v):return False
    w=list(v[1:])
    for i in range(r):w[i]-=1
    return graphical(tuple(sorted(filter(bool,w),reverse=True)))
@cache
def profile(g,p):
    good={}
    def gen(v,total,limit,E,B):
        if total:
            for r in range(min(limit,total,(total+len(v))//2),0,-1):
                gen(v+(r,),total-r,r,E+C(r,2),B+C(r,3))
        elif graphical(v):
            neg=max([0]+[g-r-sum((v[:i]+v[i+1:])[:len(v)-r-1]) for i,r in enumerate(v)])
            good[E]=max(good.get(E,-10**7),B-neg)
    gen((),2*g,p,0,0)
    ans=[]
    for row in sorted(good.items(),reverse=True):
        if not ans or row[1]>ans[-1][1]:ans.append(row)
    return ans
def quick(y,p,j,l,e,q,need):
    if q<1:return
    for t in range((l+1)//2,y+1):
        z=y-t
        cap=min(t,q)
        bmax=C(cap,2)*(t//cap)+C(t%cap,2)
        hmax=((j-1)*t-l)//2
        for A in range(max(0,e-bmax-hmax-6*z),min(e,edge(z,max(j,p)))+1):
            base=max(0,low(z,A)-(p-2)*A//3)
            for D in range(max(0,e-A-bmax-hmax),min(e-A,z*min(6,2*cap,t))+1):
                n=e-A-D
                if n+2*max(0,D-3*z)>C(t,2):continue
                ub=min((p-2)*A//3+min((p-2)*D//2,D//2+2*A),(p+2)*A//3+D//2)
                before=need+max(0,D-2*z,2*D-6*z)
                if ub-base+min(p,cap+1)*min(n,bmax)//3<=before:continue
                for h in range(max(0,n-bmax),min(hmax,n)+1):
                    b=n-h
                    goal=before+label(t,l,h,j)-min(p,cap+1)*b//3
                    if ub-base<=goal:break
                    if b>groups(t,cap,h,p,2*t-l,(D+z-1)//z if z else 0):continue
                    if farvalue(z,t,p,j,A,D,h)>goal:yield t,A,D,h

def cases(y,p,j,x,q,need):
    for l in range(17,min(x,2*y)+1):
        e=x-l
        if not e:continue
        options=[]
        for S in range(2,min(p,y)+1):
            n=y-S
            L=max(S,j)
            if not C(S,2)<=e<=min(edge(y,L),C(S,2)+2*n+edge(n,L)):continue
            if S>q and l>4+2*n:continue
            bound=max(need,cost(y,x,S) if 4*p>=y+10 else need)
            if bound<10**7:options.append((S,bound))
        if not options:continue
        for t,A,D,h in quick(y,p,j,l,e,q,need):
            b=e-A-D-h
            z=y-t
            if b+h+2*max(0,D-3*z)>C(t,2):continue
            inside=min(pack(b,q,p),p*b//3,max(0,min(q,p)-2)*b//3+min(b,(p-2)*l//2))
            neg=max(0,D-2*z,2*D-6*z)+label(t,l,h,j)
            for S,bound in options:
                if min(inside,(S+1)*b//3)+(S-2)*(A+D+h)//3-neg<=bound:continue
                if inside+farvalue(z,t,S,j,A,D,h)-neg>bound:
                    yield l,t,A,D,h,b,inside,neg,S,bound
def run5(a,b,profiles=graph):
    for j in range(2,a-b+3):
        for E,g,need in trial(a,b,j,11,profiles):
            x=E-C(b,2)
            for row in cases(a-b,b,j,x,g-b,need-C(b,3)):
                yield j,x,g,need,row
def check(y,p,base,data):
    j,x,g,_,row=data
    l,t,A,D,h,b,inside,neg,S,need=row
    z=y-t
    if min(inside,pack(b,min(g-p,S),p))+farvalue(z,t,S,j,A,D,h)-neg<=need:return
    for (I,J,u,c2,c3),val in choices(t,g-p,b,h,p,l,z,D,g if p==base else 3*(y+p),A,S).items():
        i=I[0]
        if i+J[0]>y-2 or D-3*z>min(C(t-i,2),h*(t-i-1)):continue
        for F0 in range(2,S+1) if A and S==i else [S]:
            f=S if S>i else F0 if A else 0
            if i+f>y-2:continue
            score=min(val,inside)+outer(z,t,F0,j,A,D,h,c2,c3,i+J[0]==t and D>0)-neg
            if score>need and score>price(y,p,x,I,J,u,S,f,base):
                return data,I,J,u,c2,c3,F0,score

if __name__=='__main__':
    assert 72**2-70*72-75>0
    for m in range(31,72):
        count=0
        for data in run5(m,8,profile if m==31 else graph):
            count+=1
            res=check(m-8,8,8,data)
            assert not res,(m,res)
        print(m,count,'ok',flush=True)
