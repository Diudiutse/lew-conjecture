# Common inputs for ranks eleven and twelve

## MS1 Simultaneous exchange

Choose a whole connected component $Y$ among faces omitting $x$. For each $i$ simultaneously replace every eligible $F$ in that component by $F-i+x$, oriented as in JE2. The new faces are distinct from the old ones and the exchange itself is injective. Two exchanged faces preserve their adjacency sign. A single exchange cannot turn nonneighbors within the component into neighbors. Changes involving outside faces containing $x$ add as for individual exchanges.

For adjacent internal faces $F,G$, let $\delta$ indicate whether their common ridge extended by $x$ is already present. Let the forbidden sets $I_F,I_G$ have sizes $h_F,h_G$ and intersection size $b$. Exactly $h_F+h_G-2\delta-2b$ common vertices allow replacement on one side only, each losing adjacency. The unique vertices allow $2(1-\delta)$ exchanges, each reversing sign. Thus the total change of this internal matrix entry is the original sign times $-(h_F+h_G+4-6\delta-2b)$. Other omitted components are unaffected.

Taking only the exterior changes involving $x$ in JE2, its $\beta$ and eigenvector equation give
$(\lambda-2)(\lambda+h_F-1)v_F-(\lambda+h_F-2)L-L'$.
Multiply by $v_F$, sum and add the internal terms. Each unordered edge has coefficient $-2\sigma(\lambda+a)$ with $a=h_F+h_G-2\delta-b$ between zero and $h_F+h_G$. Summing over the first $k$ eigenvectors gives half the total trace change over exchanges, which extremality requires to be nonpositive.

## MS2 Small components

Suppose $r\le54,k\ge11$ and a component has at most four faces. Its internal block of $N$ has norm at most four. Every cross row of $C$ has at most 55 nonzeros and two rows share at most one, so $CC^*\preceq58I$. Let $t$ be the largest singular value of $V_Y$. Test the eigenvector equation against corresponding singular vectors. Then $(10-4)t\le\sqrt{58}\sqrt{1-t^2}$, so $P_Y\preceq(58/94)I$. Write $e_F^2=E_F>1$ and $\alpha_F\le E_F/10$. The absolute projection row sum within the component is
$$p_F\le\sqrt{4\cdot58\alpha_F/94}<E_F/2.$$
The diagonal terms independent of $h_F$ in MS1 exceed $7E_F$ since $\lambda>10$. Bound twice the product by the sum of squares in edge terms involving $\lambda$. Their total loss is at most $3\sum E_F$. Remaining terms contribute at least $\sum h_F(E_F-2p_F)\ge0$, including the diagonal in $p_F$. This contradicts MS1. Thus every noncommon vertex is omitted by at least five faces.

## MS3 Layer tables for both ranks

Follow SC1–4 with $K=352,384$. We have $l\le10$ since $s\le45$. LL1 and MS2 together give $T$. The LL2 first-layer ridge contacts are 51 and 61. The program tables.py uses multischur.js to treat each entry of schur11.json and schur12.json as a proposed threshold. For $r=17$ through 54 and 19 through 54 respectively check $b=1$ through $r$ and at most 180 positive-layer faces. The cache uses radix 181 for the second-layer size, 50 for the side size and 33000 for the edge count (product at most 32400 and first cut at most $55\cdot180$). The weight sum is at most 16290. The full tables appear in logs/tables.json. From distance two onward they are respectively 1, 19, 26, 38, 51, 68, 86, 105, 125, 147, 170, 181 and 1, 20, 29, 42, 56, 74, 93, 114, 137, 161, 181.

## MS4 Three layers and ends

For three layers $A,B,C$ take for each middle face its two neighbor proportions $u,v$. We have $u+v\le1+uv$. Every pair from $A,C$ is nonadjacent and has at most four common neighbors, hence $\sum uv\le4$. The sum of the two cut densities is therefore at most $1+4/|B|$. Partition into eight left-open right-closed subintervals. Given index $z$ the neighboring index is at most $\min(8,9+\lceil32/|B|\rceil-z)$. In SC3 take $s=k$ and minimize the cut edge bound over indices for sides of at least $k$ faces. This gives 70 and 85. An outside face has at most two edges into a complete ridge clique. Thus an end of $t$ cliques requires at least $\lceil\mathrm{cut}/(2t)\rceil$ contacting faces. For a single clique also use LL2.

## MS5 Endpoint certificates

Fix two ends at distance $D\ge2$ and layer remaining faces by distance from the left end capped at $D-1$. Every intermediate layer is nonempty and edges cannot skip layers. The program contacts.js fixes $u$ cliques at the right end, begins with $a$ faces in the layer immediately to its left and input zero through transfer$(a,k,k,2ua)$. The actual right size is unknown but $\phi\le k/4$. A map key $151n+b$ records total $n$ and current first layer $b$, storing the minimum outgoing value for each allowed first-cut index ceiling. Initially no internal cut exists and all ceilings give the same value. To prepend $a$ faces require $ab\ge\mathrm{cut}$. For index $z$ use $\lfloor abz/8\rfloor$ edges and the prior index ceiling from MS4. By monotonicity in the input update minima at every position at least $z$. The array is nonincreasing in the index, so stop once no improvement occurs. For $t$ left cliques use transfer$(0,b,n+k,2tb)$ and test every $n\le150$ below the distance target. Enumerate $D=2$ through 12 and truncate larger distances at twelve. The log logs/contacts.json checks 36 pairs at rank eleven and 42 at rank twelve.
