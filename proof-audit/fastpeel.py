from peel5 import *
def cases(y,p,j,x,q,need,minimum):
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
            if bound>=10**7 or S==p and l>2*n+max(4,S):continue
            mixed=xcost(l,y,min(q,p-1,S))
            if S>q or S==p:mixed=min(mixed,e-C(S,2))
            if peel(y,S,j,p+y-minimum,e)+mixed-max(0,l-y)>bound:options.append((S,bound))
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
def verify(m,p,minimum=20):
    y=m-p
    count=0
    for j in range(2,y+3):
        for E,g,need in trial(m,p,j,minimum,combine):
            x=E-C(p,2)
            big=min(E,m//p*C(p,2)+C(m%p,2))
            if ((p-2)*big+(min(p,(g+1)//2)-2)*(E-big))//3-C(j,3)<=need:continue
            for row in cases(y,p,j,x,g-p,need-C(p,3),minimum):
                if not permit(y,p,j,g,m-minimum,x,need,row):continue
                count+=1
                res=test(y,p,p,(j,x,g,need,row))
                assert res is None,(m,p,res)
    print(m,p,count,'ok',flush=True)
if __name__=='__main__':
    contacts()
    for m in range(35,39):
        for p in range(10,m-24):verify(m,p)

