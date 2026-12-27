# High-degree ridges and paired spectra

## XC1 Crossing singular values

Here assume $p\ge2k-1,k\ge4$. Let $v$ be the first clique's unit constant direction, $C$ the crossing matrix, $q=\|v^\top C\|^2$ and $x_i$ the decreasing squared singular values after projecting the crossing matrix onto zero-sum directions, padded by zeros. Assume the remaining family satisfies all prefixes through $k$. We show that $\sum_{i<k}x_i+q\le(k-1)^2$ implies the full rank-$k$ bound.

Let $P$ be the top $k$ projection with first-clique compression trace $a$. The residual trace contribution is at most $y+\beta(k-a)$. Write the interpolation as the maximum of $j(k-a)-j(j+1)/2$ for $0\le j<k$. Thus it suffices that the first clique less $jI$ together with crossings contributes at most $p+\binom{k-j}2$. Let the projection square of $v$ be $1-w$. The contribution along this direction including crossings is at most $(p-j)(1-w)+2\sqrt{qw(1-w)}$ since the off-diagonal row squared sum is $w(1-w)$. The remaining compression has trace $k-1+w$. In singular-vector blocks the positive values are the positive members of $f_i=(\sqrt{j^2+4x_i}-j)/2$, so its contribution is at most $\sum_{i<k}f_i+wf_k$. Use $(j+2)f_i=x_i+1-(f_i-1)^2$ and $x_k\le k-1$. Multiply by $H=j+2$ and complete the square in $q$. A sufficient condition is
$$H^2w(1-w)\le A+Bw,\quad A=j(k-2-j)(k-3-j)/2,\quad B=H(p-j)-k.$$
For $j\le k-2$ we have $A\ge0$ and $B=H(p-k+1)+(H-1)(k-H)\ge H^2$. In the last segment $A=k-1,A+B=k+(k+1)(p-k)\ge k^2$, hence $\sqrt A+\sqrt{A+B}\ge H$ and weighted Cauchy gives the claim.

## XC2 Star constraint

Take a subfamily-minimal counterexample. Group columns. The sum of the first $k-1$ squared singular values is subadditive over column groups, and the constant-direction charge additive. Outside an $i$-edge star each near face costs at most two. With missing center each star column costs at most one. With center present and $r$ leaves also present, the total square is $i+r$. The $r$ center-leaf differences are already perpendicular to constants with Gram $I+J$. Thus the zero-sum part has at least $r$ squared singular values at least one, so deduct $(r-k+1)_+$. Therefore $2t-i+k-1>(k-1)^2$, which at rank five gives $i\le2t-13$. Each graph edge has at most $i_{\max}-1$ neighboring edges at each end in its group. Consequently $b\le t(i_{\max}-1)$, and FB1's knapsack may use this degree cap too.

## XC3 Far knapsack and negative cliques

If there is a far edge take a largest purely far positive clique of size $s$ with $v$ near extensions. Classify other ridges with far faces by far count $l$ and near count $c$. At most one far face comes from the chosen clique. Thus the far edge, outside far edge, crossing and same-label budgets consumed are at least $\binom l2,\binom{l-1}2,lc,\binom c2$ respectively, with contribution $\binom{l+c}3$. The fill routine recurses in decreasing $l$, first skipping the class and then taking one with repetition allowed. For $l\le2$ only $(2,2),(2,1),(1,2)$ are profitable. Enumerate the count $r$ of the first type. Remaining profit is bounded by the lesser of the sum of remaining far-edge and same-label allowances and half the remaining crossing allowance. With only $l=1$ use the smaller of same-label allowance and half the crossing allowance. Permitting unused budget cannot lower the upper bound.

If the actual largest negative clique has size $j\ge5$ with $h<\binom{j-2}2$, its union lacks the principal ridge. Otherwise all but at most two faces would be same-label near faces. It thus contains no principal clique face and at most three near faces. At least $\binom j3-1-3(j-3)$ negative triangles have two or more far faces. Maximize only against the corresponding FL3 count. Disable this in placeholder mode. Ridge cliques larger than $\lfloor(g+1)/2\rfloor$ must be disjoint. Otherwise the common core of the two ridges in an intersection face supports the union of both cliques, exceeding $g$. Thus edges of large cliques are bounded by a sum of binomial coefficients obtained by filling bins of capacity $p$ as far as possible. Apportion remaining edges by the small-clique degree cap to bound positive triangles globally.

If $S>i$ the residual size cap for every ridge containing a far face is $\min(S,z+2)$. Use $S$ for the third ridge. If $S=i$ and there is a far edge, use instead the largest residual size $F_0$ among ridges containing far faces as the third ridge, with the same cap for all far knapsacks. After two stars of sizes $i,i'$ there are $w=t-i-i'$ faces remaining. Each shares at most one label with each star, so the two stars have at least $H=h-2w-\binom w2$ common edges. At $H\ge2$ they have the same center. If one lacks $a$ leaves, the other lacks at least $a-i+H$, whence $2a\le u+i-H$. Replace ST2's missing-leaf cap accordingly, still deducting both missing center incidences from $u$ first.

## TS1 Pairing two spectra

In WT1 the nonzero spectrum of the exterior compression consists of positive $x_i$. By rearrangement its trace contribution is at most the best pairing with the first $k$ values. Set $b=\mu+1$. After combining graph directions maximize each term of a fixed matching
$$(l-1)(1-x)+(b-1)x+tx(1-x),\quad t=2w/(l+2).$$
at the stationary point $(b-l+t)/(2t)$ clipped to the unit interval. For fixed $x$ the expression is jointly convex in $l,b$, nondecreasing in $b$ and with increments in $l$ bounded by the argument increment. Maximizing preserves these properties. Thus enumerate vertices of both polytopes and matchings independently. Keep weight $w$ fixed in each parameter branch for the given family.

## TS2 Far clique crossing allowance

Let $s$ be the exterior maximum positive clique size. Let $W$ stack $C,HC/\sqrt2$ vertically, with $D\le S_5(WW^\top)$. Split by columns. Outside the clique use at most $3(n-s)$, and take the first five terms separately inside. At $s\le6$ use the total square. Otherwise the three WT2 cases give caps $6,10+s$ or $\min(s+10+a/2,4s-a)$, each at most $2s+20/3$.

For $s\ge13$ the first two cases give at most $2s+4$ directly. For the third remove the common edge row and both common vertex rows. For extra-edge counts $0,1,2$ the residual Gram diagonals are $0,3/2,2$ respectively and total column squares $2,3,3$. With $v$ columns having extra edges the trace is $2s+v$. For $v\le4$ this suffices. If all have extras the tail is at least $3(v-5)/2\ge v-4$. Otherwise orient columns without extras consistently and compress them to one. Write the common rows as $[u,B]$ with $\|u\|^2=2(s-v),\|B\|_F^2\le3v/2$. Except for the smallest value all others are at least $3/2$. This suffices for $v\ge7$. For $v=5,6$ take $\rho=1,1/2$ respectively. Then
$$\|xu+By\|^2+(3/2-\rho)\|y\|^2\ge 2(s-v)x^2/(1+3v/(3-2\rho))\ge\rho x^2$$
by weighted squaring of the triangle inequality and $s\ge13$. Thus the smallest $v-4$ omitted values sum to at least $v-4$, leaving at most $2s+4$ inside.

## TS3 Spectral ranges

Under $m\ge32,y\ge22$ and $12\le n\le16$ we have $g\ge16,p\le g-6$. For the graph-edge form of Inv2 at $\lambda=g-5$ the left side is at least $3(g-5)>2(g-1)$. Thus $l_1\le g-3$. Graph with WT2 truncation gives baseline $g=16$ prefixes $(13,19,22,26,31)$ of strictly decreasing averages. The exterior has fewer than seventeen faces. By K1–K4 and CQ6 the shifted-by-one caps are $(U+1,n+3,n+6,n+10,n+15)$, also valid after raising negative values to zero since the budgets increase. Take $U=n$ by row sums, or any $U\ge s$ satisfying $(U-1)(U+1-s)\ge2(n-1)$ by Inv2. Put $z=n-s$. Coupling square from the principal constant direction to the complement is at most $z/s$ since double contacts cancel. Complement block upper bounds are zero and $z$ with squared crossing at most $2z$, so its upper bound is $z+2$. If $s>z+2$ the whole block has cap $s+z/[s(s-z-2)]$ by a two-by-two determinant. For a full clique take $(n+1,1,1,1,1)$ directly. With just one face left out, interlacing gives shifted terms from the third onward at most one. The first lies in $[n,n+1]$ and the first two total at most $n+3$. Thus the segment between $(n,3,1,1,1),(n+1,2,1,1,1)$ dominates coordinatewise.

## TS4 Computation

The twospec.py program reads just two constant tables from the fixed source, with $U$ in fifths in the first. The WT3 difference method gives 28 graph spectrum vertices. Keep all exterior vertices, recursively deleting matched coordinates for the exact maximum. Verify applicability of TS2 and TS3 individually. The log logs/twospec.json covers all 81 pairs $(n,s)$ for 11–16 faces in 27 rows. Eleven faces is redundant. Three rows $(12,1\ldots10),(13,10\ldots11),(14,13)$ have minimum slack zero and every other row has positive slack. Equality suffices for this weak upper bound. The initial independent script treated the first table as integers and required positive slack. Both were corrected and the table rerun in full.

## XC4 Three contact counts

Write $x,y$ for a far face's two group contact counts in decreasing order and $c$ for common label count. Then $0\le y\le x\le3,\ (x+y-3)_+\le c\le y$. Let $a,b'$ indicate the types $(3,0),(3,1)$ respectively. In fastcross.py the contacts routine enumerates these three integers to verify
$$x+y-2-xy+c\le a,\quad 2(x+y)-5-xy+c-\binom c2\le a+b',\quad \binom x2+\binom y2\ge x+y-2+2a+b'.$$
Uniqueness from FB1 gives $\sum(xy-c)\le\binom t2-b-h$. The union of two distinct common labels determines the outside triple and both groups, so $\sum\binom c2\le\binom h2$. Put $\delta=D-2z-\binom t2+b+h$. Then $\sum a\ge L=\max(0,\delta)$ and $\sum(a+b')\ge T=\max(L,D-3z-\binom h2+\delta)$. Two same-group contacts and the far face share a union and form a negative triangle, giving at least $D-2z+L+T$. Maximize with FL4's bound of the same type. With $w$ graph edges outside the chosen star, group triangles through its center are determined by the opposite edge and all others use outside edges only. Thus at most $w+\binom w3$ occur. Each nonzero $a+b'$ extends one such negative triangle, whose union is unique. Hence $T\le(j-3)_+(w+\binom w3)$. Only an upper bound for $j$ is needed and this applies at every exterior size.

## XC5 Degree nine and 21 faces outside the first ridge

By PF3, ST5 and WT3 a subfamily-minimal counterexample with $p\le9$ satisfies $p=9,m\ge31$ with at least twelve faces outside the core. Inv2 excludes $m\ge77$ since $m^2-75m-100$ is already positive and increasing. For sizes 31–76 deg9.py calls fastcross.actual, using PF2 for at most twenty graph edges and FL5 star removal otherwise. Retain every internal negative triangle of the remaining graph and bound mixed positive triangles by the lesser of residual graph adjacency count and the allowance paid for star crossings. Thus the recursion may use a signed sum upper bound. All 46 sizes have no survivor. At $y=21$ take $p\ge10$, still using FB2 placeholders with group cap reduced to nine. All 143 positive square budgets in fastcross.py are excluded. Hence $m\ge32,y\ge22,p\ge10$.

The accelerated reruns of deg9.py and fastcross.py also use XC4 and the following filter. Put $c=\min(p,1+\min(2t-13,q,t,p))$. Same-group contribution is at most $cb/3$. At least $(\ell-t)_+$ near faces have double contacts, each giving a negative triangle with two first-clique faces. For strict threshold $R$ after subtracting the first clique, necessarily
$$6(R+(\ell-t)_+)<2(p+2)A+2c(e-A)-(2c-3)D.$$
by FL4's far positive bound and $b\le e-A-D$. One can add six times the purely far negative floor on the left. First put $D=0$ to obtain a floor for $A$, then for each $A$ obtain a cap for $D$. Conditions $t\ge9,q\ge1$ ensure $c\ge2$. In placeholder mode $p$ only relaxes other ridge extension counts in these bounds. For each $S$ combine RU2, ST2 and XC3. The final $F_0$ agrees with the far capacity. Two comparisons may use different stars, only relaxing the test.

## EX1 Exterior sizes 22–24

After TS4 take at least seventeen faces outside the core uniformly. For $y=22,23,24$ the group caps are therefore 5, 6, 7. The earlier first two rows relaxed by one. The independent program uses the proven caps directly. For each case scan $0\le x\le\binom y2+2y$ as in FB2 with actual degree floor ten and use XC4.

## WG1 Variable weights and shared rows

In WT1 replace $1+l/2$ by $1+\alpha l$ to obtain $t=w/(1+\alpha l)$ in TS1, retaining convexity and increment bounds. For $n=17,18,19$ take $g_0=35-n$ and $L=14,14,13$ respectively. EX1 gives $p\le g+n-25$. In Inv2 at $g-g_0+L-2$ the left side is at least $(g-g_0+L-2)(L-10)$, which at baseline is at least $2(g_0-1)$ and has slope greater than two. Thus take $L$ for the baseline leading value. Apply Graph with WT2 truncation for the others.

Replace the second stack in TS2 by $\sqrt\alpha HC$. If there is a common graph edge orient to give that coordinate one. With no extra edge the two common vertex coordinates of the image are opposite units. One extra edge cancels one endpoint, two cancel both. In the orthogonal difference and sum basis, the three common rows on these types are $(1,\gamma,0),(1,\gamma/2,\pm\gamma/2),(1,0,0)$ with $\gamma^2=2\alpha$. Private-row diagonals are $0,1+\alpha,2$. Charge full trace on shared rows and only the first five private terms to save at least $(2-2\alpha)(s-5)$. Disjoint column sets of different cliques permit addition of savings by subadditivity of the first five terms on the row side.

## WG2 Least compressed value

For each $s$ the saving routine in spec19.py scans the number $v$ of columns with extra edges and the number $u$ of those with exactly one. Total trace is
$$(1+2\alpha)(s-v)+(2+2\alpha)u+3(v-u).$$
Compress repeated columns to $\sqrt{s-v}\,c_0$ with $c_0=(1,\gamma,0)$. By diagonal monotonicity after removing the first five at least the $v-5$ smallest positive private diagonals remain when $v>5$. If compression retains a sixth term also use the smallest eigenvalue. Subtract the target and the diagonal floor from total trace to compute the required $\rho$. A minimum-eigenvalue test is needed only if positive. Take a linear functional $a$ on shared rows and express $\sqrt{s-v}\,x a^\top c_0$ as its inner product with the combined shared output less all $y_i a^\top c_i$. Cauchy gives the sufficient condition
$$(s-v)(a^\top c_0)^2\ge\rho\left(\|a\|^2+\sum (a^\top c_i)^2/(d_i-\rho)\right),\quad \min d_i>\rho.$$
Try $(0,1,0)$ first and additionally $(-1,4,0)$ only at half weight, when squared inner products on both positive diagonal types equal one. Also check the two other ridge bounds $6,10+2\alpha s$. At half weight $s=6,7$ save $29/20,5/2$ respectively, and sizes at least eight save $s-4$. At weight 0.3 save $7(s-4)/5$ from fourteen on and use the basic bound at thirteen. The eighteen-face comparison uses the weaker basic bound to agree with the original table.

## WG3 Residual second and third moments

In TS3 one may also test the determinant $(U-s)(U-z-2)\ge z/s$ with both factors nonnegative. For $s=n-2$ subtracting the all-ones clique leaves a zero principal clique block. Positive and negative indices are both at most two, trace two and squared trace moment at most $4+2\cdot4=12$. Positive trace $a$ satisfies $a^2+(2-a)^2\le24$, hence $a\le13/3$. Restore the rank-one block. The fourth eigenvalue is at most zero and the first three sum to at most $s+13/3$. Add the prefix length to this cap for shifted prefixes three to five, retaining monotonicity.

Let the remaining $z$ faces have maximum ridge degree at most $t$, let the exterior maximum negative clique size be $j$, and put the residual edge cap $a=\operatorname{edge}(z,\max(j,t))$ and total edge cap $E=\binom s2+2z+a$. If the first two values sum above positive $q$ then their square sum exceeds $q^2/2$ and cube sum exceeds $q^3/4$, since equality minimizes both at fixed positive sum. The smallest value is at most $2-j$, hence $V=n+2E-q^2/2>(j-2)^2$. Pure residual positive triangles number at most $(t-2)a/3$ and mixed ones at most $a$. Two clique faces and a residual face cannot share a ridge, and the ridge of two residual faces admits at most one clique face. The cubic moment therefore also requires
$$q^3/4-n-6E-6\binom s3-2(t+1)a+6\binom j3<V^{3/2}.$$
The bound2 routine enumerates $2\le j\le n$, excluding by squaring nonnegative rationals. For eighteen faces at $s=7$ use $q=18.7$. For nineteen faces at $s=6,\ldots,10$ use $18.3,18.4,18.7,18.7,18.9$ respectively. The last two require $t\le6$. Otherwise choose seven residual faces sharing a ridge and save another $5/2$ by WG1 and WG2, restoring the ordinary second prefix.

## WG4 Tables

The program spec19.py reads intervals, caps, weights and branch identifiers only from the fixed constant table, checking each actual $s$. Enumerate both spectra by WT3 differences without deleting dominated vertices and recurse on remaining coordinates to match. The log logs/spec19.json covers 17, 18 and 21 cases, the last including two double branches. Minimum slacks from 45 are respectively $17/700,1/9600,29403/3777200$.

The outputs for XC5 and EX1 in logs/fastcross.json give respectively 143, 158, 175 and 192 positive budgets for 21, 22, 23 and 24 faces. All pass. Thus $p\ge10,y\ge25,m\ge35$. The hypotheses of WG4 hold and together the bounds give $g\le m-20$.
