# Refinement by single contacts

## RF1 Restoring columns and completing cliques

Keep the JP2 interpolation. Given a bound $B\ge y_i+b$ for the prefix $j=5-i$, use as slope the minimum of $w+5$ and the larger root of
$$(x-h)(x-\binom{j+1}2+b)=M,$$
where $M>0$ bounds the squared crossing norm. Completing a previously deducted column adds only covered faces and leaves the residual family unchanged. Recompute later columns for the enlarged family. The residual $w$ is unchanged, so interlacing and the proper-subfamily bound still apply. After restoration restrict to the original principal block.

Let the column have squared length $s$, unnormalized quadratic form $-\rho$ and squared output at most $v+c$. Retaining the JP2 projection cross norm $\sqrt{\alpha(1-\alpha)}$ yields the top eigenvalue of a two-by-two matrix with diagonal $s-\rho/s,L$ and squared off-diagonal entry $(v+c)/s-\rho^2/s^2$. Thus a restoration allowance $s+E$ suffices if $s+E\ge L$ and
$$(E+\rho/s)(s+E-L)\ge(v+c)/s-\rho^2/s^2.$$
Alternatively complete the square as in JP2 and use the positive part of $(v+c-\rho(s-L))/(s(s-L)-\rho)$ when the denominator is positive. With $t$ faces outside the first clique and first degree at least $a$, take $L_1=1+\sqrt{2t}$, so $10+2t/L_1\le9+L_1$. Thus if $a>L_1$ and $E_1=t/[a(a-L_1)]\le1/2$, a fourth prefix at most $t+10-E_1$ suffices for exclusion.

## RF2 Single contacts for a near pair

Complete only the first clique. The second degree becomes $s=D+1-e$ with $s+y=t+1$. AP5 on both completed cliques gives $T_3(W_2)\le y+35/4$, preserved by interlacing. The covered block consists of an isolated $-1$ and a matching, so use $\rho=1,v=s$. For each remaining face $X$, let $c_X$ indicate a single contact with the second clique. Their sum $c$ gives the remaining squared output. Write $m_X$ for the number of contacts and $k_X$ for the quadratic form of the crossing column on the covered block. Let $\epsilon$ indicate a nongraph face. For $a_X=4-\epsilon-c_X$,
$$m_X\le a_X,\qquad 2a_X-m_X-k_X\ge c_X+2\epsilon.$$
A graph face has two neighbors in the first clique, $u=0,1,2$ in the second and $k_X\le2u$. Check the three cases. A nongraph face can touch only if missing a single vertex. If its three outside vertices include at most one designated vertex, then $k_X=0$ and there are at most two neighbors, only one for a single contact. If both designated vertices occur, the common face and a first-clique neighbor must occur. With no exclusive second-clique neighbor or with one, respectively, $(m_X,k_X,c_X)$ is $(2,-1,1)$ or $(3,-3,0)$ because the matching forms negative triangles.

By TW4 the original crossing count is at most $M=4y-21-c$. For $x>1$ the resolvent forms of the enlarged crossing columns sum to at most
$$[M-(c+42)/(x+1)]/(x-1),$$
using $(x-u)^{-1}\le(x+u)/(x^2-1)$ for $|u|\le1$. Let $L(v)=(\sqrt{225+64v}-7)/8$, so $(L-1)(L+11/4)=v$. Take $\widehat L\ge L(M)$ and $r=(c+42)/(1+\widehat L)$. We have $M-r>0$ since $M\ge3y-21,y\ge21,\widehat L>1$. At $x=L(M-r)$ the bound is at most $x+11/4$, allowing the RF1 slope $\min(w+5,x)$. If $E=1/4-E_1\ge0$, checking
$$(sE+1)s(s+E-L_2)\ge s(s+c)-1$$
satisfies the two-by-two test and gives the required fourth prefix. The singles routine scans integers from zero. The first surviving $c_0$ is a necessary lower bound without any monotonicity assumption.

## RF3 Restoration for a far pair

For $p\ge2$ complete both cliques. The third degree is $s=p+i$, where $i$ counts near neighbors. SR4 gives $n+19/2-i$. This clique has $i$ entries of $-1$, at most $s-1$ matches per near clique and two per far clique. Hence $\rho=i,v=is+2(2-i)$. Use two on the covered side when connected and three otherwise. With $c$ residual single contacts the crossing cap is $6n-c$. Restore and interlace back, bounding the third prefix by $y+19/2+E_3$. For column two use $s=D,\rho=0,v=2$, two on the covered side and crossing cap $4y-c$. The farfee routine takes the worst square-completion cost over all neighbor counts and integer single-contact counts, declining the test for a nonpositive denominator. RF1 excludes when the three costs sum to at most one half.

## RF4 Moment corrections

For near pairs in JM1 bound three positive tail terms by one and negative magnitudes by one, increasing the second- and third-power bounds by 9 and 21. RF2 reduces the second trace by at least $2(21+c_0)$, but JM2 already charges $J=\sum(h-u)(2v-\max(v,\min(2v,4)))$ old neighbors. At each cutoff deduct only another $2(21+c_0-J)_+$ and only for that comparison.

For far pairs the crossing block lies in a rectangle of size at most two by two. Double-contact signs cancel, giving rank at most one. Thus the third value is at most two, the fourth nonpositive and the bottom at least $-2$. Compression to the two constant directions gives second value at least $D-1$. The crossing block has zero trace there and squared output at most $4/D$. With top-two projection deficiency $\delta$, the excess over the two degrees is at most
$$-(D-3)\delta+2\sqrt{4\delta/D}\le4/[D(D-3)].$$
For $D\ge7$ take top-two excess $1/5$. The amount to allocate in JM1 is $y+49/5$. Charge only one power of two in each tail and use fractions directly.

## RF5 At most 115 faces

The fine5.verify routine reruns JM4 at $M=116$, using $y\ge38$ on the special branch. Check the principal blocks of two, three and four cliques separately in JM1, including the last batch after removing clique five. JP3 uses the actual $l$. For every survivor distinguish near and far cases according to the special-branch definition. Loop over $d\le D\le H$ and admissible $e$. Increase the first-degree floor to $\max(a,D,116+e-y-D)$. If it reaches $D+y-e$, LT4 excludes. Then use RF1–4. The program rounds roots upward by taking the floor after scaling by a million and adding one. Remaining slope calculations use fractions. For the second RF2 root first floor the radicand scaled by a million squared, then take the integer square root and add one, still an upper bound.

The log logs/fine5.json records 442 and 1,651 groups entering degree enumeration. Far restoration and moment comparison exclude 4,596 and 482 special cases. Single contacts, moment comparison and face counts exclude 6,814, 1,709 and 697 ordinary cases. Hence $m\le115$.

The preliminary refined.py omitted the three- and four-clique principal blocks after clique five. Its unresolved tuple was $(y,a,D,p,q,z,l,e)=(55,31,27,25,11,19,10,0)$. At $H=31,d=25$ the full rerun excludes this tuple using the first three cliques as a principal block followed by cliques four and five. The preliminary routine is excluded from the certificate list.
