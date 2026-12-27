# Rank eleven

## RXI1 Bounded second ridge degree

For $r=18,19$ suppose the second ridge degree is at most 40. Choose a most frequent vertex in $R$. Both the exterior degree $d$ and the residual link degree $p$ after the first clique are at most 40. NN1's first-layer splitting can use eighteen counting vertices. For $T=20,25,30,40,50,70,90$, small11.layer gives $A=82,93,103,117,129,147,160$. NN1 has already shown that $t$ and the exterior component sizes are at least twenty.

LR3 bounds the second value by $Z(a)=\rho(H(a,40),a+19)$. The difference $H(a+b,b)-b$ decreases in $b$ and its derivative in $a$ is at most $2/\sqrt{844}<1/14$. Implicit differentiation of the quadratic with $H\ge40$ bounds the derivative of $Z$ by $2/31+1/33$. Thus for $i\le4$ we bound the first $i$ terms minus $s$ by evaluating $H+(i-1)Z-s$ at $A,B$. The caps routine uses upward integer roots and checks that neither $H$ nor $Z$ is truncated at the endpoints. Take the minimum with all prefixes from LL5. Find intersections piecewise for the four bounds at breakpoints. Differences are nonnegative and after rearrangement the prefixes are controlled by endpoint interpolation as in LR7. For $t<65$ use $B=\max(12,d)$ and exterior for each $d$. Otherwise use $B=12$ with wide_cap, taking infinite support from $t=120$. In CY3 use $2p=r-2$, $N=r+t+\lfloor t/20\rfloor-1$. The file logs/small11.json covers 3,790 pairs per dimension and the tail.

## RXI2 Component distances

Modify TK2 by allowing at most ten faces per small component. When retaining $q$ components, no other component can claim a full ridge clique, since a shared face forces adjacency. At most $12-(h-a)+q$ ridges are used. Thus take the largest of the thresholds from MS3, MC1 and MS5, each minimized over admissible lower bounds on the two endpoint ridge counts. For $U>54$ use only lost-vertex counting. If $n<53-2h$, LL2 allows at most $2a$ indices demanding a lower bound of eleven. The parameter $g$ measures certified reductions in internal losses, so increase both lower bounds on $l,n$ by $g$ before taking positive parts.

## RXI3 Active components

When retaining $g$ in TK3, active old ridges of the same merged component can only add the same $y_i$. Fix a new face $X$. All their assigned neighbors lie with $X$ in the negative clique on $X+y_i$. With $b$ such neighbors the contribution is $b-\binom b2\le1$. Positive triangles across components still require two old extensions. Thus replace $J$ by $q+\binom u2$ with $q$ active components. First count each term involving an inactive ridge at most twice, then for the wholly active part take the lesser of the old budget and $J$ per face. This permits two old budgets and $(p-2)_+$ new ones on $p$ new faces. Split only when $R\le23,h\ge2,w>a$. Otherwise use the previous bound.

## RXI4 Cubic bound on the upper range

For $R\ge55$ we have $l>0$. Take $t=\lceil h/(h-a)\rceil$, or zero if $h=0$. With zero, one and two exceptions as in NX8 the respective savings are at least $4,2,4t$ in the square and $2P,P+6(t^2-1),6ht$ in the cube, where
$$P=3\min(3+v+2(h-t),3+2(v+h-\max(1,t)),p+h+2-t,p+h+1).$$
First retain internal pairs for the actual largest component in the ordinary budget and then relax to $t$. For $h>0$ deduct $2v$ from the square and $v$ times the least of the three cubic savings from the cube. Deduct neither when $h=0$. After modifying $W,Z$ in EIT1 use the same cubic extremum.

## RXI5 Initial degrees and fourth trace

D17, K10, G3 and JE7 restrict the dimension to 18–104. CI5 and H8 give first degree at least 12 and eleventh degree at most 131. With initial degree 34, eleven.py applies SX2 to residual caps
$368,358,346,334,321,308,294,280,266,251,235,219$,
giving the parameters
$19,341,369,384,408,418,440,447,446,455,471,478$.
FSZ2 gives $88p>4m+605$. Modify TK1 by taking $H=\min(U+2,\lceil m/5\rceil)$ and multiplying $f$ at $(m+44)/11$ by 242. For the row refinement take $H=U+2$ with at least eleven neighbors, since $(1+9x)^2-40x(1-x)=(1-11x)^2$. Multiply the correction to $11(242f)^2$ by $242^2/4=14641$. The last global test uses arbitrary-precision integers. Each row refinement checks safe integer arithmetic.

## K11 Full range

For initial $h<11$ all remaining full degrees are at most 33. With the initial selection full, enumerate degrees 34–131. Following K10, eleven.js uses $h<11$ for reselection within a batch and $h<12$ for combination recursion, both requiring $p\le33$. Combination recursion also requires $c\le4$. Dropping $g$ in recursion only relaxes the test. With initial $h=0$ there is no common vertex and adjacency is connected. Each tree step loses at most one vertex, so $n\ge R+2$. RXI2–4 retain ancestor bounds and decrease the residual degree cap. A block also excludes smaller values. Since $h,a,g\le12$, $c\le20$, $p\le131$, key bases 13, 21 and 132 suffice. Geometry keys need only $b$, the component count and whether all components are large enough. Total size is at most $368+55+55+11\cdot131$. With unit 25200 the cubic numerator is below $2\cdot10^{14}$. There are at most twelve deductions, each at most $131^3+6(11\cdot8515+121\cdot131)$. Critical operations have additional safe-integer checks. The twelve ranges 84–104, 64–83, 55–63, 45–54, 36–44, 30–35, 26–29, 24–25, 22–23, 20–21, 19 and 18 all pass in logs/eleven.json. The last two start at two cliques, with omissions covered by RXI1.
