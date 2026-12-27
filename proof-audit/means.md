# Averaging traversals and projection traces

## AV1 Traversals

Join ridges at distance one in the original graph, and at distances one or two in the auxiliary graph. Start with a specified auxiliary component, entering its original components in tree order after contraction. Entry loses at most two vertices and each internal step at most one. Continue the connected traversal of JE1, giving priority to covered components. Even when the visited set is disconnected an edge leads outside it until exhaustion. Thus for $h>0$ we have $\ell\ge r-2h+2+a$. Every initial ridge contains all vertices first lost on single faces. TRQ5 gives at most one contribution per noninitial covered face and at most two extensions per ridge. Without ridges $\ell=r+1$. Start at a face with most neighbors. Since $\lambda_k>k-1$, the maximum absolute row sum exceeds $k-1$, giving at least $k-1$ neighbors. Each saves one exception since a first loss cannot be counted twice. Deduct $(k-1)\epsilon^2/2$ from $V$.

Choose a ridge uniformly. For auxiliary group sizes $l_i$ the mean initial size divided by $k$ is $S=\sum l_i^2/(hk)$. The largest group is at least the largest original component and at least the number of designated ridges. Its normalized size is thus at least $\lambda=\max(\mathrm{first},\mathrm{lo}\cdot\beta_{\rm low})$. Since $\sum l_i^2\ge h+\max_i l_i(l_i-1)$ and the group count is at most $h-a$,

$$S\ge\max\{\epsilon+\lambda(\lambda-\epsilon)_+/\tau,\epsilon\tau/(\tau-x_{\rm low})\}.$$

Weight pairs (start, face $X$) by traversal probability and normalize by $\mathbb E\ell$. The facewise inequalities stay unchanged. Apply Cauchy and concavity under this distribution.

## AV2 Weighted trace

Let $p_i$ be the starting probability of auxiliary group $i$. A covered face $F$ belongs to a unique group $i$, has exception probability $q\le1-p_i$ and these probabilities sum to at most $2(1-p_i)$ per ridge. Let $\Pi$ project onto the ridge columns. Put $u=P\Pi e_F,v=P(I-\Pi)e_F$. Completing the square gives

$$q\|u+v\|^2\le2q\|u\|^2/(2-q)+2\|v\|^2.$$

Bound $\|u\|^2$ by the number of selected ridges contained in $F$ divided by $d-a$, $d=ks$. The first term sums over this group to at most $4l_i(1-p_i)/((d-a)(1+p_i))$. Uncovered faces have $u=0$. The saving of one occurrence on first-loss faces absorbs $1/\mu$. Both TRQ5 bounds apply. For weights in $[l_i/2,l_i]$ we have $p_i\ge l_i/(2h-l_i)$, so the second bound may use uniform $S$ even when the actual initial mean is smaller. Use the actual distribution for $V$. Combine it with the uniform guarantee for LS only when both hold for this distribution. Each alternative budget must meet this requirement separately.

For two groups $m,b$ with $b=1,2$ and $m\ge b+2$ take weights $w=m/3,q=(b+1)/2$. Auxiliary connectivity settles the connected alternative. Otherwise supports are disjoint and the smaller denominator becomes $d-b+1$. It suffices that

$$\frac{mq}{2w+q}+\frac{bw(d-a)}{(w+2q)(d-b+1)}\le\frac{2mb}{m+b}.$$

The weights program checks $13\le k\le19,m+b\le k$, restricting to $m=5$ when $b=1,k\ge17$, with $d$ from $m+b-1$ to $k+1+(m+b-3)_+$. The minimum margin across 1,986 tests is $144/1265$. Apply only in these ranges.

## AV3 Neighbor deductions

Following WN5 set $p'=(M+\kappa D_1)/(2hy)\le p$, where $M$ counts nonzero cross entries and $D_1$ single contacts. Take $\kappa=1$ below the threshold for $a$, otherwise $1/3$. Use zero for zero denominator. With box lower bound $\kappa_0$,

$$M\le2p_{\rm up}hy-\kappa_0 D_1,\quad D_1\le\min(1,2p_{\rm up}/\kappa_0)hy.$$

Multiply the AT1 quadratic cost coefficient by $\kappa_0$, divide the critical radius and direct square-completion slope by $\kappa_0$. Here $p_{\rm low},p_{\rm up}$ bound $p'$, so $p\ge p_{\rm low}$. At zero lower endpoint retain the original WN5 start.

Let $D'_i$ be $2y-\ell_i$ less the residual exception count. This is at least $|D_i|$, with another deduction when a neighbor contains the starting intersection. If each face has $m$ nearby ridges, $\sum m(m-1)\ge h^2yp^2-hyp$. Original ordered adjacent pairs cost at most $2k^2Wy$. At distance two a face missing part of the common intersection must miss one vertex and contain the rest and all four differences, at most $R-2$ choices. At distance three choose two differences on each side, at most nine possibilities. Larger distance is impossible. Remaining pairs at distance two contain their intersection in the face, so deduct again. Each $(i,F)$ is counted at most $h$ times. The mean is at least

$$py+\max(0,y\delta-(R-2)),\quad
\delta=\max(0,p_{\rm low}^2-p_{\rm low}\epsilon/\mathrm{lo}-2W/\mathrm{lo}^2).$$

Use zero for $\mathrm{lo}=0$. When positive the quadratic increases beyond the lower endpoint.

Select one representative per original component. In auxiliary groups with two or more representatives pair cyclically. Each start saves the sum of two representative counts less $R-2$ by the preceding argument. Other ridges save their own count. Among $n=h-a$ representatives let $z$ have no other representative in their group. Their mutual distances are at least three. Their total count $U$ satisfies $U\le(j+1)y/2+9z(z-1)/(2j)$ by $2jm\le j(j+1)+m(m-1)$. Thus the mean deduction reaches

$$2py-\{ay+(n-z)(R-2)+U\}/h.$$

The last two error terms can be bounded together by $h\max(R-2,9(h-1)/(2j))+(j+1)y/2$. For the sharper form separate $z=0$ and maximize the convex expression at $1,n$ otherwise. Begin with $2y$, add $2(h-kS)$, subtract $\mathbb E\ell$ and the deductions, then divide by $2k^2$. All coefficients of $v$ are nonnegative.

## AV4 Shared neighbors

Take $\kappa=1/3$. For the two candidates of each nearby pair the actual repetitions $B$ and absent candidates $L$ satisfy $B+L=2phy-M$ and $D_1\le L$. Remove pairs until all candidates exist uniquely, deleting at most $B+L\le3hy(p-p')$. For retained pairs whose face omits part of the starting intersection, two adjacent ridges cannot use that face. Both would miss the same intersection vertex on the face and their union would be a common candidate. At distance two a common vertex must also be missed. Thus at most $I=(j+1)y/2+(R-2)h(h-1)/(2j)$ such pairs remain. If originally $G$ pairs contained the starting intersection then $phy-G-I\le3hy(p-p')$, giving $py+G/h\ge3p'y/2-I/(2h)$. For the sharper bound use nine across groups, replacing the numerator of the second term of $I$ by $9h(h-1)+(R-11)h(kS-1)$. Give this bound weight $\min(1,8j/(R-11))$ against the basic budget to make the slope in $S$ nonpositive. Check every suggested integer $j$ rationally.

Among the $a$ nonentry additions, step $i$ has at most $c_i\le i$ repeated faces since its component has at most $i$ earlier ridges. When a vertex is lost only that vertex can be added in a repeated face. Hence $c_i\ge2$ requires no loss. Let $z$ be the minimum number of such steps over traversals, $0\le z\le a-1$. Total repetitions are traversal independent. Put the terms exceeding one last in a minimizing traversal to bound the total by $a+z(2a-z-1)/2$. For fixed $a$ enumerate $z$ or use the right endpoint for repetitions and left for the gain in $\ell$.

## AV5 Coordinate norm

In WN4 set $B^2=D^2+Q^2,c=\epsilon/g$. Cauchy bounds the right side by $B\sqrt{1-c+c\bar u}-\sqrt g\,\bar u/4$. If $4B^2c^2\le g-\epsilon$, its tangent at zero has nonpositive slope, giving $B\sqrt{1-c}$. Compare squares directly and keep the original coordinate tangent as an alternative.

## AV6 Component cuts

Every selected ridge has degree at least $k+1$. For an original component of size $j\ge2$ the least Gram eigenvalue is at least $k+2-j$. Use this in place of $2k-j+1$ in WN7 and the UN3 residual bound $j$, improved to one for an adjacent pair. The component routine bisects over 1 through $k^2$ to propose $w$, then checks each rectangle before returning a positive value. Otherwise use no positive bound. Across components the distance is at least two. At most two extensions on one side meet the other, each with at most two neighbors. Thus at least $\max(0,2jw+1-4j(h-j))$ edges lead to residual faces for a certified strict cut. LL2 gives an isolated ridge at least $1+\lfloor(k-1)^2/2\rfloor-2(h-1)$ distinct residual faces each contributing at least $1+\kappa$ to $M+\kappa D_1$. Component supports are disjoint, preventing duplicate charges. Starting from the empty partition, floorcost adds a positive part per round. Minimize at total size $h$ after exactly $h-a$ rounds. The component log covers all $h,a$ for ranks 13–23. If the lower bound for $\ell$ is nonpositive and no ridge is isolated then $a\ge h/2$, necessarily $r\le3k/2-2$. Exclude this range or prove $y>0$ independently. Use only $\Omega$ from the selected cliques, remainder bounds and cuts before establishing a first loss.

## AV7 Tree order and marks

Compute intersections component by component in AV1. In an original component of size $m$ with intersection $I$, the number $z=m-1-(r-|I|)$ of nonroot steps losing no vertex is independent of tree order. At least these steps remain lossless globally. Loss steps repeat at most one face. At lossless step $q$ adding $J$, for each repeated $J+v$ take the earliest old covering ridge $K_v=J-u+v$. From the third such ridge onward its introduction cannot lose a vertex. The first two already intersect inside $J$. The only possible loss is $u$, so the parent must contain $u$ but differ from $J$, hence is $J-w+v$, contradicting earliest coverage. Thus this step repeats at most $q+1$ faces. Summing gives at most $a+z_{\rm tot}(z_{\rm tot}+1)/2$ repetitions. This $z_{\rm tot}$ counts all lossless nonroot steps within the original components, whereas AV4 counts only steps with at least two repetitions and minimizes over traversals. The earlier bound still follows by placing lossless steps last.

Designate the $b$ ridges in a fixed $\Omega$ with just one internal extension. A retained pair of the second type in AV4 on one face cannot consist of two designated ridges. They would have distance two and union $\Omega$, placing the residual face inside $\Omega$ without both candidates. Thus one may use $(h-b+1)y$ for $I$ or remove $b(b-1)$ ordered pairs in that bound. Substitute the lower endpoint of $\beta=b/h$. When $b_{\rm low}<1$, the product $b_{\rm low}(b_{\rm low}-1)$ is nonpositive and still safe.

Set $p=h-b$. In the connected case retained pairs on the same face miss the same vertex and have distance two. Fix a nondesignated $K$ paired with a designated $J$. Write $\Omega'=K\cup J$. Then $K$ cannot lie inside $\Omega$. With one outside vertex in $K$ there are three choices of $\Omega'$. In each, at least four different extensions are covered by the two ridges at distance two. At most $R-2$ residual faces remain, with at most one designated partner per face. With two outside vertices $J$ must contain $K\cap\Omega$. Four vertices remain in $\Omega$. The two missed by $J$ must differ in the presence of the corresponding extension, giving at most four choices. More outside vertices are impossible. For a two-outside-vertex $K$ in a spanning tree rooted at a designated ridge, its parent is nondesignated. Parent and child cannot both be retained. Subtract their two ordered pairs from $p(p-1)$ to offset the fourth choice. This gives $(R-2)p(p+5)$, also immediate without designations.

For several components and $b\ge1$ all designated ridges are in one auxiliary group. Use the same argument there, allowing at most $\min(p,h-a-1)$ nondesignated original roots. Across groups each $K$ contributes at most $18b$ in both directions against the designated ridges. Add the excess over $8(R-2)$. Thus the numerator in free is

$$p(p+5)+2\min(p,h-a-1)+p(18b/(R-2)-8)_+.$$

Divide by $hk$ and multiply by $(R-2)\epsilon/(8j)$ for the AV4 error. Use this only for fixed $b$.

## AV8 Designated contribution

Suppose the original graph is connected, $\kappa=1/3,b\ge3$. A face $F$ containing the common intersection saves two. Missing more than one intersection vertex precludes contact. Missing just $x$ saves one. Each nondesignated ridge contributes at most two to $M_F+D_{1,F}/3$. Inside $\Omega$ each designated ridge contributes at most $4/3$. With at least two outside vertices at most one designated ridge can meet $F$, since it must contain the $r-1$ inside vertices and $x$. With one outside vertex $v$, write $F=\Omega-x-w+v$. Candidates for $J$ are the common face $\Omega-w$ and $J+v$. If the common face is absent each contributes at most $4/3$. If present, counting it once gives at most $1+b\le4b/3$. Thus per-face contribution divided by $2h$ is at most $1-\beta/3$ in the one-loss case. Use mean deduction $p_{\rm low}y/(1-\beta_{\rm low}/3)$ with no covered exceptions.

## AV9 Five high-dimensional tables

The mean programs through mean25.py use the AT9 upper endpoint and exclude ranks 22–26 from dimensions 48, 48, 50, 51, 53 respectively. Use threshold four for $\kappa$, combining the two WN6 criteria with AV1–AV4. For integer thresholds with no ridge and initial value $1+2\epsilon$, this value suffices since only an unselected-degree upper bound is needed. In each band subdivide $p'$ from zero to one, bisecting only on failure. A final upper endpoint zero denotes infinity. All five logs pass, completing rank 26 with WN12.

## AV10 Nine upper bounds

For $k=13,\ldots,21$ radial.py uses AV9 and AV5. The minimum threshold is $1+3\epsilon$ at rank 13 and $1+2\epsilon$ otherwise. Use this for the first five bands and the maximum of it and the initial table entry thereafter. The terminal entries never decrease. Check branches as in AV9. The resulting dimension caps are 46, 47, 48, 48, 49, 50, 51, 52, 53.

## AV11 Joint square completion

Use normalized columns $V$ as in TRQ4, $H=VV^\top$, range projection $\Pi$, $R=H-\Pi,T=\min(H,I),W'=N-ZZ^\top$. Let $\sigma\ge ks$ be a common lower bound for the selected degrees $m_i$. In UB4 take the value of $\sigma$ from UB1, which can exceed $ks$. Let $P$ be the leading rank-$k$ projection, $Q=(I-T)P(I-T)$. For nonzero eigenvalues $u\ge1/4$ and $0<\lambda\le\sigma\min(1,\min u)$ we claim

$$\sigma\operatorname{tr}(PTR)+\operatorname{tr}((P-Q)W')
\le h\lambda/2+(\|W'V\|_F^2+\sigma^2\|R\|_F^2/3)/(2\lambda).$$

The norms in this inequality are Frobenius norms. The columns of $V$ are independent by the exclusive faces in UB1. Since $H$ and $V^\top V$ have the same nonzero eigenvalues, $\sigma^2\|R\|_F^2=\sum_{i\ne j}\sigma^2\langle Z_i,Z_j\rangle^2/(m_i m_j)\le\sum_{i\ne j}\langle Z_i,Z_j\rangle^2$. Thus the Gram error bound holds with the same $\sigma$ throughout. For the upper limit on $\lambda$ it suffices to check the stronger condition $\lambda\le ks\min(1,\min u)$. The ridge blocks give $\operatorname{tr}(HW')=-\sum_{i\ne j}\langle Z_i,Z_j\rangle^2/m_i\le-\sigma\|R\|_F^2$. Write $P=A+I/2$. The constant is $[\sigma\operatorname{tr}(TR)+\operatorname{tr}((H-TR)W')]/2$, at most $-\operatorname{tr}(TRW')/2$ since $\operatorname{tr}(TR)=\sum_{u<1}(u-1)^2$.

In a nonzero eigenbasis of $H$ write $t=\min(u,1),\delta=u-1$, with inner block $M$ and lower cross block $B$ of $W'$. Pair the corresponding columns of $A$ with upper block $(t_i+t_j-t_it_j)M_{ij}+\sigma\operatorname{diag}(t\delta)$ and lower block $2BT$. Since $A^2=I/4$, Young gives $h\lambda/2$ plus the squared column norm divided by $8\lambda$. Multiply the remainder by $2\lambda$. Use $t^2\le u$ for the cross block and $1/4\le u$ off diagonal. For $m=M_{ii},c=t(2-t)$ subtract $um^2$ and include the constant to obtain

$$-(u-c^2/4)m^2+(\sigma c/2-\lambda)t\delta m+\sigma^2t^2\delta^2/4.$$

The middle coefficient has magnitude at most $\sigma ct|\delta|/2$. Completing the square bounds this expression by $\sigma^2\delta^2t^2u/(4u-c^2)\le\sigma^2\delta^2/3$. For $u\le1$ the difference after clearing denominators is $u(1-u)(4+u^2)$, and for $u\ge1$ use $4u-1\ge3u$. Sum over all coordinates.

By AT1 and AV3, $\lambda\ge\theta/(2s\kappa_0)$ absorbs the single-contact term, yielding $H_\theta=\lambda/k+(D+\alpha/3)/\lambda$. Check $4x\le3s,\lambda\le k(s-x)$. The isolated-ridge improvement applies only to the AV5 norm. There are at least $h-2a+(\text{largest component size}-2)_+$ isolated ridges, each with at least $S=1+\lfloor(k-1)^2/2\rfloor-2(h-1)$ residual neighbors. Starting at one saves $S-2(h-1)$ net. For two and $y<2S-9$ the intersection exceeds nine, forcing distance two. Starting in their group saves $2S-(R-2)-2(h-2)$. Do not transfer this saving to tangents from another distribution.

## AV12 Matching

When $u\in[1-d,1+d]$ throughout, use $(d,\rho,\gamma)$ equal to $(1/2,4/9,1/3),(2/5,1/2,1/3),(3/10,27/50,73/250)$ and require $\lambda\le\sigma/2$. In AV11 subtract $\rho\|V^\top W'V\|_F^2$ from the squared term and replace $1/3$ by $\gamma$. For off-diagonal terms the bilinear $(u+v)/2-\rho uv$ reaches at least $1/4$ at all four corners. For diagonal terms add $\rho u^2m^2$ to the difference and subtract $(\sigma/2-\lambda)u\delta m$, whose total is nonpositive by the AT3 negative triangles. The negative square has magnitude $A=u-\rho u^2-c^2/4$. The absolute linear coefficient divided by $|\delta|$ is $B\le\sigma(u-1)/2$ for $u\ge1$ and $\sigma u(1-u)^2/2$ below one. Use $c\le1$ and check endpoints. In the first case the upper and lower halves give $A\ge1/4,5/36$ and $B/\sigma\le1/4,1/8$ respectively. In the second $A\ge17/100,B/\sigma\le1/5$. In the third $A\ge687/5000,B/\sigma\le3/20$. Hence $1/4+B^2/(4A\sigma^2)\le\gamma$.

Exclusive faces in adjacent cliques match only by adjoining the same vertex. Orient through the common face even if absent. Retained edges agree in sign. With $b$ edges the two columns together cost at most $b/m_i+b/m_j$. Subtracting $2\rho b^2/(m_im_j)$ leaves at most $2(1-\rho)$ for $\rho\le1/2$. The first case gives spread $8\alpha/9+\mathrm{per}/s$. In the last two include the common-face diagonal. For a common face lying on $d+1$ selected ridges distribute its loss $d^2$ over the $d$ partners of each ridge, taking $d=0$ if absent. Then $|Z_i^\top W'Z_j|=b+d$. Put $u=(b+d)/m_i,v=m_i/m_j\le1$. Including Gram cost gives

$$u+v(u-2\rho u^2+2\gamma)\le\max(1+x/s,1/(2\rho)+2\gamma).$$

Use directed coefficients $5/6$ or $151/200$ plus nonneighbor cost $2\epsilon(\delta-\alpha)/s$. For degree bounds use the largest component minus one, including the AT2 denominator, internal sum and inner product. Keep $x$ for component counts. With component cap $m$ set $j$ equal to each size minus one. Convexity of $j(j+1),j^2(j+1)$ and $\sum j=a$ maximize the degree and square sums by filling up to $m-1$ and then taking the remainder.

## AV13 Star Gram bound

For each repeated face center a star at the ridge with largest coordinate magnitude $M$. Let $B$ be the sum of the other magnitudes. The signed outer product with diagonal removed has quadratic form at least $-2MB$. If $B\le M$ the full square reaches $(M-B)^2$, and otherwise the diagonal sum is at most $M(M+B)\le2MB$. Each star edge occurs at most once. The Frobenius bound gives normalized Gram loss at most $\sqrt{2W_0}$. At $z=0$ in AV7 each step joins at most one old face, so the incidence graph of ridges and repeated faces is a forest. Contracting the center edges preserves this property. Use the bipartite rectangular block norm to obtain $\sqrt{W_0}$. Take the better of this and the AT6 Gram lower bound only.

## AV14 Component weights

Take $\kappa=1/3$ and start by auxiliary group. A residual face containing the group intersection saves two. Missing two or more vertices prevents contact. Missing one saves one. When $b\ge3$ the AV8 argument applies inside the group of designated ridges. Weight that group by $l-b/3$ and others by $l$. Weighted sampling gives mean saving at least $p_{\rm low}hy/(h-b/3)$. A largest group of size $L$ has probability at least $2L/(3h-L)$ since $b\le L$. Use AV2 for the trace.

Alternatively weight each original component by $\max((j+1)/2,2j/3)$ and sum within groups. Consider just a missing vertex $x$. Nearby ridges in this component are $F-u-v+x$. Make $uv$ an edge and mark $u$ if $F-u+x$ exists. The contribution equals marked count plus one third of crossing edges. If all $j$ are nearby the edge graph is connected, so the bound is $j+1$ when all marked or $4j/3$ otherwise. For $d<j$ nearby ridges each edge component touches a distinct nonnearby ridge. Such a touching ridge must lose its unique outside vertex other than $x$ to become nearby, making its nearby neighbors mutually adjacent. Hence at most $j-d$ components occur. Each contributes at most $4/3$ per edge plus $2/3$, giving at most $4j/3$ altogether. For fixed $h,a$ and component cap $m$ the normalized weight sum is at most $M=t-x\min(1/2,m/(3(m-1)))$ for $m>1$, with $M=t$ for all singletons. The normalized mean starting size reaches

$$\epsilon+\frac{2\max(L'(L'-\epsilon),\epsilon(t^2/(t-x)-t))}{3M},$$

where $L'$ bounds the largest normalized group below. This follows from group weight at least $2l/3$ and both AV1 square-sum bounds. Use deduction $p_{\rm low}yt/M$ and the AV2 trace.

## AV15 Endpoints

Use edge25.py at dimension 50, edge49.py at 49 and lowEdge48.py and lowEdge47.py at 48 and 47. Each uses only its fixed cap. Take AV3 threshold two and round the residual count bound down again. For spectral left endpoint below $11/10$ use interpolation factor $(5t-1)/4$ clipped to $[0,1]$ at dimension 48. At 47 add $(24t-7)_+/24$ to the first value and cap at the last. Both are nondecreasing and preserve the start. For $h=0$ at 48 and 47 bound unselected degree by the floor of the actual first threshold throughout. At 47, $\operatorname{tr}((N-I)^2)\le y\Delta$ and $S_{24}(N)>y+276$ give $\Delta>(y+252)^2/(24y)\ge42$, saving 42. For $h>0$ use AV6 singletons with at most $2a$ nonisolated ridges. Since $r\ge47$, $\ell>0$. Split boxes crossing $h=0$ to keep denominators positive. The four logs pass. AV9 and WN12 now complete rank 25. Rank 24 retains dimension 46. The original edge46, edge47 and edge48 trials with ordinary interpolation failed and were discarded. The specialized thresholds are implemented in edgeLow.

## AV16 Dimension 46

In the AV15 rule for 47 change the first value on $[1.35,1.50]$ to 1.38. The bound $\ell\ge46-2h+2+a$ can be nonpositive only at $h=24,a=0$. Split this box first. All are isolated and each ridge has at least $265-46=219$ residual neighbors. Two faces of a clique supply the exceptional parameters. Use just the residual cap and isolation test without dividing by $\ell$. For $h=2$ a smaller clique of size at most 47 leaves at least $265-47=218$ neighbors. Otherwise use the adjacent cut $D=48,w=225$ or nonadjacent single-ridge count $265-2$. With $\kappa=1$ each residual neighbor contributes at least two, so $2p_{\rm up}y\ge218$ suffices. For $h=0$ the AV15 degree bound increases for $y\ge465$ and exceeds 46 there. Deduct 42 through 464 and 47 thereafter. See lowEdge46.py and its log.

Here are the details of the adjacent cut used above. In WN7 take $k=24$, $j=2$ and $R=1$. Both degrees are at least 48, so the two-column Gram matrix has least eigenvalue at least $48-1=47$. For $i=0,\ldots,23$ and $i\le x\le i+1$, put

$$F_i=(22-i)x-47z+93+\binom{i+1}{2},\qquad Q=x-z^2/2-(x-z)^2/22.$$

The minimum of $F_i$ for $0\le z\le\min(x,2)$ occurs at $z=\min(x,2)$ and one of the two integer endpoints in $x$. Both endpoint values are positive. To check $F_i^2-3600Q$ we may enlarge the domain to the full rectangle $[i,i+1]\times[0,2]$. Its quadratic part is positive definite since it contains $1800z^2+3600(x-z)^2/22$ in addition to a square. Test the four corners, the stationary point on each edge if it lies on the edge, and the solution of the two linear gradient equations if it lies in the rectangle. The smallest value over the 24 rectangles is $41400/5771$ at $i=3$, $x=22355/5771$, $z=2$. The positivity check can also be run from the proof-audit directory with `python -B -c "from moderate import split; split(24,2,225,48,1)"`. Thus WN7 gives $4e\phi>F_i^2\ge3600Q\ge3600\phi$, hence $e>900$. Each outside face has at most two neighbors on each of the two ridges. There are therefore at least $\lceil901/4\rceil=226$ outside faces, more than the required 218.

## AV17 Integer thresholds

CI5 gives maximum degree at least $k+1$. In a fixed spectral band and shift $b\ge1$, choose the largest $i\le k$ with ridge degree above $k+(i-b)_+$. Thus $h\ge1$. The cap $s_b\ge2$ never reduces this threshold. Selected degrees reach $k+1+(h-b)_+$ and the next, if present, is at most $k+(h+1-b)_+$. Use the corresponding lower and upper rounded endpoints for $s,u$. With $x$ bounding $a/k$ above, check $s>x+3\epsilon$ on every box. At $h=k$ the selected lower bound suffices since the residual-degree terms vanish in TRQ2. The bands start at $(k-1)/k$ with successive endpoints 0.97, 0.99, 1, 1.01, 1.03, 1.10, 1.23, 1.35, 1.50, 1.75, 2 and infinity.

Start visit on $[1,k]\times[0,k-1]$, restricting $a\le h-1$. Largest component size ranges from $\lceil h/(h-a)\rceil$ to $a+1$. Bisect unresolved boxes before enumerating individual sizes. The maximum designated count divided by $h$ is $\beta$. For fixed $h$ enumerate integer $\beta h$ from the ceiling of the lower endpoint to the floor of the upper endpoint. Split $p'$ continuously and require both halves to pass. The AV7 lossless count ranges from zero through $\max(a-1,0)$ since a nontrivial original component loses at least one vertex. Enumerate or bisect as needed, taking upper endpoints for repetitions and lower for first losses. Without a positive denominator use AV6 and residual bounds only. Then $h\ge(r+2)/2,a\le2h-r-2$. Here $r\ge24,k\le23$ and each row has $n>3k/2-2$, hence $h>2a$. An isolated ridge forces nonempty residual support. From $y<k^2V$ infer $y\le\lfloor k^2V\rfloor$. A small positive addition in updating $T$ only weakens the bound. Check all corners and positivity after floating-point proposals.

## AV18 Ranks 22 and 23

AV9 excludes $r\ge48$ for both. Use group23.py with $b=7$ at 47, sm23_44.py calling small23 with $b=4$ at 44–46, and sm23_42.py calling group23 at 42–43. Split where small denominators prevent a uniform check. Use AV3 threshold two for the directed ratio, AV7 for $\beta$, AV5 for coordinates and AV6 first. The sync22 calculation also takes the better of AV11 and the original estimate, with $b=4$, testing 42–47, 41, 40, 39 in sequence. Each log covers twelve bands, joining WN13. Testing the large box directly with small23 failed, so the three ranges use the separate entry points above.

## AV19 Nine ranks

The programs sync13, sync16, sync19 cover 13–15, 16–18, 19–21 respectively via sync22.run with $b=1$. Begin at 40 for $k\le19$ and 42 for $k=20,21$. Use the nine AV10 caps. The logged goal is the fraction $n/k$. Its reduced denominator need not equal the rank.

## AV20 Matching certificates

Use $b=4$. Replace the AV12 adjacency bound by largest component minus one only in degree terms. When merging average degree and squared sums the three AV12 choices have mean coefficient at least $151/200-2\epsilon/s>0$ (for the five EF2 choices use $33/50-2\epsilon/s>0$). Combine the negative average term of per with the positive terms. AV13 changes only the projection update denominator. Use $\lambda=\max(\sqrt{k\cdot\mathrm{spread}},\theta/(2s\kappa_0))$ and apply matching only when $\lambda$ does not exceed the corresponding cap. The discarded match21 draft incorrectly used the improved spread in the fallback estimate. Outside the joint estimate match.py uses the original $D+\alpha/3$. Pair any AV14 change of start with the AV2 guarantee.

The match log covers rank 21 dimensions 37–41, m20_37_41 and m20_35_36 cover rank 20 dimensions 35–41, and m19_36_39 covers rank 19 dimensions 36–39. The combined m20_35_41 trial failed. Both subranges were rechecked separately.

## AV21 Isolated starts

For $h\ge3$ start in the auxiliary group of an isolated ridge $J$. With group size $l$, its count is $n\ge n_0=u-2(l-1)$ where $u=1+\lfloor(k-1)^2/2\rfloor$. Each outside ridge has at most $y-n+9$ neighbors. For any other ridge inside the group, common neighbors with $J$ saving only one must miss the same common vertex. There are at most $R-2$ such faces (at most nine at distance three). Each remaining neighbor contributes at least one to $D-n$, where $D$ is the total residual deduction. Hence

$$p_{\rm low}hy\le n+(h-l)(y-n+9)+(l-1)(R-2+D-n).$$

For $l>1$ the coefficient of $n$ in the resulting lower bound on $D$ is $(h-2)/(l-1)\ge0$. Use $n_0$ and $D\ge n_0$. After outside costs this gives seen plus extra in isolate.py. Substitute the upper bound for $y$ since the deduction slope is at most $l/(l-1)$. For $l=1$ the constant is $(2-h)u+9(h-1)<0$, so failure at the upper bound implies failure below it. The program assigns $2Y$ to this impossible branch. Take the weakest guarantee over $l=1,\ldots,h$ and use only without trace.

## AV22 Rank nineteen

After AV20 use m19_34_35.py calling isolate with cap 35 and the additional AV21 bound. The log verifies dimensions 34–35. The wider m19_34_39 trial did not pass.

## AV23 Connected configurations

Let $h\ge4,a=h-1$. At $z=0$ each new $J$ loses a vertex $x$. All common candidate faces with earlier ridges equal $J+x$. Over candidates containing $d\ge2$ ridges we have $\sum(d-1)=h-1$ and edge count $\sum\binom d2$. Without a universal face the count is at most $\binom{h-1}2+1$ (class one). With a common candidate $O$ absent there are no repetitions (class two). If present (class three), a residual face one step from $O$ has common neighbor $O$, another $s$ neighbors and contribution $(h-s)/3$, totaling at most $h+1$. At distance two at most two ridges contribute. Thus $M+d_1/3\le(h+1)D$. For $z\ge1$ there is no common candidate (class four).

In classes one and four with $D=1$ use AV14. If $d<h$ ridges are nearby the contribution is at most $(4h-2)/3$. Otherwise the edge graph is connected. All marked gives at most $h+1$, two or more unmarked at most $h-1+h/3$, and a single unmarked vertex has degree below $h$ since otherwise there is a common face. Thus $(4h-1)/3$ suffices. For $\beta=1$ the corresponding existing faces in $\Omega$ number from two to $h-1$. If all were distinct, each complementary pair would have just one present endpoint. Connectivity would force identical missing endpoints, impossible. Repetition is at most $h-2$ since any common extension lies in $\Omega$. For $F$ inside use $h-1+h/3$. With one outside vertex contributing ridges avoid the same complementary vertex, leaving at most $h-1$. AV8 gives $\max(h,4(h-1)/3)$. Otherwise at most one contributes. Thus use $(4h-3)/3$.

If $m=2,h=2a$, all original components are pairs. Give each weight $3/2$, uniform per ridge. For largest auxiliary group at least $B\ge2$ the square sum reaches $B^2+2(h-B)$ and the deduction weight sum is $3h/4$.

## AV24 Connected case checks

After fixing the largest component and $\beta$, connect.py tests all four AV23 classes when the general connected test fails. Use sm13_34 with $b=2$ for ranks 13–15 dimensions 34–39, sm16_34 with $b=4$ for rank 16 dimensions 34–39 and rank 17 dimensions 33–39, sm18_33 likewise at rank 18 dimensions 33–39, and sm19_33 at rank 19 dimension 33. Recompute the full $p'$ range for each.

## AV25 Grouping the original components

Fix $h,a,m$. Enumerate nonincreasing partitions of $h$ into $h-a$ positive parts starting at $m$. Recursively place the first part alone or insert it into any existing group. Sort and deduplicate. Deleting this part reverses the construction for every grouping. The partition program verifies totals 1, 3, 6, 14, 27, 58, 111, 223, 424, 817 and 1527 through $h=11$. Discard groupings with largest group below $\beta_{\rm low}h$.

For parts $j_i$ in one group set $L=\sum j_i$, take $w_i$ from AV14 and set $c=\max(L/2,\max w_i)$. Let $P$ be half this group's $M+d_1/3$. For $D=1$ let $n_i$ count nearby ridges per part. Then $P\le\sum\min(n_i,w_i)$. Enumerate $0\le n_i\le j_i$ to bound $(P-c)_+\le B\sum_{i<j}n_i n_j$, with zero left side at zero denominator. Distinct original components share at most $R-2$ neighbors with $D=1$ per ridge pair. At $D=0,2$ use $P\le cD$. Weighting by $c$ gives net saving at least

$$\frac{p_{\rm low}hy-(R-2)\sum_{\rm groups}B\sum_{i<j}j_i j_j+2\sum cL}{\sum c}-2h.$$

Each $c\ge L/2$ and $c\le L$, satisfying AV2. Substitution at $Y$ is valid. When all parts are pairs round the largest group lower bound up to an even number.

If all ridges are isolated and $Y<2s_0-9$, $s_0=u-2(h-1)$, all pairs have distance two. For $D=1$ each residual face has nearby count $n\le h/2+n(n-1)/(2(h-1))$ by $(h-n)(h-1-n)\ge0$. For $D=0,2$ take $n\le hD/2$. Summation gives net saving at least $2p_{\rm low}y-(R-2)$ with just one group.

## AV26 Isolation and connectivity refinements

Consider one component of size $m\ge3$ and $h-m$ singletons. A separated singleton has count at least $U$ ($u$ for just one, otherwise $s_0$). Each ridge of the large component shares at most nine faces with it. Therefore $(p_{\rm low}h-h+1)y\le9m-(m-1)U$. Force one group only if the constant is negative and substitution at $Y$ still contradicts this. Then use the AV14 weight sum or AV25 single-group bound.

In class two the normalized columns are orthogonal. Take $\rho=1/2$ in AV12 with zero Gram error and no common-face diagonal. Normalized matching sizes satisfy $u+v-uv\le1$, giving directed cost $1/2$. Still require $2\lambda\le\sigma$. Subdivide class four at $h\ge6$. If clique number $q=2$, endpoint degrees on each edge sum to at most $h$, giving at most $h^2/4$ edges by Cauchy. For $q\ge3$ a clique shares an $(r-1)$-core or an $(r+1)$-candidate face. Fix a pair and observe that third ridges of different types are nonadjacent. Each outside ridge contacts at most two. For a noncomplete graph the edge bound $\binom q2+2(h-q)+\binom{h-q}2$ is maximized at an endpoint and is at most $\binom{h-1}2+2$. The complete case here has a common core, $z=h-2$ and at most three ridges in $\Omega$. Class five therefore needs only $\beta h\le3$.

## AV27 Two separated components

For size $m\ge4$ plus a pair, auxiliary connectivity gives net saving $p_{\rm low}hy/(2m/3+3/2)$ by AV14. If separated, use the pair cut $D=24,w=125$ at rank 19 only when selected degrees reach 24, as rechecked by partition.dual. The cut has strictly more than $2\cdot2\cdot125=500$ edges, all with outside endpoints in the residual family. Each outside face contributes at most two edges to each ridge clique. If each ridge had at most 125 distinct residual neighbors, the cut would have at most $2\cdot2\cdot125=500$ edges. Thus one ridge has at least 126 distinct residual neighbors. Call that set $A$. The large component contribution $P$ sums to at most $9m$ on $A$. Outside, $P-mD/3\le m/3$ per face by the bounds $0,2m/3,m$ for $D=0,1,2$. For weights $w=m/3,q=3/2$ the traversal thus gives

$$\frac{p_{\rm low}hy-w(y-126)-9m+2(wm+3)}{w+q}-2h.$$

The slope is at most two. Check the special AV2 inequality box by box for these smaller weights. Take the lesser guarantee over the two cases.

## AV28 Seven endpoints

Use compact13 through compact16 with $b=3$ at dimension 33, compact17 and compact18 with $b=4$ at 32, and ref19 with $b=4$ at 32. Use AV25–AV27 with constants for the actual rank. At rank 19 the coarse check was insufficient for $h=9,a=8$. The refine program uses $z=0$ in classes one through three, each integer $z$ in class four and the unique $z$ in class five. An unresolved proportion interval of width $1/32768$ causes failure. All seven accepted logs pass.

## AV29 Combining adjacent pairs

As in AT3 let the normalized Gram matrix satisfy $H=I+R\succeq(\gamma/s)I$ and $f=s/\gamma\le2$. Expand $\|\sigma QR+W'Q\|^2$ using $\operatorname{tr}(RM)=\operatorname{tr}(RV^\top W'V)-\operatorname{tr}(R^2M)$ and $\|M\|\le kc$. The unscaled upper bound is

$$f\|W'V\|_F^2+2\sigma\operatorname{tr}(RV^\top W'V)+\sigma^2(1+2c/s)\|R\|_F^2.$$

After division by $k^2$, residual and nonadjacent ordered pairs contribute at most $(d_1+2\epsilon t(\delta-\alpha_{\rm actual}))/\gamma$, where $d_1$ counts ordered single contacts divided by $k^3$. At $\kappa=1/3$ each such contact saves at least $2/3$ from the full contribution, giving $d_1\le3(1-p_{\rm low})tv$.

Adjacent ridges without a common face cost at most $2f$ per unordered pair. Otherwise let $b$ be the matching size, $d$ the common-face multiplicity less one and $m_i\le m_j$. AV12 diagonal allocation and AT3 signs give $R_{ij}(V^\top W'V)_{ji}=-(b+d)/(m_im_j)$. Set $u=(b+d)/m_i\le1+z,z=\sigma/m_i,v=m_i/m_j$. Half the pair contribution is bounded by

$$fu(1+v)/2-2zvu+(1+2c/s)z^2v.$$

At $v=0$ use $u\le2$. At $v=1$ drop $(f-2z)u$ if nonpositive, otherwise use $(f-2z)u\le f(1-z^2)$. Add $2W\max(f,1+2c/s)$ in total. Replacing the actual value by its upper bound $W$ while raising mean degree to $\min(\delta,2W/t)$ is valid since $f\ge2\epsilon/\gamma$. Require fixed $t,x$ and $2\gamma\ge s$, retaining AT3 trace loss and spectral gap.

## AV30 Simultaneous neighbor deductions

As in AV27 take groups of sizes $m,j$ where $j=1,2$ and $m\ge j+2$. When separated select one ridge in the small group. Use $u$ for a singleton and $w+1$ for a pair, where paired.two computes $w$ by LW4 at the actual degree lower bound and rechecks positives after bisection. The large contribution satisfies $P\le2w'D$ for $w'=m/3$. On the chosen ridge's neighbors $P-w'D\le P/2$, summing to at most $9m/2$. Elsewhere each costs at most $w'$. For $m=5$ use 15 since $P-5D/3\le b/3$ with $b$ nearby ridges. For $D=2$ use $b\le5$. For $D=1$ the bound is immediate through two. At $b=3,4$ AV14 gives at most two or one branches respectively and $2P\le16/3$. At five use $P\le10/3$. Thus sep replaces $9m$ in AV27 by the above loss and 3 by $j(j+1)/2$, with $q=(j+1)/2$. For connectivity use AV25 or AV14. Both slopes are at most two. Require the AV2 two-component test on every application.

If all are designated the auxiliary graph is connected. For $a\ge2$ take $c=\max(h/2,1,2m/3)$, sufficient for a single original component. If two contribute at $D=1$, the ridges have union $\Omega$ and the face omits a common vertex from $\Omega$. There are at most $R-2$ choices with contribution at most $2h/3$. Thus save at least $(p_{\rm low}hy-(R-2)(2h/3-c)_+)/c$. In connected classes one, four and five without a common candidate, improve the AV23 bound $(4h-1)/3$ to $(4h-2)/3$ for $d<h$. For $d=h$ the ridge union equals $F$ plus the lost vertex $x$, leaving at most $R$ choices of $F$. Hence $6p_{\rm low}hy\le(4h-2)\sum D+R$.

## AV31 Five upper rows

The dual program extends refine by AV29–AV30. For fixed $h=2,a=1$ check $4p_{\rm up}y\ge4w+1$ by paired.two. Use $b=4$ except at rank 16 dimensions 31–32 where $g\ge1$ permits three. Use du18_31 at 31, du17_31 and du17_30 at 31 and 30 respectively, du16_31 at 31–32 and du16_30 at 30. All five logs pass. The paired calculation tabulates adjacent cuts at each degree from $k+1$ through $2k-1$ per rank. Any box satisfying all stated conditions may use the estimate.

## AV32 Upper ends of the last three ranks

Use $b=3$ for du13_32 and $b=4$ for du14_31 and du15_31 with cap 32 throughout. By AV31 the logs cover 32, 31–32, 31–32 respectively. At rank 13 the initial mean-degree term and tail bound still require the $M=13$ row of TRQ2.

## NG1 Two-sided spectral bounds for a component

This estimate supports the zero lower bound of partition.adjust in the final calls from AV28 onward. For $13\le k\le19,1\le h\le k$ AV17 gives selected degree at least $D=k+1+\max(0,h-b)$, with $b=3$ at 13 and four otherwise. Shift three in compact and refine at ranks 14–16 is stronger. The twelve caps reach at least $2k$ and preserve this bound.

Take an original component of $2\le j<h$ ridges. Write $U$ for its covered union, $Z$ for the transposed boundary rows of these ridges and $W=N_U-ZZ^\top$. UN3 gives $W\preceq gI$ for $g=j$, improved to one by WN7 for $j=2$. Also $W\succeq-nI$ with $n=2j-3$. A face on only one selected ridge has diagonal zero and at most one retained edge to extensions of an adjacent ridge since the shared-face edge was subtracted. Each nonadjacent ridge contributes at most two and connectivity guarantees an adjacent ridge. With $b'\ge2$ memberships the absolute row sum is at most $b'-1+2(j-b')\le2j-3$.

Test a positive value only if $D-j+1>n+g$. Since $Z^\top Z\succeq(D-j+1)I$, term $j$ of $N_U$ reaches $D-j+1-n$ and the next is at most $g$. In the LW4 pairing let $x$ be the projection trace on $U$ and $z$ the first $j$ compressed terms summed. The contribution of $U$ is at most

$$|U|+\binom j2+g(x-j)-(D-j+1-n-g)(j-z).$$

Only the G3 prefix for $j<k$ is needed, valid even if $U$ is the entire family. Thus the WN7 linear lower bound becomes

$$F_i=(k-i-1-g)x+\binom{i+1}2-\binom j2+jg+(D-j+1-n-g)(j-z).$$

If $F_i>0$ and $F_i^2\ge8jwQ$, the cut has strictly more than $2jw$ edges. The netproof.split routine checks interval endpoints, all rectangle corners, stationary points on all four edges and the interior stationary point, requiring positive definiteness. The fee routine proposes $w$ by bisection only. Every positive value is checked again outside the assertion handler. Without a positive certificate or for $j=h$ use a nonstrict zero bound. For $j=1$ LL2 gives at least $1+\lfloor(k-1)^2/2\rfloor$ neighbors.

## NG2 A nonnegative net deduction preserving the trace

In an auxiliary group of size $L$ take any original component of size $j$. Different groups have no adjacent covered faces. Other components in the group consume at most $4j(L-j)$ cut edges. Thus for $j\ge2$ at least $2j(w_j-2(L-j))_+$ edges reach residual faces. For $j=1$ each other ridge takes at most two neighbors, leaving $(w_1-2(L-1))_+$. Let $D_C$ be the residual deduction starting here. For $j=2$ each residual face receives at most $2j$ edges and any contact saves at least one. For $j\ge3$ the AV14 contribution is at least half the edge count and at most $\max((j+1)/2,2j/3)D_C$. Here $a\ge2$ permits the single-contact coefficient $1/3$. Put

$$f_1=f_2=1,\quad f_j=j/\max((j+1)/2,2j/3)\quad(j\ge3),$$

$$D_C\ge d(L)=\min_{1\le j\le L}(w_j-2(L-j))_+ f_j,\quad t(L)=d(L)-2(h-L).$$

After charging at most $2(h-L)$ for ridges outside the group, its net deduction is at least $t(L)$. Give the group weight $L$ when $t(L)\ge0$ and $L/2$ otherwise. AV2 still supplies the LS bound. Nonnegativity follows from $\sum L\max(t(L),2t(L))\ge0$. The netproof program checks 7,369 nonincreasing partitions across 112 pairs $(k,h)$ using fractions. Independently remove a group in any order using

$$F(0)=0,\quad F(n)=\min_{1\le L\le n}\{F(n-L)+L\max(t(L),2t(L))\}.$$

Equality at the minimum is allowed. Thus in the final calls of compact, refine, dual, rowcheck and mixcheck, zero corresponds to a traversal budget with the AV2 trace guarantee. It can therefore be compared with the individual budgets of AV25–AV27 and AV30. If no partition satisfies the mark threshold, the code's `default=0` remains valid. This argument concerns the stated ranks, degree bounds and weighted starting distribution only.
