# Fifth ridge degree

## DG1 Five ridges

Let the fifth largest degree be $s\ge17$, with five columns $B$, Gram $G$ and span projection $Q$. After row removal let $W$ have covered block $J$ and $y\le160$ remaining faces by TR1 and TR3. Let $f$ count far pairs and $t_X$ be coverage multiplicities. The deficit $\Delta=10-\sum(t_X-1)$ is at least $f+\sum\binom{t_X-1}2$ by uniqueness of a common extension. With common core TW4 gives $y\ge21$. If all are near without a core, fix a near pair and a ridge missing their core. This third ridge must lie in their union face, as must every ridge near all three, giving at most four repetitions. If noncore deficit were at most two, H2 forces four ridges with a core. The fifth has at most one extension containing that core so at most seven repetitions occur, impossible. With just one far pair the other three must choose one point of each difference and agree pairwise on a side, impossible in a two-by-two grid. Disconnection forces at least four far pairs. Connectivity gives union size at most $d+3$ and upper endpoint four by RU1. Otherwise use UN3.

For complete core coverage without deficit, core with deficit, all near without a core, connected with far pairs and disconnected respectively, use $(D,F,h,\omega)$ for minimum deficit, minimum far count, covered upper endpoint and the next loss:
$$(0,0,4,4),(1,0,4,5),(6,0,4,5),(3,2,4,22/5),(4,4,5,22/5).$$

## DG2 Five-column compression

The diagonal of $M=B^\top WB$ cancels the off-diagonal square sum in $G^2$ since only diagonal $1-t_X$ survives within a clique. Put $K=G^2+M-(s-\omega)G$ with diagonal $s_i(s_i-s+\omega)$. Far pairs give at most four contacts plus three intermediates, magnitude at most seven. Near pairs without a common face give a matching plus three, at most $\min(s_i,s_j)+3$. With common face $O$ multiply by $\sigma=G_{ij}$. The $M$ contribution is $1-t_O-b$ with $b$ surviving matches by negative triangles. Each intermediate through $O$ contributes one, others require a common core and contribute minus one by graph incidence signs after core deletion. Thus
$$\omega-6\le\sigma K_{ij}\le s_i+s_j-s+\omega-1,$$
using $b\le\min(s_i,s_j)-1$ and intermediate sum in $[-3,t_O-2]$. For zero-deficit core all intermediates are negative and $t_O=2$, reducing the upper endpoint by three.

Congruence with diagonal factors $\sqrt s/s_i$ gives diagonal at least $\omega$, far entries at most $7/17$ and near at most $1+(\omega-1)/17$ by setting both degrees to their minimum $s$. The last bound becomes one for zero-deficit core. Use row sums for integer losses. For fractional loss the off-diagonal matrix is traceless so its squared norm is at most $4/5$ of the trace of its square by Cauchy. Use at least two far pairs. fivedeg.py checks the endpoints, proving $K\succeq0$ and lower bound $s-\omega$ for $N$ on the column space.

## DG3 Cross squares

Normalize the columns to $Z$ and put $X=\|QJQ\|_F$. H6 gives $\operatorname{tr}(QJ)\le\sqrt{20}X/17$. For column $i$ with $f_i$ far pairs each common face removes a potential external matching position. Thus $\|Jb_i\|^2$ is at most
$$4s_i-f_i(s_i-2)+\sum_{X'\supset R_i}[(t_{X'}-1)^2-(t_{X'}-1)].$$
Divide by column length squared and sum. DG1 and normalized Gram lower endpoint $1-4/s$ give $\|JQ\|_F^2\le(20s+10\Delta-2f(s+3))/(s-4)$ maximized at 17. In the core case the correction sum vanishes. Use $R+10(\Delta-D)/13$ with $R=(340+10D-40F)/13$ without a core or $R=340/13$ with one.

Write $C$ for the cross block and $c=\|C^\top B_U\|_F^2$. TR2 on five cliques gives $\|C\|_F^2+c\le10y,c\le5y$. With a core at least 21 faces omit a core point. For one omission contacts correspond to edges on the three exterior points, with contributions from edge count and number of designated degree-one points totaling at most four, the latter at most two. More omissions give zero. Thus decrease the two bounds by 126 and 63, writing $M_0,c_0$ for the resulting bounds.

Let the leading five projection have loss $\delta$ on the column space and complementary compression $P_0$. Its cross squares are at most $\delta-\delta^2/5$ by Cauchy on five eigenvalues. Complete squares on both cross terms with $u\ge4$, using leakage square bound $R+10(\Delta-D)/13-X^2+c/13$. By $\sqrt{20}X/17-X^2/u\le5u/289$ and the nonpositive coefficient of excess deficit,
$$S_5(N)-m-10\le-y-D+(R+c/13)/u+5u/289-(s-\omega)\delta+\operatorname{tr}(P_0W)+u(\delta-\delta^2/5).$$

## DG4 Fifth degree at most 16

For $W-(s-17)I$ the residual ridge degrees are at most $s$. Solve Inv2 and subtract the shift. The resulting radical expression is nonincreasing in $s$ so the residual top is at most $\alpha=\min(y,(17+\sqrt{217+8y})/2)$, zero if empty. Proper subfamily prefixes are bounded by $a_i=\min(i\alpha,y+\binom i2)$. For a rank $j$ projection let residual compression values $v_i$ decrease, padded with zeros. Trace rearrangement and summation by parts give contribution at most $\sum(a_i-a_{i-1})v_i$ with cross squares $\sum v_i(1-v_i)$. Choose $1\le k\le52\le13u$. Thus the shifted prefix plus $c/(13u)$ is bounded by
$$M_0/k+jh+\sum_{i=1}^j\max_{0\le v\le1}\{(a_i-a_{i-1}-h)v+kv(1-v)\}.$$
Clip each parabola vertex to the unit interval, rounding the radical up to five decimals. At rank zero use $c_0/(13u)$. At rank one one may use $y+5$ from UN3 with the same allowance.

Tangent $\delta^2$ at $x/4$. Since $P_0$ is a positive contraction of rank at most five, it suffices for all integers $0\le j\le5$ that these bounds do not exceed
$$y+D-R/u-5u/289+j(17-\omega-u)+ux(8j-x)/80.$$
The program fivedeg.py first optimizes integer $k$ separately by rank, then chooses common $2u=30,\ldots,8$ and $x=0,\ldots,10$. In logs/fivedeg.json the five classes in ascending $y$ give 763 successful witnesses. DG3 contradicts failure. Hence the fifth ridge degree is at most sixteen.

## SQ1 Adding a column back

Let unit $u$ satisfy $u^\top Au\le0$. If $T_j(A)\le B,T_{j+1}(A)\le B+L$ and $s>L\ge0$ then adding $suu^\top$ gives $T_{j+1}\le s+B+\|Au\|^2/(s-L)$. Pad with zeros. For a leading $j+1$ projection loss $\delta$ off that direction leaves orthogonal trace $j+\delta$ with interpolated contribution at most $B+L\delta$. The rest costs at most $s(1-\delta)+2\sqrt\delta\|Au\|$. Complete squares.

## SQ2 Necessary costs

In the regular TR2 branch let $c$ count only column two with integer $0\le c\le y$, increasing the allowed $L=\sqrt{4y-c}$. Put $m\ge M,t=D+y,A=M-t,L_1=1+\sqrt{2t}$. Use only for $D>L,A>L_1$. The second unit column has covered output squared at most one near or $2/D$ far, and nonpositive self form. Adding it back by SQ1 gives four sum at most $t_1+39/4+E$ with $t_1=m-s_1\le t,E=(D+c)/(D(D-L))$, allowing one fewer face when near. If the fifth exceeds $L_1$ eliminate the first clique zero block for five sum at most $t_1+10+2t_1/L_1$. Since $L_1^2-2t\ge L_1/4$ this still lies below the four bound plus $L_1$. The first unit column has output squares at most $t_1/s_1$ and zero self form. SQ1 again with $s_1\ge A$ requires $E+t/[A(A-L_1)]>1/4$. This uses no prior 279-face conclusion.
