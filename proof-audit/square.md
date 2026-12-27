# Quadratic residual bounds

## TRQ1 Integral kernel

In PC2 retain $t_i=(p_i-1)_+$. Given degree cap $P$ let $0\le\delta\le1/(P-1)$, taking zero without a cap. The single-contact cost $p_i-2$ charged to $p_i-1$ paths gives ratio at most $1-\delta$, hence $R\le2(1-\delta)(L-X)$. Combine with PC2's second inequality with weights $1-2c,c$ to get
$$R+c\|F\|^2+(B-c)X\le BL,\qquad B=2+6c-2\delta(1-2c),\quad X=\operatorname{tr}M^2,\quad L=m(m-1).$$

In the spectral basis of $M$ let $l$ denote a positive-part eigenvalue and fix $a>0$. For $l>a$ put $\gamma=\min(1,2cl^2/(l-a)^2)$, zero otherwise. Let $D_x$ be nonnegative diagonal with squared entries $2\gamma(l-x)_+$ for $x\ge a$. Project by $P_x$ onto the orthogonal complement of $D_xB_j$ for $t_j>x$ and set $C=\int D_xP_xD_x\,dx$ from a to the largest positive value, zero on an empty range. The pseudoinverse representation ensures measurability. Writing $BB^\top$ here for PC2's ridge product, $\operatorname{tr}CBB^\top\le R$ since each column contributes only for $x\ge t_j$. Completing squares gives
$$R+c\|F\|^2\ge\operatorname{tr}CM_+^2-\operatorname{tr}C^2/(4c).$$
Since $C\preceq\operatorname{diag}\gamma(l-a)_+^2$, the right side dominates
$$\int\sum_i(P_x)_{ii}2(l_i-x)_+G(l_i)\,dx,\qquad G=\gamma(l^2-\gamma(l-a)^2/(4c)).$$

Put $u=(l-a)/a$ with breakpoint $\beta=\sqrt{2c}/(1-\sqrt{2c})>1/3$. On the first interval $uG/a^2$ has derivative $1+4u-3(1/(4c)-1)u^2$ with endpoint values one and $(3\beta^2+2\beta-1)/2$, both positive. On the second interval $c(1+u)^4/u$ increases. Multiplication by $(l-x)_+/(l-a)$ preserves monotonicity. Projection thus loses at most the largest $\#\{j:t_j>x\}$ terms. Integration yields
$$\sum_iG(l_i)(l_i-\max(a,t_i))_+^2+(B-c)X\le BL.$$

## TRQ2 Polynomial tail

Put $w=(l-a)/l$ on $l>a$. For $w^2\ge2c$ use $G\ge16ca^2$. Otherwise use $l^2\ge(l-\max(a,t))_+^2/w^2$ in X and require $B-c\ge2.23$. Since $4c(1-w)^2\ge0$, replacing $B-c$ by its lower bound $2.23$ can only decrease the expression to be proved nonnegative. For $m_0\ge a$ verify
$$m_0^2w^2(4c-w^2)+(1-w)^2(4c\cdot2.23-64c^2m_0^2w^2)\ge0.$$
For ranks 13 through 170 square.prove first checks the c range. On $[l,h]$ substitute $w=(l+hX)/(1+X)$, multiply by $(1+X)^4$ and recover the five coefficients from $0,\pm1,\pm2$. Nonnegative coefficients cover the interval including endpoints by constant and leading coefficients. Bisect on failure with asserted depth limit and round radical endpoints up. Take $a=ks-1,m_0=\lceil K's-1\rceil$ and $\delta=1/(K's_+-1)$ if $\tau<1$, otherwise zero. Thus replace b of UB4 by $\sqrt{B/(16c)}/((s-\epsilon)\sqrt K)$ since $1+\max(t_i,a)\le\sigma$ and the positive excess vector has norm at most $m\sqrt{B/(16c)}/a$.

## TRQ3 Centered projection

As in UB2 assume $l>0,J<s$. Put $A=\sqrt{\tau(v^*+L_0)/(s-x)}$, with $L_0$ the covered part of L, and $C=\sqrt{2W}$. Then $\operatorname{tr}(S_0W')=-\sum_{i\ne j}G_{ij}^2/m_i\ge-kC^2/s$ and $\Pi-S_0$ is supported on $\Pi$ with norm at most $C/s$. Hence $\operatorname{tr}\Pi W'\ge-kC(A+C)/s$. Set $\rho=\operatorname{tr}((I-P)\Pi)/h$, $E=(I-P)Q-\rho Q$, $\|E\|^2=h\rho(1-\rho)$. Pair $NQ=QG+W'Q$ with $(I-P)Q$. Using the low-space cap, diagonal minimum of G and traceless off-diagonal gives
$$(s-J)h\rho\le(A+C)\sqrt{h\rho(1-\rho)}+\rho C(A+C)/s.$$
If $\Delta=s-J-\epsilon C(A+C)/(sl)>0$, rearrange and square with $h\ge Kl$ to raise T to $l^2\Delta^2/(l\Delta^2+\epsilon(A+C)^2)$. Zero loss works directly.

## TRQ4 Shared compression error

Put $B=\sqrt{T'}(P-I/2)\sqrt{T'}$ and $z=\|B\|_F/\sqrt h$ when $h>0$. In UB3's first error use $S_0-2T'+T'^2=T'(S_0-\Pi)$. Traceless deviation leaves only minus half the squared deviations in the constant part. Thus loss error is at most $h\sqrt a\,z+ha/(2\sigma)$. For the second error use $c=1/2$. Since $(2I-T')^2\preceq4I-3T'$ and $(P-I/2)^2=I/4$, the second squared factor is at most $h-3hz^2$. Correction is still at most $\sqrt{ha}/(2\sigma)$. In UB2 use
$$D=\min(\delta+\delta^2/s,x+(x^2+4\tau\epsilon)/s),\quad\delta=(\tau-\eta)_+,\quad\gamma=\sqrt{x\epsilon}/s.$$
Apply $\sqrt x\,z+\sqrt D\sqrt{1-3z^2}\le\sqrt{D+x/3}$, enlarge the single-contact coefficient to $1+\gamma/2$ and complete squares as in UB4. At $\mu=0$ this gives
$$f=(2\sqrt{D+x/3}+\gamma\sqrt D)/\sqrt K+x\epsilon/s,\qquad m=(1+\gamma/2)^2\epsilon/(2s).$$
These must be used as a pair. The square.iterate routine selects the whole pair by f.

## TRQ5 First-loss weights

Let $p=\sum1/\mu_x$. JE1 and JE3 give $0<p\le k(1-T)$. Both exception counts may deduct p since a first-loss remaining face counts once and $\Pi$ vanishes there. With $b=d-2\tau+x_{\min}+\omega$ we have $\ell\ge kb$ and can take $V=(v^*+\tau\epsilon-\eta b/2-\eta^2)_+$. In UB7 keep $(\mu_x-2)/\sqrt{\mu_x}$ and apply Jensen to reciprocals. The summed left side is
$$\ell\left(\sqrt{\ell/p}-2\sqrt{p/\ell}-A-B_0/(2g-2/k)\right),$$
with right radical $\sqrt{2k^2V(kL-p)}$ plus nonnegative terms independent of p. Multiplying both sides by $\sqrt p$ decreases the left and increases the right since $L\ge2(1-T)$. Take $p^*=\min(k(1-T),\ell/(kg))$. Since $\ell/p^*\ge kg$ and $p^*/k\ge\min(1-T,\eta b/g)$ subtract the latter from L in UB7.

## TRQ6 Integer thresholds

For fixed rank use integer thresholds $p_i=\lfloor kS(i/k)\rfloor$. The minimum selected degree is at least $p_h+1$. Put $ks'=\max(p_h+1,m_{h+1})$ using only the first term for a full selection. The rectangle lower endpoint is $(p_{kl}+1)/k$ and upper endpoint $\max(p_{k\tau}+1,p_{k\tau+1})/k$. The two indices in the maximum are $k\tau$ and $k\tau+1$, respectively. The upper bound also holds when no ridge is selected. Verify $s>x+3\epsilon$ per box and otherwise follow UB9.

Using the lower-range table at ranks 37–49 left the leading interval 13/47,1/47 unresolved. Replacing the first five rows by centered's dedicated table resolves all. The archive logs/square.json gives strict upper bounds 2.86 at 45–47, 2.80 at 48–49 and 125/44 at 44. For 13–43 the final per-rank list gives the first excluded r. Only rows needed for the proof are used.

## FM2 Combining compressions

The m-dimensional compressions in BA7–8 have diagonal d. Subtracting d gives zero spectral sum and squares at most $m(m-1)$. If the jth centered value is $-b<0$ then $j>1$ and the last $m-j+1$ values are each at most $-b$. Hence the first $j-1$ total at least $(m-j+1)b$. Cauchy gives $b^2\le(j-1)(m-1)/(m-j+1)$. The spectrum routine of multi44 floors the radical and adds one. Interlacing inequalities constrain the same ordered spectrum and can be maximized coordinatewise. Retain $h\le k-2$ bounds $e_i\ge k-1$. In MP2, $P=s+hw-g(w)\ge\sum e_i$. Use first term $P-\sum_{i=2}^he_i$, then $e_2,\ldots,e_h$ and $k-h$ copies of w. Shorter prefixes subtract lower terms from the h-prefix and longer ones use the original tangent. After separating the total lower the first to $e_1$. For each w compressed uses BA1's reverse pairing.

## FM3 Ranks 44 through 49

FM1 and TRQ6 leave ranks 44–49 with respective dimensions 97–124, 100–128, 102–131, 104–134, 106–134 and 108–137. BA13 excludes the last three through 125,134,137. The multi44.py check uses twelve remaining closed ranges with BA4–5 candidates and BA6 four-term losses. Omission minima are 73,74,76,79. Write $[a]=\lfloor ak/50\rfloor$. Up to [235] use single-ridge mutual inclusion. Then exclude sixteen ranges of exterior degree below B, relaxing to B. Apply BA12. If all remainders reach $J_i$, start at $T=J_1+B$ and use thresholds 4,4,4 for two and three terms through 2500. Above 2500 retain the two-term bound and use 16/5,16/5,11/5 separately for three terms. For exterior degree at most 400 use $H(t,400)$ for the first. Test $2H\le t-1600,3H\le t-1100$ at 2500. The radical slope decreases thereafter. Otherwise the link contains a largest clique of degree at least 400, so recompute with that information. Below T exterior degree at least B implies $c<J_1$, exhausting the cases.

At [740] and above use BA12's new threshold. Each point also misses a ridge of degree at least $\min_i\lfloor([740]-J_i)/i\rfloor$. At most three candidate points are omitted per ridge, giving at least the ceiling of candidate count divided by three minus two compressible ridges. Apply FM2 throughout, including coordinatewise improvement at rank 47. All cases pass in logs/multi44.json.

## FM4 Exchanging adjacent ridges

Suppose n exceptional points each initially have a cover by at most q ridges including B missing at most v. With j shared ridges and l retained intersection points, assume current omission at most V. Let W be the strict LL2 or BA5 minimum rounded down plus one. If $h(V+2j(q-j))<(h-1)W$, at most $h-1$ points lack a new adjacent ridge in their cover since a nonadjacent ridge touches at most $2j$ exterior neighbors. If $l(V+(2k-1)(q-j))<(l-1)W$, the same incidence count forces an adjacent new ridge covering at least $2k$ exterior neighbors. Choose an adjacent ridge maximizing coverage outside the union. It has degree at least $2k$, as does B by maximality. Remove those exceptional points (at most $h-1$) and at most one missed by this ridge. For every other point replace an adjacent ridge in its list by this one. Both contain that point, allowing comparison of full outside coverage. At most $q-j-1$ overlaps with other unselected ridges are lost. Decrease l by h and increase V by $q-j-1$ recursively. At termination $lV<(l-1)W$ contradicts the count.

## FM5 Signed crossings

If two remaining faces have two common neighbors in a clique cross matrix C then all four lie on one simplex boundary and the two products oppose their edge sign. Thus $C^\top C+N_Z/2$ has diagonal at most $5/2$ and absolute off-diagonal at most $3/2$ for residual block $N_Z$. Summing over i cliques and removing repeated row products gives
$$C_{\rm all}^\top C_{\rm all}\preceq i((3n/2+1)I-N_Z/2).$$
Put $b=\max(d,n/a),H=b+2a-1,T=H+i(3a-1)/2$ with $a\ge3/2,2a-1\ge i$. For residual quotient $z\le H$, the expression $(T-i)(T-z)-i(3n/2+1-z/2)$ is minimized at H, where it is at least $i((3a-1)b/2-3n/2-1+H/2)\ge0$. Schur and UN3 give $\lambda_{i+1}\le T$. The signed42.prefix routine minimizes over the first missed threshold and all attained.

## FM6 Ranks 42 and 43

FM1 and TRQ6 leave 95–122 at rank 43 and 93–120 at rank 42. The signed42.py check uses five and six intervals. Apply BA4–5 through 119 for 43 and FM4 in its last interval and throughout 42. Ordinary denominators are 5,4,4,13/4. At first degree at least 400 also use 5,11/2 for two terms. Follow FM3 with integer cap B minus one below B. For large remainders compare T through 1800, 1800 through 2500 and above 2500 with exterior degree at most or above 400. Final-class compression starts at [740] or [950].

Apply FM5 in the last two dimensions at 42. Starting at T=471 use three denominators 4,3,2. From 2500, missing 16/5 at step one loses at least $2500/16-81/5$. If attained with first remainder at most 800 use 3/2 then 3,2. With first at least 800 and second at most 400 the second step reaches denominator two and the last uses two. With second at least 400 use 5/2,3/2 for the last two. All branches give at least 96 before flooring. With first link degree at least 400 use separate denominators for two, three and four terms. All checks pass in logs/signed42.json.
