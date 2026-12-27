# Greedy clique tests

## JP1 Residual spectrum at step four

Take two ridges of highest original degrees, then repeatedly a ridge of maximum residual degree. UN4 prevents full coverage in four steps. Repetition in $i$ steps is $\delta_i=\sum_{k\le i}d_k$, where $d_k$ counts extensions of ridge $k$ among previously covered faces. Denote the row-subtracted matrix by $W_i$, the remainder by $y_i$, and new face counts at steps three to five by $p,q,l$. Write $y_2=y,y_3=n,y_4=z,y_5=w$. We claim $T_1(W_4)\le z+8-\delta_4$. For $\delta_4\le4$ use UN3. Otherwise at least five near pairs force a near triangle. If the triangle shares a core and the fourth ridge lacks it, repetition is at most three plus one. A triangle in one face yields at most two repetitions, and an outside ridge neighbors at most two of these ridges (all in one face give at most three repetitions). Thus all four share a core.

Complete the four cliques and remove the core for the graph description. Let $g$ count residual graph edges and $b=z-g\ge21$ count nongraph faces. By CR1 the graph block is $D^\top D-I$. After deleting the four vertex rows, $DD^\top=4I+L_g$ has top at most $g+5$ by incidence Gram row sums. Nongraph column $c$ restricts a triangle boundary, so its square is at most three and $Dc$ has square at most two. For adjacent nongraph faces the signed inner product of columns is at most one since the shared ridge lacks a core point and allows at most one graph completion. At $x=z+5/4$ eliminate the graph block using
$$( (x+1)I-D^\top D)^{-1}=[I+D^\top((x+1)I-DD^\top)^{-1}D]/(x+1).$$
The first correction gives diagonal at most $1+3/(x+1)$ and off-diagonal modulus at most $1+1/(x+1)$ (adjacent signs do not reverse). Each entry from the second term is at most $2/((x+1)(b-11/4))$. Thus the total row sum is at most $b+(b+2+168/73)/(b+9/4)<x$. Interlace back after completion and use $\delta_4\le6$.

## JP2 Four restorations

For $i=4,3,2,1$ take $j=5-i$ and suppose $T_j(W_i)\le y_i+8-\delta_i+E$. The current column has squared length $s$ and squared residual output $c\le y_i$. The covered crossing square is at most $2iy_i-c$. Take covered top $h=i$, decreasing by one for $i=1$ or $\delta_i>\binom{i-1}2$ since the near graph is then connected and RU1 applies. Put $a=\binom{j+1}2-8+\delta_i$. The next-rank slope $L$ can be the lesser of $w+5$ and the larger root of $(x-h)(x-a)=2iy_i-c$. For the former remove another $5-i$ rows and apply UN3 and interlacing. For the latter use TR1 elimination and the proper-subfamily prefix bound. With only a lower bound on $l$ increase $w$ accordingly.

Let $\rho$ count previous ridges sharing a face with this column, so $d_i\le\rho\le i-1$. Its unit-direction form is $-\rho/s$. The unnormalized output square inside this clique is at most $(i-1)\rho$, and on previous coordinates outside at most $(i-1)s-\rho$. Each intersecting near clique loses one matching edge and each far clique contributes at most two, assuming $s\ge2$. As in SQ1 retain the directional form and deduct $\rho^2/s^2$ from the unit output square before completing the square. The restoration cost is $s$ plus
$$\left[\frac{(i-1)s+c+(i-2)\rho-\rho(s-L)}{s(s-L)-\rho}\right]_+$$
using only positive denominators. Since $s=y_{i-1}-y_i+d_i$ a total additional cost at most two over four steps excludes.

## JP3 Scaling and endpoints

The joint.four routine enumerates $d_2,d_3,d_4$ from zero through their respective indices minus one, skipping states excluded by JP1. Raise the first two floors $a,d$ using $p+d_3,q+d_4$ to get $A,D$. Use degree floors $S=A,D,p+d_3,q+d_4$ and corresponding $Y=A+y,y,n,z$. For actual $s=tS$ we have $y_i\le tY$ since the first remainder is at most $s+y$ and the other three are exact. The fee routine takes a closed unit interval containing $c/t$ and uses its left endpoint in the radical for relaxed slope $L_0$. Scaling the larger root $x$ by $t$ makes the product of the factors at least $t$ times its original value since $h\ge0,x\ge0,x\ge a$. Thus $L\le tL_0$. Replace $c/t$ by the right endpoint. The actual numerator is at most $t$ times its substitute and the denominator at least $t^2$ times its substitute. Both are affine in $\rho$, so test endpoints. Round roots, slopes and costs upward to millionths. Decline exclusion if degree is below two or the denominator is uncertified. Return true only after excluding every state.

## JP4 Three special steps

For the special far-pair branch with $p\ge4$, SR4 gives $T_2(W_3)\le n+19/2-d_3$ (at least two near pairs if $d_3=2$). Take
$$L_3=(\sqrt{96n+169}-1)/4,\quad L_2=2\sqrt y,\quad L_1(x)=1+\sqrt{2(x+y)}.$$
If the next value is larger, TR1 uses $6n/(L_3-3)=L_3+7/2$, $4y/(L_2-2)\le L_2+7/2$ for $y\ge21$ and $2(x+y)/L_1(x)\le L_1(x)-1/2$ respectively. Thus interpolate successively at baseline remainder plus $19/2$ (subtract $d_3$ at step three). Third-column output square within its clique is at most four, and in each other clique at most its squared length. The second column has at most two far contacts. The exterior contribution for the first is at most $x+y$ where $x=s_1$. By SQ1 the costs
$$\frac{2+(4+n)/p}{p-L_3},\quad \frac{y+2}{d(d-L_2)},\quad \frac{1+y/a}{a-L_1(a)}$$
exclude if denominators are positive and their sum is at most one half, since $x-L_1(x)$ increases. Use this only on the special branch with $y\ge21$.

## JM1 Principal block moments

Given $m\ge M$, LT4 and $m\le s_1+D+y$ yield $D\ge\lfloor M/2\rfloor+1-y$, also $D\ge p$. On the special branch TR1 gives $M-2y-2\le D\le y+2$. For ordinary cases use TR2 and SQ2. The first routine tests each integer contact count, rounding roots up and retaining nonpositive denominators, to obtain maximum surviving degree $H$. Denote the lower bound by $d$ and take $a=\max(10,d,M-H-y,\lceil(M-y)/2\rceil)$ for the first-degree floor.

For the principal block before row subtraction on $b=2,3,4$ cliques, lower bounds on the first $b$ terms are
$$a,(d-2)_+,(\min(p,d-1)-2)_+,(\min(q,d-1)-3)_+$$
truncated to the relevant length and padded at zero for negative values. For term $i$ choose equal subcliques in the first $i$ cliques of size the positive floor plus $i-1$. After orientation the normalized constant-vector compression has crossing entries bounded in modulus by one, since double contacts cancel for each later face. Row sums yield the bound. After subtracting rows, UN3 and absolute row sums give original eigenvalue $b+1$ at most $b$ and bottom at least $-2(b-1)$.

For remainder $t$, the low-rank bound and interlacing imply that increases in the top $b$ values plus the rest through the fifth exceed $t+10-\binom b2$. Allocate this above the listed bases padded to five. Lowering bases cannot increase power differences. The power routine keeps the above-average leading terms and equalizes the rest, minimizing by convexity. Multiply first powers by 60 for divisibility, then subtract the base power sum and $(5-b)b^j$ to obtain a strict lower bound for power increments. Match the rest by SR1 with negative modulus $2(b-1)$.

## JM2 Adding a clique

Add $v$ faces to $h$ cliques, with $e$ internal edges and signed sum $G$ of triangles containing at least two new faces. For each new face let $B_X$ denote its old-neighbor count $m_X$ plus its signed sum of triangles with one new face. The trace increments are
$$v+2e+2\sum m_X,\quad v+6e+6G+6\sum B_X.$$
By SR2 each clique gives at most one and each pair at most two across cliques, so $B_X\le h^2$. Without a common core some clique is untouched or the deletion pairs differ, so at least $h-1$ pairs lose one each. With a common core, faces missing the core allow only one outside choice and contribute at most $h$. There are at least $(21-r)_+$ such faces, with $r$ the remainder after addition. Thus bonus uses $vh^2-(h-1)\min(v,h(21-r)_+)$.

If the new faces form a clique with at most $u$ old extensions, the cubic increment is at most $v^3+6u\binom v2+6\sum B_X$. Each old clique containing an old extension permits at most $2v$ crossing edges. The others give a matching or a far pair, hence at most $\max(v,\min(2v,4))$. Thus peel deducts these increments from JM1. For the new cliques $p,q,l$ bound $u$ by the number of earlier cliques and by $H$ minus new size, then also by the previous greedy maximum plus the then selected clique count minus new size.

## JM3 Last batch

Let $s$ be the maximum internal ridge degree and $j$ the largest upper-face clique in the last batch. Each outside face touches a clique at most twice, so $(k-2)(v-k)\le\binom v2-e$ for both sizes. Positive and negative triangle counts are at most $(s-2)e/3,(j-2)e/3$ respectively. Use DP4 for a lower bound $L$ on their total. For an edge inside an upper-face clique a positive triangle needs an exterior third face, and each exterior face contributes at most once. Hence positive triangles are at most
$$H=\lfloor\min((s-2)e,(s-2)(e-\binom j2)+v-j)/3\rfloor.$$
There are at least $\binom j3$ negative ones. Each old clique supplies at most one positive extension per new edge and at most three in total within the upper-face clique. Indeed its ridge must contain exactly one outside point and the rest allows only three additions within the upper face. Thus
$$G\le\min(2H-L,H-\binom j3)+h(e-(\binom j2-3)_+).$$
For positive edge intervals tri uses the left endpoint for $L$ and the nonedge cap, and the largest feasible $s$. The negative lower bound $L-\lfloor(s-2)e/3\rfloor$ gives a floor for $j$. Increase it to meet the nonedge condition. Use the smallest feasible $j$ and the right edge endpoint, retaining zero edges even if no positive count works. The ruled routine combines this and JM2's $m_X\le2h$ with the SR1 sign and square tests, subdividing unsettled intervals down to singletons.

## JM4 Numerical coverage

The joint.run routine first tests $M=142$, then separately $M=40$ with $z\ge45$ or $z=44,w\ge42$. For the latter range $y\ge46$. On the former special branch $m\le3y+4$ likewise implies $y\ge46$. Enumerate $y$ by TR1 and TR3 with $1\le p\le\min(y-2,H)$ (also $p\le32,n\le48$ on the special branch), $1\le q\le\min(n-1,p)$ and $1\le l\le\min(z,q,16)$, using DG4 for the last. First compare available principal-block and final-batch moments. On the special branch also use JP4. Finally invoke JP3 with the actual $l$ on survivors. The special and ordinary counts reaching the second greedy degree in logs/joint.json are 7,674 and 45,462 for the first size floor, 259 and 28,487 for the second. All are excluded. Thus $m\le141,z\le44$, and for $z=44$ we get $w\le41$. Only the P39 lower bound is used here.
