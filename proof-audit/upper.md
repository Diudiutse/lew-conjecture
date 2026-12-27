# Dimension constraints via projections

## UB1 Threshold and components

Suppose $K\le k\le K'$, $\epsilon=1/K$, $\eta=1/K'$ (zero without an upper limit), and $g\le\lambda_k/k\le J$. In decreasing degree order choose the largest $h\le k$ with $m_h>kS(h/k)$, taking zero if none exists. For nondecreasing $S$, take $t=h/k$, $s'=\max(S(t),m_{h+1}/k)$, using only $S(t)$ when full. On a rectangle $l\le t\le\tau,p\le a/k\le x$ this gives $s=S(l)\le s'\le S(\tau+\epsilon)=s_+$. Here $a$ is $h$ minus the ridge-graph component count. Set $\sigma$ to the larger of $ks'$ and the maximum residual degree. Selected degrees are at least $\sigma$ by ordering even when full, and $\sigma(1-t)=ks'(1-t)$. Each selected ridge has exclusive faces.

Start each component with a witnessing ridge and follow a tree. The first ridge loses at most two points and internal losses sum to at most $a$. Prioritize touching components. JE3 gives $r\le\ell+2h-a-2$ or $r=\ell-1$ with no ridges. Count exceptions and projections as in JE3. Each covered face contributes at most once and each ridge at most two faces. Edge count is at most $\min(h(h-1),a(a+1))/2\le k^2W$ with $W=\min(\tau(\tau-\eta)_+,x(x+\epsilon))/2$. Repeated faces obey this cap too.

For an $(r+2)$-set $\Omega$ count selected internal ridges with exactly one existing internal extension. Let the maximum be $\beta h$, taking zero without ridges. Fix an attaining set containing $B$ selected ridges. Internal repetitions occur only in $\Omega$, at most $2B-\beta h$. Outside ridges repeat at most $\binom{h-B}2$ times mutually, and overlaps between classes require one of three additions per outside ridge. The total is at most $\binom{h-\beta h}2+3h-2\beta h$. With lower endpoint $\beta_-$ replace the repetition bound by
$$W_0=\min(W,j(j-\eta)_+/2+\tau\epsilon(3-2\beta_-)),\qquad j=\tau(1-\beta_-).$$
Keep $W$ for Gram off-diagonal counts.

## UB2 Covered trace

Use $Z,V,S_0,T',Q'$ for the signed columns, normalized columns, their frame operator, its truncation and the residual contraction of PC4. Write $\Pi$ for the column-space projection and $W'=N-ZZ^\top$. Then $G=Z^\top Z\succeq\operatorname{diag}(m_i)-aI\succeq(1-a/(ks'))\operatorname{diag}(m_i)$ and its off-diagonal squared sum is at most $2k^2W$. In PC11 column $W'Z_i$ has squared repeated diagonals at most $a^2$ in its clique and coordinate moduli at most one outside it. Adjacent ridges contribute at most $m_i$ remaining edges each, far ones at most four. Another bound is $(h-1)^2+(h-1)m_i$ since $m_i\ge4$. For residual faces count only single contacts, totaling $d_1k^3=qhy$, $y=vk^2$. Divide each column square by $m_i$ then use $ks'$. Thus
$$\|W'V\|_F^2/k^2\le tD+d_1/s,\qquad D=x+(x^2+4\tau\epsilon)/s,$$
$$\|W'\Pi\|_F^2\le hk^2L/(ks'-a),\qquad L=q_+v^*+\min(\delta(\delta+s_+),x(x+s_+)+4\tau\epsilon),$$
where $v<v^*$ is already established and $\delta=(\tau-\eta)_+$ or more loosely $\tau$. Orthonormalize to $Q=ZG^{-1/2}$. Use $NQ=QG+W'Q$ in an eigenbasis of $G$. In $I-P$ the spectrum is at most $kJ$. For each eigenvector $u$,
$$k(s-J)\|(I-P)Qu\|\le\|W'Qu\|+(ks'-\gamma_u)_+.$$
The last terms have squared sum at most $2k^2W$ since $\operatorname{diag}(m_i)\succeq ks'I$. For $J<s$ update the floor $T$ on $\operatorname{tr}(P\Pi)/k$ from zero to
$$[l-\epsilon(\sqrt{\tau L/(s-x)}+\sqrt{2W})^2/(s-J)^2]_+.$$
The trace of $\Pi-2T'+T'^2$ is at most $\|S_0-\Pi\|_F^2\le2W/s^2$. Therefore $n=\operatorname{tr}Q'/k\le C=\min(1,1-T+2\epsilon W/s^2)$.

## UB3 Trace errors

The normalized Gram deviations also have squared sum at most $ha/\sigma^2$. The PC4 projection loss is at least $\sigma(h-k+kn)-h\sqrt a/2$. Alternatively split $S_0-2T'+T'^2$ into traceless $S_0-\Pi$ and $(\Pi-T')^2$. Use $P-I$ on the former with squared norm restricted to the column space at most $h-kT$. Thus error is at most $\sqrt{h-kT}\sqrt{ha}+ha/\sigma$. Combine by multiplying the original error by $H_1=\min(1,Y+2R)$, $Y=2\sqrt{1-T/\tau}$, $R=\sqrt{(x+\epsilon)\epsilon}/s$. At $\tau=0$ error is zero.

Write $\operatorname{tr}((P-Q')W')$ as the Frobenius product of $W'\sqrt{T'}$ and $(2I-T')P\sqrt{T'}$. Split $P$ into $P-cI$ and $cI$ for $c=1/2$ or one. The first contribution is at most $\|W'V\|_F$ times $\sqrt h$ or $2\sqrt{h-kT}$. In the second, $\operatorname{tr}W'S_0\le0$ since each clique retains only nonpositive diagonal terms. For positive eigenvalue $1+\delta$, the coefficient of $2T'-T'^2-S_0$ divided by $\sqrt{1+\delta}$ has modulus at most $|\delta|$. Thus add $c\sqrt{ha}/\sigma$ times $\|W'V\|_F$. The total multiplier can be $\sqrt hM_1$, $M_1=\min(1+1/(2s\sqrt K),Y+R)$.

## UB4 Residual cap

Let $a',p'$ be the block traces of $Q'$ divided by $k$ and $\xi$ the crossing square divided by $k$. PC4 gives $\xi\le a'p'/n$ and residual squared trace moment at most $k(p'-\xi)$. Normalize contributions by $k^2$. UN3 bounds the covered remainder by $ta'$. PC3 bounds the residual block by $\sigma p'/k+bv\sqrt{p'-\xi}$ where $b=1.59/((s-\epsilon)\sqrt K)$. Subtract the UB3 principal loss to obtain $s'(1-t)+(t-s')a'$ for the principal terms, using $\sigma\ge ks'$ when full. Pay crossings by $(2tv-d_1)/\theta+\theta\xi$. UB2 bounds the two UB3 errors by
$$t(H_1\sqrt x+2M_1\sqrt D)/(2\sqrt K)+M_1\sqrt{td_1/(sK)}.$$
Retain $-\mu d_1/\theta\le-\mu q_-tv/\theta$ and complete the square with the remaining negative term. Then
$$(1-\epsilon)/2<W_0+s'(1-t)+t(f+m\theta)/2-(1-ct/\theta)v+(t-s')a'+\theta\xi+bv\sqrt{p'-\xi},$$
where $c=2-\mu q_-$, $f=(H_1\sqrt x+2M_1\sqrt D)/\sqrt K$ and $m=M_1^2\epsilon/(2s(1-\mu))$. If $\theta(1-b\sqrt C)>c\tau$, the right side strictly decreases in $v$. For fixed $a',p',\xi$ test the four corners at $v=V$. Bound the last three terms by $\xi\le n\lambda(1-\lambda)$ for $\lambda=a'/n$ (zero contribution if $n=0$). Put $X=\theta+t-s'$. The first bound is $CX_+^2/(4\theta)+bV\sqrt C$. For a second replace the radical term by $(p'-\xi)/12+3(bV)^2$ and maximize the quadratic over $\lambda\ge0$, obtaining $C(1/12+(X-1/6)_+^2/(4\theta-1/3))+3(bV)^2$. Take the lesser independently at each corner since the original expression is separately affine. If all four lie below the starting threshold then $v<V$. Each round uses established $T$ before tightening $v^*$. No convergence assumption is required.

## UB5 Negative clique

In UB5–UB7 let $q$ denote the number of existing faces in $\Omega$, independently of the single-contact ratio in UB2–UB4. Take $q\ge2$ and let $c$ be the boundary orientation vector of those faces, and $f=(N+(q-2)I)c$. By JE4 it vanishes inside and has modulus at most one outside. The quantity $\alpha_i=Z_i^\top c$ is nonzero precisely for a selected internal ridge with a unique existing internal extension, then of modulus one. Their number is $h_0\le ku$, $u=\tau\beta_+$. Denote these ridges by $J_i$. From the clique of each remove the unique internal face and $b_i$ externally shared faces, leaving $F_i$ with $m_i'=|F_i|$. We have $b_i\le a$, $\sum b_i\le2(h-h_0)$, since a shared exterior face requires another ridge with one outside vertex. Classify the remaining three points according to whether their deletion gives an existing face. There are at most two cross-class pairs.

Since $ks-1-a>2$, expand $1/(ks-1-b_i)$ into a base term and a correction proportional to $b_i$. Then
$$\sum1/m_i'\le A_2=\min\left(\frac u{s-\epsilon-x},\frac{u+2\epsilon(\tau-u)/(s-\epsilon-x)}{s-\epsilon}\right).$$
Substitution of the upper bound for $h_0$ in the second expression is valid since its coefficient is nonnegative. Without subdividing $\beta$ use $\tau/(s-\epsilon)$.

Write $Z_i'$ for the restricted column, $e_i=NZ_i'-m_i'Z_i$. This vanishes within its clique. Internal faces in $\Omega$ lacking that ridge intersect each member of $F_i$ in at most $r-1$ vertices. Other coordinates have modulus at most one by two-neighbor cancellation. On the covered set $U$ the squared sum is at most $am_i'+2h$. Adjacent ridges must add the same vertex since shared extensions were excluded. Distance two allows at most two choices. Put $\gamma_i=\alpha_i/(m_i'+q-2)$, $z=\sum\gamma_iZ_i'$, $E=\sum\gamma_i e_i$. Disjoint support gives $\|z\|\le A=\sqrt{A_2}$. Cauchy gives $\|E_U\|\le\sqrt{A_2(ah_0+2hA_2)}\le kU_0$, $U_0^2=A_2(xu+2\tau\epsilon A_2)$.

The vector $f_0=f-\sum\gamma_i(m_i'Z_i+(q-2)Z_i')$ vanishes throughout $F_i$ and agrees with $f$ on residual faces. On covered exterior faces it has modulus at most one. Nonzero entries require an outside ridge and at least $r$ vertices in $\Omega$, giving at most three extensions per outside ridge. On covered internal faces count the contained ridges with nonzero $\alpha_i$. The squared sum is at most $\min(h_0^2,h_0+a(a+1))$ and $E$ vanishes there. Hence $w=f_0-E=(N+(q-2)I)(c-z)$ satisfies
$$\|w\|^2/k^2\le G^2=v^*(1+A_2)^2+\min(u^2,x(x+\epsilon)+u\epsilon)+(\sqrt{3\tau\epsilon}+U_0)^2,\qquad \langle z,w\rangle\le kAU_0.$$
Set $\rho=g+(q-2)/k$ and let $H$ act by $k\rho/(\lambda_i+q-2)$ on $P$, zero elsewhere, so $0\preceq H\preceq P$. From $Pc=P(z+w/(2k\rho))+(H-P/2)w/(k\rho)$ obtain
$$\|Pc\|\le A+B_0/\rho,\qquad B_0=G/2+\sqrt{(gA)^2+gAU_0+G^2/4}-gA.$$
Initially $\rho$ replaces $g$ inside $B_0$. Squaring the derivative comparison using $G\ge U_0$ shows nonincrease. One can first enlarge $A$ uniformly. In the full-interval version $u=\tau$, the inner term $\min(\tau^2,2W+\tau\epsilon)$ equals the preceding minimum since $\epsilon\ge\eta$.

## UB6 Finite-rank refinement

For a residual face $F$ with one point outside $\Omega$, touching $F_i$ requires the internal intersection ridge to neighbor $J_i$, so the two complementary pairs intersect. Group by common complementary point into two classes, each mutually adjacent and of size at most $a+1$. With two outside points the ridge must contain all $r-1$ internal points, again giving at most $a+1$. Otherwise there is no contribution. Thus on $F$, $|E_F|\le\min(A_2,2(x+\epsilon)/(s-\epsilon-x))$. Replace $A_2$ only in the first term of $G^2$.

The squared sum of all ridge columns on the covered exception set $C_0$ is at most $2h$, so $\Pi$ has trace there at most $2h/(ks-a)$. Split every coordinate vector into its $\Pi$ projection and complement, bounding the squared $P$ norm by twice the sum of squares. Covered exceptions count once. Residual faces count at most twice with zero $\Pi$ part. Thus the total exception weight divided by $k$ is at most $L=\min(2-T,2-2T+4\tau\epsilon/(s-x))$, the first bound from JE3.

## UB7 First losses

Each first-loss face $X$ and its preceding witness give $q\ge2$. JE1 and JE5 give $\sqrt{d_XS_X}>(\mu_X-2)/\sqrt{\mu_X}-\|Pc\|$ with $q>\mu_X-d_X$. In UB5 the denominator $kg+q-2$ is at least $kg$. Expand its reciprocal from $2kg-2$ with increment at most $d_X/[kg(2kg-2)]$. This gives the per-face lower bound $\sqrt k\,w-B_0d_X/[g(2kg-2)]$ with
$$w=(g-2\epsilon)/\sqrt g-(A+B_0/(2g-2\epsilon))/\sqrt K.$$
Suppose $r/k\ge d>2$. UB1 gives $\ell\ge k(d-2\tau+p)$. In JE3, $\sum d_X\le2k^2V$ for $V=\max(0,v^*+\tau\epsilon-\eta(d-2\tau+p)/2)$. Also $\sum S_X\le kL$ where $2-T$ alone suffices for $L$. Apply Cauchy over the $\ell$ terms. If $w>0$ then
$$(d-2\tau+p+\omega)w<\sqrt{2VL}+B_0V/[g(g-\epsilon)\sqrt K],$$
where $\omega=\eta$ in general and one may take $\omega=2\eta$ when $l>0$. Check the strict reverse to exclude.

## UB8 Continuous rectangles

The program boxes.py takes $K=125,140,90,70$. The first two ranges need only 2.70, the last two use 2.70 and 2.85. Start $g$ at $1-\epsilon$ and update to each positive row endpoint. Final zero means infinity. Use truncated interpolation with $(10t-3)/4$ for $S$. The first two ranges neither subdivide $\beta$ nor use the second UB4 bound. The last two subdivide $\beta$ and return to outer subdivision after failure. Start with the unit square, capping $x$ by $(\tau-\eta)_+$. Cover both halves, throwing on any unresolved leaf. Start each box at $T=0$ and alternate at most five updates. The suggest routine only proposes $\theta,V$. All strict four-corner tests use Fraction with radicals rounded adversely by integer roots at trillionths. Compare UB7 sides directly. The log logs/boxes.json passes.

## UB9 Finite rectangles

As in UB8, finite.py changes interpolation to $(10t-1)/9$ and clips both sides to candidate grid points $i/k$. At each bisection the left child includes the midpoint if it is a grid point. The right child starts at the first grid point strictly above the midpoint. All solutions lie on the grid. At $\tau=0$ use $T=0,Y=2$. For $K\ge50,0<J\le1.35$ split $q$ at $2/5$ with $\mu=0$ below and $3/5$ above. Otherwise leave it unsplit. Use UB6. Check UB4 and UB7 separately on every parameter box. All seven groups pass in logs/finite.json. For 22–29, 30–39, 40–49, 50–54, 55–59, 60–69 the ratio $r/k$ is strictly below 5, 3.85, 3.20, 2.80, 2.72 and 2.65. For 65–69 also check 2.60. Use JE7 for 13–21.

## High Combining bounds

All bounds apply to the same G3 extremal family. P267 gives $k\le267$, K12 gives $k\ge13$, D23 and Dmin give $r\ge\max(24,k-6)$. BA9 gives $r/k>2.70$ for 125–267. BA10 gives ratios above 2.70 for 90–124 and 2.85 for 70–89, all contradicting UB8. BA11 and BA12 give ratios above 2.72 for 55–69 and 2.80 for 50–54, contradicting UB9. Thus only 13–49 remain with dimension at most $\max(149,144,150,156)=156$ by UB9. BA3 gives an additional lower bound.

## FM1 Two-step extension

The forty.py program first takes $(125\%,190\%]$ with harmless lower-end overlap for 45–49. In BA4 assume three ridges and four exceptional points and use BA5. Then take upper endpoint 210% for 37–41 or 220% for 42–49. For two, three and four ridges assume one additional point each. After accounting for deficient $a$ the total losses are four and thirteen points respectively. In BA6 denominators 5, 4, 4, 4 use exact errors 9, 15, 23, 31. The loss routine minimizes over every first miss and the all-reached case. Exterior denominators 4, 4 use 7, 15. In the final range $c\ge J$ and at least $U$ after two cliques give two-term deficit at least $\min(t/2-14,3J/4-22,U-22)$. Follow BA9 in the preceding seven ranges. Combine the two early first-step classes at the lower degree and higher omission bound for mutual containment. For additions and large-ridge counts use BA8 with $q=2$, threshold $B$ for the unique remaining ridge, and BA5 for cuts. Compress with $m-3$ in early first-step classes, $m-1$ in the last and $k-4$ at step two. All 26 intervals pass in logs/forty.json.
