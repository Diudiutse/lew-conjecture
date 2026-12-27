from spec19 import *
def rows():
    with zipfile.ZipFile(Path(__file__).resolve().parent.parent/'Lew-proof-r3.zip') as archive:
        src=archive.read(next(k for k in archive.namelist() if k.endswith('/check_fifth_20.py'))).decode('utf-8-sig')
    body=next(x for x in ast.parse(src).body if getattr(x,'name',None)=='rows')
    for line in body.body[0].value.elts:
        lo,hi,branch=map(ast.literal_eval,line.elts[:3])
        u,q,w=(F(*(ast.literal_eval(a) for a in x.args)) if isinstance(x,ast.Call) else F(ast.literal_eval(x)) for x in line.elts[3:])
        for s in range(lo,hi+1):yield s,branch,u,q,w
def moment(s,q):
    z=20-s
    t=min(s,7) if s>=9 else s
    for j in range(2,21):
        a=edge(z,max(t,j))
        E=C(s,2)+a+2*z
        V=20+2*E-q*q/2
        if V<=(j-2)**2:continue
        rhs=20+6*(E+C(s,3)-max(z,C(j,3)))+2*min(a*(t+1),(a+2*z)*(s-2))
        R=q**3/4-rhs
        assert R>0 and R*R>=V**3
def stronger(s):
    r=F(3,10)
    loss=F(7,5)*(s-4)
    assert 3*s-loss>=max(6,10+2*r*s)
    for v in range(5,s+1):
        for u in range(v+1):
            d=[1+r]*u+[F(2)]*(v-u)
            rho=(1+2*r)*(s-v)+(2+2*r)*u+3*(v-u)-3*s+loss-sum(d[:v-5])
            if rho>0:
                assert s>v and rho<min(d)
                assert 2*r*(s-v)>=rho*(1+sum((r/2)/(x-rho) for x in d[:u]))
    return loss
def tail(z,i,m,S=None,a=None):
    q=F(m)
    v=q*q/i
    if a:
        a=F(a)
        assert F(10,i)<a and q>a
        v=a*a+(q-a)**2/(i-1)
    assert q>=z and v+(q-z)**2/z>=(S or z*z+4*z)
if __name__=='__main__':
    G=corners(caps(18,14))
    assert len(G)==28
    exp={(s,0) for s in range(1,21)}|{(s,1) for s in (9,10,11,16,17)}
    gaps=[]
    for s,b,U,Q,w in rows():
        exp.remove((s,b))
        z=20-s
        assert 0<w and s<=U<=20
        if s==10 and b==0:
            assert U==11 and 8*3>=2*(z-1)
            for k in range(11):
                assert (2*z-k-F(k,s))/U+F(k,s)/(U-s)<=U-9
        else:
            assert U==20 or (U-1)*(U+1-s)>=38 or (U>=z+2 and (U-s)*(U-z-2)>=F(z,s))
        r=F(3,10) if 11<=s<=19 else F(1,2)
        D=60-(stronger(s) if r==F(3,10) else saving(s,r))
        if s in (9,10,11) and b:D-=saving(8,F(1,2))
        B=list(caps(20,U))
        if 6<=s<=11 and not b:
            moment(s,Q-2)
            B[1]=Q
        if s==16:
            tail(4,3,9)
            tail(4,4,10)
            if not b:
                B[1]=F(45,2)
                assert U+13<=F('29.1')
                B[3:]=[F('29.1'),F(31)]
            else:
                assert F('20.5')-U>=F('4.47')
                tail(4,3,'8.47',a='4.47')
                tail(4,4,'8.97',a='4.47')
                B[3:]=[U+4+F('8.47'),U+5+F('8.97')]
        if s==17:
            tail(3,3,'6.97')
            assert U+F('5.77')+3<=F('25.8')
            tail(3,2,'5.77',19)
            assert (2*F('5.77')-3)**2>=66
            B[1:]=[22+b,26 if not b else F('25.8'),F(28),F(29)]
        if s==18:
            tail(2,2,F(13,3))
            B[2:]=[s+F(13,3)+i for i in range(3,6)]
        if s==19:B[2:]=[24,25,26]
        assert sorted(B)==B and Q==B[1]
        Z=corners(tuple(B)) if s<20 else [(F(21),)+(F(1),)*4]
        gap=48-D/w-max(match(v,z,w,r) for v in G for z in Z)
        assert gap>=0,(s,b,gap)
        gaps.append(gap)
        print(s,b,gap)
    assert not exp
    print(len(gaps),min(gaps))
