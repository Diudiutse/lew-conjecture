# Graph blocks at rank three

## L1 One-face endpoint

Append column $b$ and diagonal one to $A$. A trial subspace of dimension at most $k$ extending beyond the old block consists of its old intersection with projection $Q$ and a unit vector $(\sqrt{1-f}x,\sqrt f)$ with $x$ a unit vector orthogonal to the intersection in the old block. After subtracting one use $2\sqrt{f(1-f)}b^\top x\le1-f+f(b^\top x)^2$ to bound the result by $\operatorname{tr}QA$ plus $(1-f)x^\top Ax+f\|(I-Q)b\|^2$, thus at most $\max(T_k(A),\|b\|^2+T_{k-1}(A-bb^\top))$. At $f=1$ use the second endpoint directly, and for a purely old space the first. Only an upper bound is needed.

## RG1 Graph contribution

Complete the faces on $R$, including extensions for isolated outside vertices. The original matrix is principal and $Y$ unchanged. BC gives third value above three if $T_3(K)\le y+6$ fails. Put $F=R-a$. After removing the core the block $G$ containing $F$ consists of $g$ ordinary edges and all star edges centered at $a$. Delete the center boundary row. The row Gram is the ordinary graph Laplacian plus identity with $g$ extra columns over rows. Thus $K_G$ has the graph spectrum and $g$ copies of minus one. The two and three prefixes are bounded by $g+3,g+6$ by Graph. For each of the $n$ other faces every graph neighbor restores its unique missing point and removes one outside point. Of $b\le3$ neighbors let $s\le2$ contain $R$. All their triangles with that face are negative except that star-star edges disappear. Thus cross column $c$ satisfies $\|c\|^2+c^\top K_Gc=2b-s-b(b-1)+s(s-1)\le2$ by checking $s=0,1,2$. Block expansion bounds the moment increments by $7n+2e$ and $7n+6e+6H$, with $e$ remaining edges and $H$ bounding the signed count of triangles containing at least two remaining faces. This handles $n=0$. For $n=1$ take trace $f$ on that coordinate. Graph interpolation reduces to $2\sqrt{3f(1-f)}\le1+2f$, with square difference $(1-4f)^2$.

## RG2 Tail signs

Assume $n\ge2$. Let $q$ be the larger of two and maximum residual ridge degree. Write $r=\binom n2-e$. Nonedges exclude triples with pairwise overlap at most one. Common neighbors per edge number at least the endpoint degree sum minus $n$, and degree squares sum to at least $4e^2/n$. This gives triangle lower bound $L=\max(0,\binom n3-r(n-2),\lceil(4e^2/n-ne)/3\rceil)$ and internal positive upper bound $U=\min(\binom n3-r(n-2)+\binom r2,\lfloor(q-2)e/3\rfloor)$. Each residual edge has at most one positive graph intermediary by restoring the missing point, hence $H=U-(L-U)_++e$. Since $3U\le(q-2)e$ the minimum in the extension count is always $e$.

Let the starting graph values be $\alpha_i$. Raising the third to at least three leaves total at most $g+6$ by Graph. Interlacing gives nonnegative increments totaling more than $n$. Lower starts reduce the power increases at fixed increments. For $\alpha_2\ge Q=\max(3,q)$ lower to $(Q,Q,3)$. For $q=2,\alpha_1\ge4,\alpha_2\ge2$ lower to $(4,2,3)$. Jensen gives strict prefix increase above $B_j=(n+2Q+3)^j/3^{j-1}-2Q^j-3^j-c_j$ where $q=2$ uses $c_2=2,c_3=18$ and otherwise both corrections vanish. Match tail values from opposite ends by interlacing. Neither original positives nor original negative unit magnitudes decrease. Thus $W=7n+2e-B_2>0$. Added negative squares total less than $W$, so convexity bounds the negative cube loss by $(1+W)^{3/2}-1$ allowing a virtual minus one. Hence $V=B_3-7n-6e-6H+1<(1+W)^{3/2}$.

## RG3 Maximum degree two

Set $n=y$. Internal triangles are all negative. Each edge has at most one positive intermediary across the designated clique and each face can participate at most once per contact ridge, of which it has at most two. Thus at most $\min(e,n)$ occur. The zero-block cross square sum is at most $2n$. Expanding both moments and using the mean for the first three and the square bound for tail negative cubes gives the necessary conditions
$W_0=5n+2e-(n+6)^2/3>0$,
$V_0=(n+6)^3/9-7n-6e-6(\min(e,n)-L)<W_0^{3/2}$.
RG1 covers $n\le1$.

## RG4 Finite scalar test

graph3.py enumerates $2\le n<64$, all edge counts and $2\le q\le n$ for RG2. Write $w=3W,v=9V$ and analogously with subscript zero. When $w>0$ the test confirms $v\ge0$ and $v^2\ge3(w+3)^3$ or respectively $v^2\ge3w^3$, thereby contradicting the strict necessary comparison. All 495179 and 28110 tests pass.

## RG5 Infinite range

Put $t=1/n\le1/64,x=2e/n^2,a=(Q-3)/n$, taking $a=0$ in RG3. Expanding gives $(1+W)t^2=x-1+2(1-a)^2/3+t+(1+c_2)t^2$ and $W_0t^2=x-1/3+t-12t^2$. From $H\le e+\min(U,2U-L)$ we get $6Ht^3\le h+5xt$ with $h=\min(ax,(2a+1-2x)x)$ since $6Lt^3\ge x(2x-1)$. The cube expansion yields
$Vt^3\ge f-h+(9-6(1-a)^2-8x)t+20t^2+(1-c_3)t^3$,
$f=(1+2a)^3/9-2a^3$.
RG3 gives $V_0t^3\ge1/9-h+(2-3x)t-t^2+24t^3$. Both admit the lower bound $f-h+\min(0,9-6(1-a)^2-8x)t$, the latter by distinguishing $x$ on either side of $3/8$.

For $a\ge2/3$ use $1-a\ge3t,x\le1-t$. The square upper bound is at most $7(1-a)^2/9$ and the cube lower bound at least $f-a>(1-a)^3$ since $a^2+16a-8>0$. Recursively quarter $[0,2/3]\times[0,1]$ otherwise. Use the left endpoint for the increasing function with $f'=(2+8a-10a^2)/3\ge0$. In the two terms defining $h$ take $a$ at its right endpoint and maximize the second parabola by clipping its vertex to the horizontal interval. For the square upper bound and negative correction use smallest $a$ and greatest $x,t$. graph3.py gives 109 exact rational leaves including all boundaries.

## RG6 Common core

Suppose first and second clique degrees $p\ge3$ and $s\ge2$. After deleting a possible center-center edge both degrees remain at least $s$ since such an edge implies $p\ge s+1$. Principal interlacing and positive semidefinite edge addition give $\alpha_2\ge s$. The star gives $\alpha_1\ge p+1$. Off-graph residual degree is at most $s$, so apply RG2, RG4 and RG5. For $p\le2$ use RG3. For $s\le1$ the first clique and designated block have spectrum $p+1,1^{p-1},(-1)^p$ plus zeros by RG1. The other $z$ faces are independent and have at most four earlier neighbors each. Reserve tail squares of $p-3$ positive units and $p$ negative units. The leading square sum is at most $u^2+2+9z$ with $u=p+1$. Failure gives sum above $u+v,v=z+5$. For $u\ge v/2$ the leading value is at least $u$, so the square lower bound $u^2+v^2/2$ exceeds this allowance by $(z-4)^2/2+5/2>0$. Otherwise $(u+v)^2/3-u^2$ increases in $u$, and evaluating at four then subtracting $2+9z$ gives $(z^2-9z+27)/3>0$.
