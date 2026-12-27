# Proof index

Each heading links to the full English derivation. Page numbers use the printed pagination of the [proof whiteboard](whiteboard/board.pdf). Follow a prerequisite to see its own proof and computational inputs. Start at [Lew](#lew) to read backwards from the theorem.

## G1

[Positive spectra](proof-audit/base.md?plain=1#L7-L10) · p. 13


## G2

[Coning](proof-audit/base.md?plain=1#L11-L14) · p. 13

Uses [G1](#g1).


## G3

[First failure](proof-audit/base.md?plain=1#L15-L18) · p. 13

Uses [G1](#g1), [G2](#g2).


## G4

[Maximum excess](proof-audit/base.md?plain=1#L19-L22) · p. 13

Uses [G1](#g1), [G2](#g2).


## Sign

[Signed triangles](proof-audit/base.md?plain=1#L27-L30) · p. 13

Uses [G1](#g1).


## Inv1

[Local resolvent](proof-audit/base.md?plain=1#L31-L34) · p. 13

Uses [Sign](#sign).


## Inv2

[Four-cell cancellation](proof-audit/base.md?plain=1#L35-L38) · p. 13

Uses [Inv1](#inv1).


## PC1

[Fourth moment](proof-audit/pvcover.md?plain=1#L3-L10) · p. 13

Uses [Inv2](#inv2), [Sign](#sign).


## PC2

[Clique residuals](proof-audit/pvcover.md?plain=1#L11-L20) · p. 13

Uses [PC1](#pc1).

- [pivcover.py](proof-audit/pivcover.py) · [log](proof-audit/logs/pivcover.json)

## PC3

[Integrating two thresholds](proof-audit/pvcover.md?plain=1#L21-L31) · p. 14

Uses [PC2](#pc2).

- [pivcover.py](proof-audit/pivcover.py) · [log](proof-audit/logs/pivcover.json)

## PC4

[Truncated projection](proof-audit/pvcover.md?plain=1#L32-L39) · p. 14

Uses [G1](#g1).


## H0

[Covering by ridges](proof-audit/common.md?plain=1#L3-L6) · p. 14

Uses [G1](#g1).


## H6

[Row-space error](proof-audit/common.md?plain=1#L44-L56) · p. 14

Uses [Sign](#sign), [H0](#h0).


## PC5

[Single contacts](proof-audit/pvcover.md?plain=1#L40-L47) · p. 14

Uses [PC4](#pc4), [H6](#h6), [H0](#h0).


## PC6

[Ordering the remainder](proof-audit/pvcover.md?plain=1#L48-L56) · p. 14

Uses [PC3](#pc3), [PC5](#pc5).


## Graph

[Graph boundary case](proof-audit/three.md?plain=1#L3-L6) · p. 15

Uses [G1](#g1), [G2](#g2).

External input [Kothari and Tudose, Theorem 3.1](https://arxiv.org/pdf/2606.12197).


## PV1

[Layers of the extremal family](proof-audit/pivotlayers.md?plain=1#L3-L8) · p. 15

Uses [G4](#g4), [Graph](#graph).


## PC7

[Global and local bounds](proof-audit/pvcover.md?plain=1#L57-L65) · p. 15

Uses [PC6](#pc6), [PV1](#pv1).

- [pivcover.py](proof-audit/pivcover.py) · [log](proof-audit/logs/pivcover.json)

## PC9

[Degree in position k plus one](proof-audit/positive.md?plain=1#L9-L16) · p. 15

Uses [PV1](#pv1), [Sign](#sign).


## PC10

[Threshold choice](proof-audit/positive.md?plain=1#L17-L20) · p. 15

Uses [PC7](#pc7), [PC9](#pc9).


## PN1

[Number of columns](proof-audit/neg.md?plain=1#L3-L12) · p. 15

Uses [PC10](#pc10).


## PW1

[Residual degrees](proof-audit/paths.md?plain=1#L3-L8) · p. 15

Uses [PN1](#pn1).


## PW2

[Four-step counts](proof-audit/paths.md?plain=1#L9-L19) · p. 15

Uses [PW1](#pw1).


## PW3

[Three-step matching](proof-audit/paths.md?plain=1#L20-L27) · p. 16

Uses [PW1](#pw1), [Sign](#sign).


## PN2

[Repeated counts](proof-audit/neg.md?plain=1#L13-L18) · p. 16

Uses [PN1](#pn1).


## PN5

[Common support](proof-audit/neg.md?plain=1#L33-L41) · p. 16

Uses [PN2](#pn2), [Sign](#sign).


## PW4

[Mixed blocks](proof-audit/paths.md?plain=1#L28-L36) · p. 16

Uses [PW2](#pw2), [PW3](#pw3), [PN5](#pn5).


## PW5

[Joint Gram bound](proof-audit/paths.md?plain=1#L37-L44) · p. 16

Uses [PW2](#pw2), [PW3](#pw3).


## PC11

[A single column](proof-audit/positive.md?plain=1#L21-L26) · p. 16

Uses [PC10](#pc10), [Sign](#sign).


## PC12

[Two column classes](proof-audit/positive.md?plain=1#L27-L34) · p. 16

Uses [PC11](#pc11).


## PN6

[Angular correction](proof-audit/neg.md?plain=1#L42-L51) · p. 17

Uses [PN5](#pn5), [PC12](#pc12).


## PN3

[Negative cliques](proof-audit/neg.md?plain=1#L19-L24) · p. 17

Uses [PN2](#pn2), [Sign](#sign).


## PN4

[Projection onto negative cliques](proof-audit/neg.md?plain=1#L25-L32) · p. 17

Uses [PN3](#pn3), [PC11](#pc11).


## PC13

[Overlap integral](proof-audit/positive.md?plain=1#L35-L43) · p. 17

Uses [PC12](#pc12).


## PV2

[Empty core and small faces](proof-audit/pivotlayers.md?plain=1#L9-L16) · p. 17

Uses [PV1](#pv1).

- [pivotlayers.py](proof-audit/pivotlayers.py) · [log](proof-audit/logs/pivotlayers.json)

## RU1

[Removing rows](proof-audit/stars.md?plain=1#L3-L8) · p. 17

Uses [G1](#g1), [Sign](#sign).


## PV3

[Small trace in shallow layers](proof-audit/pivotlayers.md?plain=1#L17-L22) · p. 17

Uses [PV1](#pv1), [RU1](#ru1), [G2](#g2).


## PV4

[General shallow layers](proof-audit/pivotlayers.md?plain=1#L23-L32) · p. 17

Uses [PV3](#pv3).


## UN1

[Complement quadratic form](proof-audit/union.md?plain=1#L3-L14) · p. 18

Uses [G1](#g1), [Sign](#sign), [RU1](#ru1).


## UN2

[Weighted replacement](proof-audit/union.md?plain=1#L15-L22) · p. 18

Uses [UN1](#un1).


## PV6

[Internal groups](proof-audit/pivotlayers.md?plain=1#L39-L46) · p. 18

Uses [PV1](#pv1), [UN1](#un1), [UN2](#un2).


## PV7

[Between layers](proof-audit/pivotlayers.md?plain=1#L47-L52) · p. 18

Uses [PV6](#pv6).


## PV5

[Weighted resolvent](proof-audit/pivotlayers.md?plain=1#L33-L38) · p. 18

Uses [Inv1](#inv1), [Inv2](#inv2).


## PV8

[Weights on the residual block](proof-audit/pivotlayers.md?plain=1#L53-L62) · p. 18

Uses [PV7](#pv7), [PV5](#pv5).


## PV9

[Local sufficient conditions](proof-audit/pivotlayers.md?plain=1#L63-L72) · p. 18

Uses [PV8](#pv8).


## PV10

[Existence of a cut](proof-audit/pivotlayers.md?plain=1#L73-L79) · p. 18

Uses [PV2](#pv2), [PV4](#pv4), [PV9](#pv9).

- [pivotlayers.py](proof-audit/pivotlayers.py) · [log](proof-audit/logs/pivotlayers.json)

## PC8

[Lower bound on the cross trace](proof-audit/positive.md?plain=1#L3-L8) · p. 19

Uses [PV10](#pv10).

- [pivcover.py](proof-audit/pivcover.py) · [log](proof-audit/logs/pivcover.json)

## PN7

[Total trace after truncation](proof-audit/neg.md?plain=1#L52-L61) · p. 19

Uses [PN6](#pn6), [PN4](#pn4), [PC13](#pc13), [PC8](#pc8).


## PW6

[Tangent comparison](proof-audit/paths.md?plain=1#L45-L60) · p. 19

Uses [PW4](#pw4), [PW5](#pw5), [PN7](#pn7).


## PW7

[Closed interval check](proof-audit/paths.md?plain=1#L61-L64) · p. 19

Uses [PW6](#pw6).

- [cut267.py](proof-audit/cut267.py) · [log](proof-audit/logs/cut267.json)

## P267

[First failing rank](proof-audit/paths.md?plain=1#L65-L67) · p. 19

Uses [PW7](#pw7), [PC8](#pc8).


## LT1

[Completing labels](proof-audit/labels.md?plain=1#L3-L6) · p. 20

Uses [G3](#g3), [Sign](#sign).


## LK2

[Opposite pairing](proof-audit/link.md?plain=1#L7-L15) · p. 20

Uses [G1](#g1), [LT1](#lt1), [RU1](#ru1).


## AN1

[Local support](proof-audit/angles.md?plain=1#L3-L7) · p. 20

Uses [LK2](#lk2).


## LK3

[Leading eigenvalue recursion](proof-audit/link.md?plain=1#L16-L21) · p. 20

Uses [Inv2](#inv2), [Sign](#sign).

- [link5.py](proof-audit/link5.py) · [log](proof-audit/logs/link5.json)

## H1

[Full block bound](proof-audit/common.md?plain=1#L7-L12) · p. 20

Uses [Sign](#sign), [H0](#h0).


## K1

[Rank one](proof-audit/base.md?plain=1#L23-L26) · p. 20

Uses [G1](#g1).


## R2a

[Contact with a largest clique](proof-audit/base.md?plain=1#L39-L42) · p. 20

Uses [K1](#k1), [Sign](#sign).


## B0

[Completion and size](proof-audit/residual.md?plain=1#L3-L6) · p. 20

Uses [R2a](#r2a), [Inv2](#inv2), [Sign](#sign).


## R2b

[Deleting a face](proof-audit/base.md?plain=1#L43-L46) · p. 20

Uses [R2a](#r2a), [Inv2](#inv2).


## R2d

[Moment test](proof-audit/base.md?plain=1#L53-L56) · p. 21

Uses [R2b](#r2b), [Sign](#sign).


## B1

[Combined moments](proof-audit/residual.md?plain=1#L7-L12) · p. 21

Uses [B0](#b0), [R2d](#r2d).


## R2c

[Complete remainder](proof-audit/base.md?plain=1#L47-L52) · p. 21

Uses [R2a](#r2a), [Sign](#sign).


## C2

[Integer breakpoints](proof-audit/base.md?plain=1#L57-L60) · p. 21

Uses [R2d](#r2d).

- [two.py](proof-audit/two.py) · [log](proof-audit/logs/two.json)

## K2

[Rank two](proof-audit/base.md?plain=1#L61-L63) · p. 21

Uses [R2c](#r2c), [C2](#c2).


## B2

[Adjacent ridges](proof-audit/residual.md?plain=1#L13-L20) · p. 21

Uses [B1](#b1), [K2](#k2).


## B3

[Distant ridges](proof-audit/residual.md?plain=1#L21-L26) · p. 21

Uses [B1](#b1).


## B4

[Tail reduction](proof-audit/residual.md?plain=1#L27-L32) · p. 21

Uses [B2](#b2), [B3](#b3).


## BC

[Scalar comparison](proof-audit/residual.md?plain=1#L33-L36) · p. 21

Uses [B4](#b4).

- [residual.py](proof-audit/residual.py) · [log](proof-audit/logs/residual.json)

## DS1

[Equalizing coordinates](proof-audit/greedy.md?plain=1#L3-L6) · p. 21

Uses [BC](#bc).


## RG1

[Graph contribution](proof-audit/graph3.md?plain=1#L7-L10) · p. 21

Uses [BC](#bc), [Graph](#graph), [Sign](#sign).


## RG2

[Tail signs](proof-audit/graph3.md?plain=1#L11-L16) · p. 22

Uses [RG1](#rg1).


## SM1

[Initial spectra](proof-audit/small3.md?plain=1#L3-L20) · p. 22

Uses [RG1](#rg1), [RG2](#rg2), [Inv2](#inv2).

- [small3.py](proof-audit/small3.py) · [log](proof-audit/logs/small3.json)

## SM2

[Degree pairs](proof-audit/small3.md?plain=1#L21-L26) · p. 22

Uses [SM1](#sm1).


## RG3

[Maximum degree two](proof-audit/graph3.md?plain=1#L17-L23) · p. 22

Uses [RG1](#rg1).


## SM3

[Mixed signs](proof-audit/small3.md?plain=1#L27-L32) · p. 22

Uses [B0](#b0), [SM2](#sm2), [RG3](#rg3).

- [small3.py](proof-audit/small3.py) · [log](proof-audit/logs/small3.json)

## SM4

[Partitions](proof-audit/small3.md?plain=1#L33-L38) · p. 22

Uses [SM3](#sm3).

- [small3.py](proof-audit/small3.py) · [log](proof-audit/logs/small3.json)

## SM5

[Six-face cliques](proof-audit/small3.md?plain=1#L39-L44) · p. 22

Uses [SM4](#sm4).

- [small3.py](proof-audit/small3.py) · [log](proof-audit/logs/small3.json)

## SM6

[Double stars](proof-audit/small3.md?plain=1#L45-L49) · p. 22

Uses [SM5](#sm5).

- [small3.py](proof-audit/small3.py) · [log](proof-audit/logs/small3.json)

## DS2

[Residual edges](proof-audit/greedy.md?plain=1#L7-L12) · p. 22

Uses [RG2](#rg2), [DS1](#ds1).


## DS3

[Separated pair](proof-audit/greedy.md?plain=1#L13-L18) · p. 22

Uses [DS1](#ds1), [RG1](#rg1), [B3](#b3).


## DS5

[One clique](proof-audit/greedy.md?plain=1#L31-L38) · p. 22

Uses [DS2](#ds2), [DS3](#ds3), [B2](#b2).


## DS4

[Six contacts](proof-audit/greedy.md?plain=1#L19-L30) · p. 22

Uses [DS2](#ds2), [DS3](#ds3).


## DS6

[Large parameters](proof-audit/greedy.md?plain=1#L39-L44) · p. 23

Uses [DS4](#ds4), [H0](#h0), [Inv2](#inv2).


## DS7

[Separated ridges](proof-audit/greedy.md?plain=1#L45-L48) · p. 23

Uses [DS5](#ds5), [DS6](#ds6).

- [disjoint.py](proof-audit/disjoint.py) · [log](proof-audit/logs/disjoint.json)

## NS1

[Two near stars](proof-audit/greedy.md?plain=1#L49-L70) · p. 23

Uses [DS1](#ds1), [B0](#b0), [SM6](#sm6), [DS7](#ds7).


## NS2

[Reflected path](proof-audit/greedy.md?plain=1#L71-L76) · p. 24

Uses [NS1](#ns1).


## PA1

[Two ridges](proof-audit/pair.md?plain=1#L3-L17) · p. 24

Uses [H1](#h1), [Inv2](#inv2), [Sign](#sign), [NS2](#ns2), [DS2](#ds2).


## PA2

[Three distant cases](proof-audit/pair.md?plain=1#L18-L31) · p. 24

Uses [PA1](#pa1), [DS3](#ds3), [DS2](#ds2).


## T1

[Minimum degree](proof-audit/three.md?plain=1#L7-L10) · p. 24

Uses [K2](#k2), [Inv2](#inv2), [B0](#b0).


## B5

[Three directions](proof-audit/residual.md?plain=1#L37-L39) · p. 24

Uses [BC](#bc).


## T2

[Cover by three cliques](proof-audit/three.md?plain=1#L11-L18) · p. 24

Uses [T1](#t1), [Graph](#graph), [B5](#b5).


## I1

[Low ridge degree](proof-audit/incidence.md?plain=1#L3-L9) · p. 24

Uses [Inv2](#inv2), [K2](#k2).


## I2

[Discrete moments](proof-audit/incidence.md?plain=1#L10-L19) · p. 24

Uses [I1](#i1), [Sign](#sign).

- [incidence.py](proof-audit/incidence.py) · [log](proof-audit/logs/incidence.json)

## I3

[Grid enumeration](proof-audit/incidence.md?plain=1#L20-L27) · p. 24

Uses [I2](#i2).


## IC

[Minimum largest degree](proof-audit/incidence.md?plain=1#L28-L30) · p. 24

Uses [I3](#i3).

- [incidence.py](proof-audit/incidence.py) · [log](proof-audit/logs/incidence.json)

## T3

[Rank-three moments](proof-audit/three.md?plain=1#L19-L26) · p. 25

Uses [T2](#t2), [IC](#ic), [R2c](#r2c), [B1](#b1).


## T4

[Adjacent ridges](proof-audit/three.md?plain=1#L27-L34) · p. 25

Uses [T3](#t3), [Graph](#graph), [Sign](#sign).


## T5

[Matching loss](proof-audit/three.md?plain=1#L35-L42) · p. 25

Uses [T4](#t4).


## T6

[Distant exceptions](proof-audit/three.md?plain=1#L43-L50) · p. 25

Uses [T3](#t3), [Sign](#sign).


## C3

[Six branches](proof-audit/three.md?plain=1#L51-L54) · p. 25

Uses [T5](#t5), [T6](#t6).

- [three.py](proof-audit/three.py) · [log](proof-audit/logs/three.json)

## K3

[Rank three](proof-audit/three.md?plain=1#L55-L57) · p. 25

Uses [C3](#c3).


## RG4

[Finite scalar test](proof-audit/graph3.md?plain=1#L24-L27) · p. 25

Uses [RG2](#rg2), [RG3](#rg3).

- [graph3.py](proof-audit/graph3.py) · [log](proof-audit/logs/graph3.json)

## RG5

[Infinite range](proof-audit/graph3.md?plain=1#L28-L36) · p. 25

Uses [RG2](#rg2), [RG3](#rg3).

- [graph3.py](proof-audit/graph3.py) · [log](proof-audit/logs/graph3.json)

## RG6

[Common core](proof-audit/graph3.md?plain=1#L37-L39) · p. 25

Uses [RG4](#rg4), [RG5](#rg5).


## AS1

[Starting values](proof-audit/greedy.md?plain=1#L81-L86) · p. 25

Uses [H1](#h1), [RG1](#rg1), [DS1](#ds1), [RG6](#rg6).


## AS2

[Triangle](proof-audit/greedy.md?plain=1#L87-L90) · p. 25

Uses [AS1](#as1), [NS2](#ns2).


## AS3

[Path](proof-audit/greedy.md?plain=1#L91-L96) · p. 25

Uses [AS1](#as1), [NS2](#ns2).


## AS4

[Distant ridge](proof-audit/greedy.md?plain=1#L97-L100) · p. 26

Uses [AS1](#as1), [NS2](#ns2), [B3](#b3).


## AS5

[Remaining faces](proof-audit/greedy.md?plain=1#L101-L110) · p. 26

Uses [AS2](#as2), [AS3](#as3), [AS4](#as4), [DS2](#ds2), [DS3](#ds3).


## NS3

[Remaining near-star faces](proof-audit/greedy.md?plain=1#L77-L80) · p. 26

Uses [NS2](#ns2), [DS2](#ds2).


## AS6

[Residual rank three](proof-audit/greedy.md?plain=1#L111-L113) · p. 26

Uses [AS5](#as5), [NS3](#ns3), [DS7](#ds7), [SM6](#sm6), [RG6](#rg6).

- [stars.py](proof-audit/stars.py) · [log](proof-audit/logs/stars.json)

## L1

[One-face endpoint](proof-audit/graph3.md?plain=1#L3-L6) · p. 26

Uses [G1](#g1).


## FC1

[Rank-four minimality](proof-audit/cap.md?plain=1#L3-L8) · p. 26

Uses [G3](#g3), [K3](#k3), [AS6](#as6), [L1](#l1).


## FC2

[Block trace](proof-audit/cap.md?plain=1#L9-L16) · p. 26

Uses [FC1](#fc1), [Inv2](#inv2).

- [cap.py](proof-audit/cap.py) · [log](proof-audit/logs/cap.json)

## PA3

[Near graph block](proof-audit/pair.md?plain=1#L32-L35) · p. 26

Uses [PA1](#pa1), [Graph](#graph).


## PA4

[Main near block](proof-audit/pair.md?plain=1#L36-L44) · p. 26

Uses [PA3](#pa3).


## PA5

[Mixed contacts](proof-audit/pair.md?plain=1#L45-L60) · p. 26

Uses [PA4](#pa4), [DS5](#ds5).


## PA6

[Small degree](proof-audit/pair.md?plain=1#L61-L66) · p. 27

Uses [PA2](#pa2), [PA5](#pa5).


## PA7

[Three deficit ranges](proof-audit/pair.md?plain=1#L67-L72) · p. 27

Uses [PA6](#pa6).

- [pair.py](proof-audit/pair.py) · [log](proof-audit/logs/pair.json)

## H3

[Projection loss](proof-audit/common.md?plain=1#L17-L25) · p. 27

Uses [H0](#h0).


## H4

[Residual trace](proof-audit/common.md?plain=1#L26-L34) · p. 27

Uses [H3](#h3), [Inv2](#inv2).


## H5

[Positive contractions](proof-audit/common.md?plain=1#L35-L43) · p. 27

Uses [H4](#h4).


## H7

[Cubic improvement](proof-audit/common.md?plain=1#L57-L66) · p. 27

Uses [H5](#h5), [H6](#h6), [Inv2](#inv2).

- [cover.py](proof-audit/cover.py) · [log](proof-audit/logs/cover.json)

## H2

[Weighted concentration](proof-audit/common.md?plain=1#L13-L16) · p. 27

Uses [H0](#h0).


## H8

[The last selected degree](proof-audit/common.md?plain=1#L67-L70) · p. 27

Uses [H7](#h7), [Graph](#graph), [H2](#h2).


## H9

[Full coverage](proof-audit/common.md?plain=1#L71-L78) · p. 27

Uses [H0](#h0), [Inv2](#inv2).


## H10

[Six endpoints](proof-audit/common.md?plain=1#L79-L82) · p. 28

Uses [H8](#h8), [H9](#h9).

- [cover.py](proof-audit/cover.py) · [log](proof-audit/logs/cover.json)

## H11

[Distant gap](proof-audit/common.md?plain=1#L83-L86) · p. 28

Uses [H1](#h1).


## H12

[Near gap](proof-audit/common.md?plain=1#L87-L92) · p. 28

Uses [H1](#h1), [H8](#h8).


## H13

[Three quadratics](proof-audit/common.md?plain=1#L93-L102) · p. 28

Uses [H5](#h5).

- [cover.py](proof-audit/cover.py) · [log](proof-audit/logs/cover.json)

## H14

[Concentration](proof-audit/common.md?plain=1#L103-L108) · p. 28

Uses [H6](#h6), [H10](#h10), [H11](#h11), [H12](#h12), [H13](#h13).

- [cover.py](proof-audit/cover.py) · [log](proof-audit/logs/cover.json)

## H15

[Penultimate degree](proof-audit/common.md?plain=1#L109-L111) · p. 28

Uses [H14](#h14).

- [cover.py](proof-audit/cover.py) · [log](proof-audit/logs/cover.json)

## PA8

[Leading degree constraints](proof-audit/pair.md?plain=1#L73-L75) · p. 28

Uses [PA7](#pa7), [H15](#h15).

- [pair.py](proof-audit/pair.py) · [log](proof-audit/logs/pair.json)

## FC3

[Two-ridge projection](proof-audit/cap.md?plain=1#L17-L26) · p. 28

Uses [FC2](#fc2), [PA8](#pa8), [PA7](#pa7).


## FC4

[At most 138 faces](proof-audit/cap.md?plain=1#L27-L33) · p. 28

Uses [FC3](#fc3).

- [cap.py](proof-audit/cap.py) · [log](proof-audit/logs/cap.json)

## FD1

[Half-size bound](proof-audit/four.md?plain=1#L3-L6) · p. 28

Uses [FC1](#fc1), [H1](#h1), [BC](#bc), [AS6](#as6).


## FD2

[Small remainders](proof-audit/four.md?plain=1#L7-L10) · p. 29

Uses [PA7](#pa7).

- [deficit.py](proof-audit/deficit.py) · [log](proof-audit/logs/deficit.json)

## FD3

[Adjacency deficit](proof-audit/four.md?plain=1#L11-L20) · p. 29

Uses [FC4](#fc4), [FD1](#fd1), [FD2](#fd2).


## FP1

[Third clique](proof-audit/four.md?plain=1#L44-L49) · p. 29

Uses [FD1](#fd1).


## FP2

[Initial deficit](proof-audit/four.md?plain=1#L50-L55) · p. 29

Uses [FD3](#fd3), [FP1](#fp1), [PA7](#pa7).


## FD4

[Negative cliques](proof-audit/four.md?plain=1#L21-L28) · p. 29

Uses [FC1](#fc1), [Sign](#sign).


## FD5

[Concave envelope](proof-audit/four.md?plain=1#L29-L39) · p. 29

Uses [FD3](#fd3), [FD4](#fd4), [AS4](#as4), [DS3](#ds3), [SM3](#sm3).


## FP3

[Two levels of signs](proof-audit/four.md?plain=1#L56-L68) · p. 29

Uses [FP1](#fp1), [FD5](#fd5).


## FP4

[Global moment test](proof-audit/four.md?plain=1#L69-L75) · p. 29

Uses [FD4](#fd4), [SM3](#sm3).

- [param.py](proof-audit/param.py) · [log](proof-audit/logs/param.json)

## FD6

[Sizes 80 through 138](proof-audit/four.md?plain=1#L40-L43) · p. 29

Uses [FD5](#fd5).

- [deficit.py](proof-audit/deficit.py) · [log](proof-audit/logs/deficit.json)

## FP5

[Sizes 50 through 79](proof-audit/four.md?plain=1#L76-L79) · p. 29

Uses [FP2](#fp2), [FP3](#fp3), [FP4](#fp4), [FD6](#fd6).

- [param.py](proof-audit/param.py) · [log](proof-audit/logs/param.json)

## FS1

[Distant pairs](proof-audit/four.md?plain=1#L80-L83) · p. 30

Uses [PA2](#pa2), [FP5](#fp5).


## FS2

[Three contacts](proof-audit/four.md?plain=1#L84-L93) · p. 30

Uses [FP5](#fp5), [PA3](#pa3), [Graph](#graph).


## FS3

[Combined loss](proof-audit/four.md?plain=1#L94-L106) · p. 30

Uses [FS2](#fs2), [FD5](#fd5).


## K4

[Rank four](proof-audit/four.md?plain=1#L107-L109) · p. 30

Uses [FS1](#fs1), [FS3](#fs3).

- [four.py](proof-audit/four.py) · [log](proof-audit/logs/four.json)

## LK4

[Dominating prefixes](proof-audit/link.md?plain=1#L22-L25) · p. 31

Uses [LK3](#lk3), [K4](#k4), [LK2](#lk2).


## AN2

[Variance and pairing](proof-audit/angles.md?plain=1#L8-L21) · p. 31

Uses [AN1](#an1), [LK4](#lk4).


## LL4

[Local angle bound](proof-audit/lo.md?plain=1#L22-L27) · p. 31

Uses [AN1](#an1), [AN2](#an2).


## LL5

[Reducing a large block](proof-audit/lo.md?plain=1#L28-L35) · p. 31

Uses [LL4](#ll4), [Inv2](#inv2), [G3](#g3).


## LI1

[Inertia comparison](proof-audit/link.md?plain=1#L30-L35) · p. 31

Uses [LK2](#lk2), [K4](#k4).


## LI2

[Positive trace](proof-audit/link.md?plain=1#L36-L43) · p. 31

Uses [LI1](#li1).


## LL6

[Fixed profile](proof-audit/lo.md?plain=1#L36-L45) · p. 31

Uses [LL4](#ll4), [LL5](#ll5), [LI1](#li1), [LI2](#li2), [LK3](#lk3), [LK4](#lk4).

- [ranges.py](proof-audit/ranges.py) · [log](proof-audit/logs/ranges.json)

## LL1

[Omission bound](proof-audit/lo.md?plain=1#L3-L10) · p. 32

Uses [LI1](#li1), [LI2](#li2), [G3](#g3), [P267](#p267).

- [omit.py](proof-audit/omit.py) · [log](proof-audit/logs/omit.json)

## DO1

[Ordered vertex losses](proof-audit/dimension.md?plain=1#L3-L6) · p. 32

Uses [G2](#g2), [LT1](#lt1).


## SQ1

[Adding a face back](proof-audit/fivedeg.md?plain=1#L39-L42) · p. 32

Uses [G1](#g1).


## CQ1

[Truncated square cost](proof-audit/core.md?plain=1#L3-L8) · p. 32

Uses [FD4](#fd4).

- [core.py](proof-audit/core.py) · [log](proof-audit/logs/core.json)

## CQ2

[Graph truncation](proof-audit/core.md?plain=1#L9-L14) · p. 32

Uses [PA3](#pa3), [Graph](#graph).


## CQ3

[Short intervals](proof-audit/core.md?plain=1#L15-L22) · p. 32

Uses [CQ1](#cq1), [CQ2](#cq2).


## CQ4

[Two tangents](proof-audit/core.md?plain=1#L23-L28) · p. 32

Uses [Sign](#sign).


## CQ5

[Near and distant moments](proof-audit/core.md?plain=1#L29-L43) · p. 32

Uses [CQ3](#cq3), [CQ4](#cq4), [FP4](#fp4), [SM3](#sm3).


## FL1

[Edges leaving a clique](proof-audit/layers.md?plain=1#L3-L10) · p. 32

Uses [K4](#k4).

- [layers.py](proof-audit/layers.py) · [log](proof-audit/logs/layers.json)

## FL2

[Second clique](proof-audit/layers.md?plain=1#L11-L18) · p. 33

Uses [CQ5](#cq5), [FL1](#fl1), [FS2](#fs2).


## PE1

[Deleting a clique](proof-audit/peel.md?plain=1#L3-L10) · p. 33

Uses [FL2](#fl2).


## PE2

[Mixed negative triangles](proof-audit/peel.md?plain=1#L11-L18) · p. 33

Uses [PE1](#pe1).


## WT1

[Directional graph estimate](proof-audit/profiles.md?plain=1#L19-L26) · p. 33

Uses [CQ2](#cq2).


## ST1

[Star compression](proof-audit/stars.md?plain=1#L15-L22) · p. 33

Uses [FL2](#fl2).


## RU2

[Three ridges](proof-audit/stars.md?plain=1#L9-L14) · p. 33

Uses [RU1](#ru1), [FL1](#fl1).


## FL3

[Extension corrections](proof-audit/layers.md?plain=1#L19-L32) · p. 33

Uses [FL2](#fl2).


## FL4

[Signed allowance](proof-audit/layers.md?plain=1#L33-L36) · p. 33

Uses [FL3](#fl3).


## FL5

[Largest graph core](proof-audit/layers.md?plain=1#L37-L42) · p. 33

Uses [FL3](#fl3).


## CQ6

[Small families](proof-audit/core.md?plain=1#L44-L46) · p. 34

Uses [CQ5](#cq5).

- [core.py](proof-audit/core.py) · [log](proof-audit/logs/core.json)

## FL6

[First restrictions](proof-audit/layers.md?plain=1#L43-L46) · p. 34

Uses [FL4](#fl4), [FL5](#fl5), [CQ6](#cq6).

- [layers.py](proof-audit/layers.py) · [log](proof-audit/logs/layers.json)

## FB2

[Unbounded first degree](proof-audit/boundary.md?plain=1#L9-L16) · p. 34

Uses [FL2](#fl2), [FL6](#fl6).


## ST2

[Matching units](proof-audit/stars.md?plain=1#L23-L30) · p. 34

Uses [ST1](#st1), [RU2](#ru2), [FB2](#fb2).


## FB1

[Near pairs](proof-audit/boundary.md?plain=1#L3-L8) · p. 34

Uses [FL4](#fl4).


## ST3

[Triple capacity](proof-audit/stars.md?plain=1#L31-L36) · p. 34

Uses [FB1](#fb1), [FL3](#fl3).


## ST4

[Whole stars](proof-audit/stars.md?plain=1#L37-L44) · p. 34

Uses [ST3](#st3).


## FL7

[Graph lower bound](proof-audit/layers.md?plain=1#L47-L52) · p. 34

Uses [FL6](#fl6), [Graph](#graph).


## FL8

[Stronger cross term](proof-audit/layers.md?plain=1#L53-L58) · p. 34

Uses [FL7](#fl7), [CQ2](#cq2).


## FL9

[Rational intervals](proof-audit/layers.md?plain=1#L59-L65) · p. 34

Uses [FL8](#fl8).

- [floor5.py](proof-audit/floor5.py) · [log](proof-audit/logs/floor5.json)

## FB3

[Outside size](proof-audit/boundary.md?plain=1#L17-L23) · p. 35

Uses [FB1](#fb1), [FB2](#fb2), [FL9](#fl9).

- [boundary5.py](proof-audit/boundary5.py) · [log](proof-audit/logs/boundary5.json)

## ST5

[Sizes 28 through 30](proof-audit/stars.md?plain=1#L45-L51) · p. 35

Uses [ST2](#st2), [ST4](#st4), [FB3](#fb3).

- [faststars.py](proof-audit/faststars.py) · [log](proof-audit/logs/faststars.json)
- [profile5.py](proof-audit/profile5.py) · [log](proof-audit/logs/profile5.json)

## WT2

[Reduced prefix](proof-audit/profiles.md?plain=1#L27-L32) · p. 35

Uses [WT1](#wt1), [ST5](#st5), [Inv2](#inv2), [Graph](#graph), [FL9](#fl9).


## TS2

[Clique columns](proof-audit/cross.md?plain=1#L29-L36) · p. 35

Uses [WT2](#wt2).


## XC1

[High ridges](proof-audit/cross.md?plain=1#L3-L10) · p. 35

Uses [G1](#g1), [Sign](#sign).


## XC2

[Star degree](proof-audit/cross.md?plain=1#L11-L14) · p. 35

Uses [XC1](#xc1), [FL1](#fl1), [FB1](#fb1).


## PF1

[Pairs outside a star](proof-audit/profiles.md?plain=1#L3-L8) · p. 35

Uses [FB1](#fb1).


## XC3

[Shared leaves](proof-audit/cross.md?plain=1#L15-L22) · p. 35

Uses [ST5](#st5), [PF1](#pf1).


## XC4

[Triple contacts](proof-audit/cross.md?plain=1#L45-L50) · p. 35

Uses [FB1](#fb1), [ST3](#st3).

- [fastcross.py](proof-audit/fastcross.py) · [log](proof-audit/logs/fastcross.json)

## PF2

[Graph degrees](proof-audit/profiles.md?plain=1#L9-L14) · p. 35

Uses [FL5](#fl5).

- [profile5.py](proof-audit/profile5.py) · [log](proof-audit/logs/profile5.json)

## PF3

[Excluding degree eight](proof-audit/profiles.md?plain=1#L15-L18) · p. 36

Uses [ST5](#st5), [PF1](#pf1), [PF2](#pf2), [Inv2](#inv2).

- [profile5.py](proof-audit/profile5.py) · [log](proof-audit/logs/profile5.json)

## WT3

[Eleven faces](proof-audit/profiles.md?plain=1#L33-L35) · p. 36

Uses [WT2](#wt2), [CQ1](#cq1).

- [weighted5.py](proof-audit/weighted5.py) · [log](proof-audit/logs/weighted5.json)

## XC5

[Degree nine](proof-audit/cross.md?plain=1#L51-L58) · p. 36

Uses [XC2](#xc2), [XC3](#xc3), [XC4](#xc4), [PF3](#pf3), [WT3](#wt3).

- [deg9.py](proof-audit/deg9.py) · [log](proof-audit/logs/deg9.json)
- [fastcross.py](proof-audit/fastcross.py) · [log](proof-audit/logs/fastcross.json)

## TS1

[Joint convexity](proof-audit/cross.md?plain=1#L23-L28) · p. 36

Uses [WT1](#wt1).


## TS3

[Leading value](proof-audit/cross.md?plain=1#L37-L40) · p. 36

Uses [XC5](#xc5), [TS1](#ts1), [Graph](#graph), [Inv2](#inv2), [CQ6](#cq6).


## TS4

[Exterior sizes](proof-audit/cross.md?plain=1#L41-L44) · p. 36

Uses [TS2](#ts2), [TS3](#ts3).

- [twospec.py](proof-audit/twospec.py) · [log](proof-audit/logs/twospec.json)

## EX1

[Outside a largest ridge](proof-audit/cross.md?plain=1#L59-L62) · p. 36

Uses [TS4](#ts4), [XC5](#xc5).

- [fastcross.py](proof-audit/fastcross.py) · [log](proof-audit/logs/fastcross.json)

## WG1

[Weighted common rows](proof-audit/cross.md?plain=1#L63-L68) · p. 36

Uses [EX1](#ex1), [TS1](#ts1), [TS2](#ts2).


## WG2

[Least eigenvalue](proof-audit/cross.md?plain=1#L69-L76) · p. 36

Uses [WG1](#wg1).

- [spec19.py](proof-audit/spec19.py) · [log](proof-audit/logs/spec19.json)

## WG3

[Residual moments](proof-audit/cross.md?plain=1#L77-L84) · p. 36

Uses [WG2](#wg2), [TS3](#ts3).


## WG4

[Twenty exterior faces](proof-audit/cross.md?plain=1#L85-L89) · p. 37

Uses [WG3](#wg3).

- [spec19.py](proof-audit/spec19.py) · [log](proof-audit/logs/spec19.json)

## PE3

[Sizes 35 through 38](proof-audit/peel.md?plain=1#L19-L24) · p. 37

Uses [PE2](#pe2), [WG4](#wg4), [XC5](#xc5).

- [fastpeel.py](proof-audit/fastpeel.py) · [log](proof-audit/logs/fastpeel.json)

## TW1

[Weighted graph spectrum](proof-audit/peel.md?plain=1#L25-L28) · p. 37

Uses [PE3](#pe3), [WG2](#wg2).

- [spec20.py](proof-audit/spec20.py) · [log](proof-audit/logs/spec20.json)

## TW2

[First two terms](proof-audit/peel.md?plain=1#L29-L34) · p. 37

Uses [TW1](#tw1), [WG3](#wg3).


## TW3

[Further prefixes](proof-audit/peel.md?plain=1#L35-L46) · p. 37

Uses [TW2](#tw2).


## TW4

[Twenty-one exterior faces](proof-audit/peel.md?plain=1#L47-L52) · p. 37

Uses [TW3](#tw3).

- [spec20.py](proof-audit/spec20.py) · [log](proof-audit/logs/spec20.json)

## UN3

[General covers](proof-audit/union.md?plain=1#L23-L28) · p. 37

Uses [UN2](#un2), [RU1](#ru1).


## SR1

[Main-block increments](proof-audit/sep3.md?plain=1#L3-L9) · p. 37

Uses [G1](#g1).


## CR1

[Completing three centers](proof-audit/case_com3.md?plain=1#L3-L10) · p. 37

Uses [TW4](#tw4), [H10](#h10), [H14](#h14), [UN3](#un3), [Inv2](#inv2), [SR1](#sr1).

- [case_com3.py](proof-audit/case_com3.py) · [log](proof-audit/logs/case_com3.json)

## CR2

[Augmented spectra](proof-audit/case_com3.md?plain=1#L11-L23) · p. 37

Uses [CR1](#cr1).


## SR2

[Three ridges without a core](proof-audit/sep3.md?plain=1#L10-L17) · p. 38

Uses [RU1](#ru1), [UN3](#un3), [Sign](#sign).


## SR3

[Mixed pairs](proof-audit/sep3.md?plain=1#L18-L25) · p. 38

Uses [SR2](#sr2).

- [sep3.py](proof-audit/sep3.py) · [log](proof-audit/logs/sep3.json)

## CR3

[Common-core increments](proof-audit/case_com3.md?plain=1#L24-L31) · p. 38

Uses [CR2](#cr2), [SR3](#sr3).


## CR4

[Exact moment comparison](proof-audit/case_com3.md?plain=1#L32-L35) · p. 38

Uses [CR3](#cr3), [SR1](#sr1).

- [case_com3.py](proof-audit/case_com3.py) · [log](proof-audit/logs/case_com3.json)

## CR5

[Third degree with a core](proof-audit/case_com3.md?plain=1#L36-L41) · p. 38

Uses [CR4](#cr4), [H6](#h6), [Graph](#graph), [H4](#h4).


## SR4

[Two terms without a core](proof-audit/sep3.md?plain=1#L26-L35) · p. 38

Uses [SR1](#sr1), [SR3](#sr3), [Inv2](#inv2).

- [sep3.py](proof-audit/sep3.py) · [log](proof-audit/logs/sep3.json)

## SR5

[Third degree without a core](proof-audit/sep3.md?plain=1#L36-L44) · p. 38

Uses [SR4](#sr4), [H14](#h14), [H10](#h10), [H6](#h6), [H4](#h4).

- [sep3.py](proof-audit/sep3.py) · [log](proof-audit/logs/sep3.json)

## CR6

[Two leading ridges](proof-audit/case_com3.md?plain=1#L42-L46) · p. 38

Uses [CR5](#cr5), [SR5](#sr5), [UN3](#un3).


## MX3

[Three power increments](proof-audit/mixed.md?plain=1#L39-L42) · p. 38

Uses [SR1](#sr1).


## DP1

[Single distant clique](proof-audit/transfer.md?plain=1#L3-L14) · p. 39

Uses [CR6](#cr6), [PA2](#pa2), [PA7](#pa7), [UN3](#un3), [MX3](#mx3).


## DP2

[Two distant cliques](proof-audit/transfer.md?plain=1#L15-L22) · p. 39

Uses [DP1](#dp1), [H6](#h6), [RU1](#ru1).


## DP3

[Intermediates](proof-audit/transfer.md?plain=1#L23-L28) · p. 39

Uses [DP2](#dp2), [SR2](#sr2).


## DP4

[Moment alternatives](proof-audit/transfer.md?plain=1#L29-L34) · p. 39

Uses [DP3](#dp3), [SR1](#sr1).

- [distant5.py](proof-audit/distant5.py) · [log](proof-audit/logs/distant5.json)

## LT2

[Forest comparison](proof-audit/labels.md?plain=1#L7-L14) · p. 39

Uses [LT1](#lt1), [B0](#b0).


## LT3

[Excess labels](proof-audit/labels.md?plain=1#L15-L18) · p. 39

Uses [LT2](#lt2).


## LT4

[First-failure degrees](proof-audit/labels.md?plain=1#L19-L24) · p. 39

Uses [LT3](#lt3), [L1](#l1), [Inv2](#inv2), [FD1](#fd1).


## LT5

[Matching restrictions](proof-audit/labels.md?plain=1#L25-L29) · p. 39

Uses [LT4](#lt4).


## FR1

[Distant base spectrum](proof-audit/nonpair.md?plain=1#L25-L34) · p. 39

Uses [PA3](#pa3), [PA4](#pa4), [PA7](#pa7), [UN3](#un3), [SR1](#sr1).


## GP1

[Graph moments](proof-audit/mixed.md?plain=1#L3-L8) · p. 39

Uses [PA7](#pa7), [Graph](#graph), [SR1](#sr1), [CR6](#cr6).


## MX1

[Mixed leading pair](proof-audit/mixed.md?plain=1#L23-L32) · p. 39

Uses [GP1](#gp1), [SR1](#sr1), [RU1](#ru1), [UN3](#un3).

- [mixed5.py](proof-audit/mixed5.py) · [log](proof-audit/logs/mixed5.json)

## MX2

[Small remainder](proof-audit/mixed.md?plain=1#L33-L38) · p. 40

Uses [MX1](#mx1), [SR4](#sr4).


## MX4

[Mixed extensions](proof-audit/mixed.md?plain=1#L43-L50) · p. 40

Uses [MX2](#mx2), [SR3](#sr3).


## FR2

[Exterior increment](proof-audit/nonpair.md?plain=1#L35-L42) · p. 40

Uses [FR1](#fr1), [MX4](#mx4).


## FR3

[Distant small degrees](proof-audit/nonpair.md?plain=1#L43-L46) · p. 40

Uses [FR2](#fr2), [MX3](#mx3), [CR6](#cr6).

- [far5.py](proof-audit/far5.py) · [log](proof-audit/logs/far5.json)

## NP1

[Near spectrum](proof-audit/nonpair.md?plain=1#L3-L10) · p. 40

Uses [PA4](#pa4), [PA7](#pa7), [RU1](#ru1), [UN3](#un3), [MX1](#mx1).


## NP2

[Two-clique traces](proof-audit/nonpair.md?plain=1#L11-L16) · p. 40

Uses [NP1](#np1), [H6](#h6).


## NP3

[Near nongraph ridges](proof-audit/nonpair.md?plain=1#L17-L24) · p. 40

Uses [NP2](#np2), [MX4](#mx4), [CR6](#cr6).

- [near5.py](proof-audit/near5.py) · [log](proof-audit/logs/near5.json)

## MX5

[Mixed cases](proof-audit/mixed.md?plain=1#L51-L53) · p. 40

Uses [MX3](#mx3), [MX4](#mx4).

- [mixed5.py](proof-audit/mixed5.py) · [log](proof-audit/logs/mixed5.json)

## GP2

[Graph stars](proof-audit/mixed.md?plain=1#L9-L22) · p. 40

Uses [GP1](#gp1).

- [gp5.py](proof-audit/gp5.py) · [log](proof-audit/logs/gp5.json)

## AP5

[Near-pair residual rank](proof-audit/nonpair.md?plain=1#L47-L49) · p. 41

Uses [FR3](#fr3), [NP3](#np3), [MX5](#mx5), [GP2](#gp2), [TW4](#tw4).


## TR1

[Exceptional separation](proof-audit/transfer.md?plain=1#L35-L44) · p. 41

Uses [DP4](#dp4), [LT5](#lt5), [AP5](#ap5), [SR4](#sr4), [K3](#k3).


## TR2

[Second degree](proof-audit/transfer.md?plain=1#L45-L54) · p. 41

Uses [TR1](#tr1), [PA3](#pa3), [K4](#k4).

- [transfer5.py](proof-audit/transfer5.py) · [log](proof-audit/logs/transfer5.json)

## TR3

[At most 160 residual faces](proof-audit/transfer.md?plain=1#L55-L61) · p. 41

Uses [TR2](#tr2), [K2](#k2).

- [transfer5.py](proof-audit/transfer5.py) · [log](proof-audit/logs/transfer5.json)

## SQ2

[Necessary costs](proof-audit/fivedeg.md?plain=1#L43-L45) · p. 41

Uses [SQ1](#sq1), [TR3](#tr3).


## P39

[Size 39](proof-audit/peel.md?plain=1#L53-L56) · p. 41

Uses [TW4](#tw4), [PE3](#pe3).

- [twentyfive.py](proof-audit/twentyfive.py) · [log](proof-audit/logs/twentyfive.json)

## Y25

[At least 26 outside](proof-audit/peel.md?plain=1#L57-L60) · p. 41

Uses [P39](#p39), [XC5](#xc5).

- [twentyfive.py](proof-audit/twentyfive.py) · [log](proof-audit/logs/twentyfive.json)

## JM1

[Principal powers](proof-audit/joint.md?plain=1#L31-L40) · p. 41

Uses [SQ2](#sq2), [LT4](#lt4), [Y25](#y25), [K4](#k4), [UN3](#un3).


## JM2

[Adding a greedy clique](proof-audit/joint.md?plain=1#L41-L48) · p. 41

Uses [JM1](#jm1), [SR2](#sr2), [TW4](#tw4).


## DO2

[Exceptional contacts](proof-audit/dimension.md?plain=1#L7-L14) · p. 42

Uses [DO1](#do1), [JM2](#jm2).


## DO3

[Positive extensions](proof-audit/dimension.md?plain=1#L15-L22) · p. 42

Uses [DO2](#do2), [DP4](#dp4).


## JM3

[Last batch](proof-audit/joint.md?plain=1#L49-L56) · p. 42

Uses [JM2](#jm2), [DP4](#dp4).


## DO4

[Joint moments](proof-audit/dimension.md?plain=1#L23-L26) · p. 42

Uses [DO3](#do3), [JM3](#jm3).

- [dim5.py](proof-audit/dim5.py) · [log](proof-audit/logs/dim5.json)

## DO5

[Concentrating increments](proof-audit/dimension.md?plain=1#L27-L34) · p. 42

Uses [JM1](#jm1), [G1](#g1).


## UN4

[Interlacing](proof-audit/union.md?plain=1#L29-L31) · p. 42

Uses [UN3](#un3), [K4](#k4).


## DO6

[Component recursion](proof-audit/dimension.md?plain=1#L35-L38) · p. 42

Uses [DO4](#do4), [DO5](#do5), [LT5](#lt5), [TW4](#tw4), [UN4](#un4).


## DL1

[Tied degrees](proof-audit/dimension.md?plain=1#L43-L48) · p. 42

Uses [DO6](#do6), [LT5](#lt5).


## DL2

[Contacts between groups](proof-audit/dimension.md?plain=1#L49-L52) · p. 42

Uses [DL1](#dl1), [JM2](#jm2).


## DL3

[Distance two](proof-audit/dimension.md?plain=1#L53-L56) · p. 43

Uses [DL1](#dl1), [FD4](#fd4), [DO4](#do4).


## P40

[Size 40](proof-audit/peel.md?plain=1#L61-L71) · p. 43

Uses [Y25](#y25), [PE3](#pe3), [XC3](#xc3).

- [faster40.py](proof-audit/faster40.py) · [log](proof-audit/logs/faster40.json)

## JP1

[Fourth residual spectrum](proof-audit/joint.md?plain=1#L3-L10) · p. 43

Uses [UN4](#un4), [CR1](#cr1), [TW4](#tw4).


## JP2

[Negative diagonal](proof-audit/joint.md?plain=1#L11-L18) · p. 43

Uses [JP1](#jp1), [SQ1](#sq1), [TR1](#tr1), [H6](#h6).


## RF1

[Exact restoration](proof-audit/fine.md?plain=1#L3-L12) · p. 43

Uses [JP2](#jp2), [SQ2](#sq2).


## RF2

[Single contact](proof-audit/fine.md?plain=1#L13-L24) · p. 43

Uses [RF1](#rf1), [AP5](#ap5), [PA3](#pa3), [TW4](#tw4).


## RF4

[Contact deductions](proof-audit/fine.md?plain=1#L29-L36) · p. 43

Uses [RF2](#rf2), [JM3](#jm3), [PA2](#pa2).


## RF3

[Three distant columns](proof-audit/fine.md?plain=1#L25-L28) · p. 43

Uses [RF1](#rf1), [SR4](#sr4).


## JP4

[Three special steps](proof-audit/joint.md?plain=1#L23-L30) · p. 43

Uses [SQ1](#sq1), [SR4](#sr4), [TR1](#tr1), [H6](#h6).


## JP3

[Scaling columns](proof-audit/joint.md?plain=1#L19-L22) · p. 44

Uses [JP2](#jp2).

- [joint.py](proof-audit/joint.py) · [log](proof-audit/logs/joint.json)

## DG1

[Five ridges](proof-audit/fivedeg.md?plain=1#L3-L9) · p. 44

Uses [TR3](#tr3), [TW4](#tw4), [H2](#h2), [RU1](#ru1), [UN3](#un3).


## DG2

[Five-column compression](proof-audit/fivedeg.md?plain=1#L10-L17) · p. 44

Uses [DG1](#dg1), [Sign](#sign).

- [fivedeg.py](proof-audit/fivedeg.py) · [log](proof-audit/logs/fivedeg.json)

## DG3

[Cross squares](proof-audit/fivedeg.md?plain=1#L18-L28) · p. 44

Uses [DG2](#dg2), [H6](#h6).


## DG4

[Fifth degree at most 16](proof-audit/fivedeg.md?plain=1#L29-L38) · p. 44

Uses [DG3](#dg3), [Inv2](#inv2).

- [fivedeg.py](proof-audit/fivedeg.py) · [log](proof-audit/logs/fivedeg.json)

## JM4

[Size and remainder](proof-audit/joint.md?plain=1#L57-L59) · p. 44

Uses [JM3](#jm3), [JP4](#jp4), [JP3](#jp3), [DG4](#dg4), [P39](#p39).

- [joint.py](proof-audit/joint.py) · [log](proof-audit/logs/joint.json)

## RF5

[At most 115 faces](proof-audit/fine.md?plain=1#L37-L43) · p. 44

Uses [RF4](#rf4), [RF3](#rf3), [JM4](#jm4).

- [fine5.py](proof-audit/fine5.py) · [log](proof-audit/logs/fine5.json)

## DO7

[Dimension at most eight](proof-audit/dimension.md?plain=1#L39-L42) · p. 44

Uses [DO6](#do6), [P40](#p40), [RF5](#rf5).

- [dim5.py](proof-audit/dim5.py) · [log](proof-audit/logs/dim5.json)

## DL4

[Dimension at most five](proof-audit/dimension.md?plain=1#L57-L59) · p. 45

Uses [DL2](#dl2), [DL3](#dl3), [DO7](#do7), [RF5](#rf5), [JP3](#jp3).

- [low5.py](proof-audit/low5.py) · [log](proof-audit/logs/low5.json)

## LK1

[Choosing a vertex](proof-audit/link.md?plain=1#L3-L6) · p. 45

Uses [XC1](#xc1), [TW4](#tw4), [LT5](#lt5), [RF5](#rf5), [P40](#p40).


## LK5

[Dimensions two and three](proof-audit/link.md?plain=1#L26-L29) · p. 45

Uses [LK1](#lk1), [LK2](#lk2), [LK4](#lk4).

- [link5.py](proof-audit/link5.py) · [log](proof-audit/logs/link5.json)

## LI3

[Eight omissions](proof-audit/link.md?plain=1#L44-L46) · p. 45

Uses [LI2](#li2), [LK3](#lk3), [LK1](#lk1).

- [inertia5.py](proof-audit/inertia5.py) · [log](proof-audit/logs/inertia5.json)

## AN3

[Near vertex choice](proof-audit/angles.md?plain=1#L22-L25) · p. 45

Uses [AN2](#an2), [LI3](#li3), [TW4](#tw4).


## AN4

[Distant vertex choice](proof-audit/angles.md?plain=1#L26-L33) · p. 45

Uses [AN2](#an2), [LK1](#lk1), [RF3](#rf3), [LI3](#li3).


## AN5

[Eight faces](proof-audit/angles.md?plain=1#L34-L41) · p. 45

Uses [DL2](#dl2), [LI3](#li3), [TW4](#tw4), [DO4](#do4).


## K5

[Rank five](proof-audit/angles.md?plain=1#L42-L46) · p. 45

Uses [G1](#g1), [DL4](#dl4), [LK5](#lk5), [AN3](#an3), [AN4](#an4), [AN5](#an5), [Y25](#y25).

- [wide4run.py](proof-audit/wide4run.py) · [log](proof-audit/logs/wide4run.json)
- [wide5run.py](proof-audit/wide5run.py) · [log](proof-audit/logs/wide5run.json)

## CI1

[Critical two-step count](proof-audit/critical.md?plain=1#L3-L7) · p. 46

Uses [G3](#g3), [K1](#k1), [K2](#k2), [K3](#k3), [K4](#k4), [K5](#k5), [P267](#p267), [Sign](#sign), [PC1](#pc1).


## CI2

[Small negative cliques](proof-audit/critical.md?plain=1#L8-L12) · p. 46

Uses [CI1](#ci1).


## CI3

[Quadratic trace](proof-audit/critical.md?plain=1#L13-L24) · p. 46

Uses [CI2](#ci2).

- [critical.py](proof-audit/critical.py) · [log](proof-audit/logs/critical.json)

## CI4

[Large negative cliques](proof-audit/critical.md?plain=1#L25-L34) · p. 46

Uses [CI3](#ci3), [Inv2](#inv2).

- [critical.py](proof-audit/critical.py) · [log](proof-audit/logs/critical.json)

## CI5

[Critical degree](proof-audit/critical.md?plain=1#L35-L37) · p. 46

Uses [CI4](#ci4).

- [critical.py](proof-audit/critical.py) · [log](proof-audit/logs/critical.json)

## LL2

[Star contacts](proof-audit/lo.md?plain=1#L11-L14) · p. 46

Uses [XC1](#xc1), [G3](#g3).


## LL3

[Vertex choice](proof-audit/lo.md?plain=1#L15-L21) · p. 46

Uses [CI5](#ci5), [LL2](#ll2), [LT4](#lt4), [LT5](#lt5), [Graph](#graph).


## LL7

[Unbounded intervals](proof-audit/lo.md?plain=1#L46-L53) · p. 47

Uses [LL6](#ll6), [LL1](#ll1), [LL3](#ll3).

- [ranges.py](proof-audit/ranges.py) · [log](proof-audit/logs/ranges.json)

## LL8

[Finite boxes](proof-audit/lo.md?plain=1#L54-L57) · p. 47

Uses [LL7](#ll7).

- [ranges.py](proof-audit/ranges.py) · [log](proof-audit/logs/ranges.json)

## Dmin

[Dimension floor](proof-audit/lo.md?plain=1#L58-L60) · p. 47

Uses [LL8](#ll8).

- [ranges.py](proof-audit/ranges.py) · [log](proof-audit/logs/ranges.json)

## SC2

[Projection form](proof-audit/ten.md?plain=1#L7-L12) · p. 47

Uses [G3](#g3).


## SC1

[Compressed top eigenvalue](proof-audit/ten.md?plain=1#L3-L6) · p. 47

Uses [G3](#g3).


## DF1

[Near stars](proof-audit/d45.md?plain=1#L3-L6) · p. 47

Uses [LL3](#ll3), [LI2](#li2).


## DF2

[Dimension four](proof-audit/d45.md?plain=1#L7-L12) · p. 47

Uses [DF1](#df1), [Dmin](#dmin), [LL1](#ll1), [LL7](#ll7), [LL8](#ll8).

- [range4.py](proof-audit/range4.py) · [log](proof-audit/logs/range4.json)

## D4

[Four-dimensional check](proof-audit/d45.md?plain=1#L13-L16) · p. 47

Uses [DF2](#df2).

- [range4.py](proof-audit/range4.py) · [log](proof-audit/logs/range4.json)

## DF4

[Rank six in dimension five](proof-audit/d45.md?plain=1#L21-L26) · p. 47

Uses [D4](#d4), [LL2](#ll2), [LL1](#ll1).


## DF3

[External components](proof-audit/d45.md?plain=1#L17-L20) · p. 47

Uses [LL1](#ll1), [LL4](#ll4).

- [range5.py](proof-audit/range5.py) · [log](proof-audit/logs/range5.json)

## DF5

[Capped positive trace](proof-audit/d45.md?plain=1#L27-L30) · p. 47

Uses [DF1](#df1), [LL6](#ll6).

- [range5.py](proof-audit/range5.py) · [log](proof-audit/logs/range5.json)

## D5

[Dimension five](proof-audit/d45.md?plain=1#L31-L37) · p. 48

Uses [DF3](#df3), [DF4](#df4), [DF5](#df5), [LL7](#ll7).

- [range5.py](proof-audit/range5.py) · [log](proof-audit/logs/range5.json)

## DSX1

[Layer sizes](proof-audit/d6.md?plain=1#L3-L14) · p. 48

Uses [D5](#d5), [DF4](#df4), [LL1](#ll1), [DF3](#df3).


## DV1

[Adjacent cuts](proof-audit/d7.md?plain=1#L3-L9) · p. 48

Uses [DF4](#df4), [LL3](#ll3), [DSX1](#dsx1).


## SC3

[Grid estimates](proof-audit/ten.md?plain=1#L13-L18) · p. 48

Uses [SC1](#sc1), [DV1](#dv1).


## NX3

[Deficit at a retained vertex](proof-audit/nine.md?plain=1#L13-L18) · p. 48

Uses [LL1](#ll1), [DF4](#df4), [G3](#g3).

- [zero9.py](proof-audit/zero9.py) · [log](proof-audit/logs/zero9.json)

## NX5

[Trace and cut edges](proof-audit/nine.md?plain=1#L27-L32) · p. 48

Uses [DV1](#dv1), [LL2](#ll2), [NX3](#nx3).


## NX6

[Layer table](proof-audit/nine.md?plain=1#L33-L36) · p. 48

Uses [NX5](#nx5).

- [proj9.py](proof-audit/proj9.py) · [log](proof-audit/logs/proj9.json)

## SC4

[Rank-ten distance](proof-audit/ten.md?plain=1#L19-L24) · p. 48

Uses [SC2](#sc2), [SC3](#sc3), [NX6](#nx6), [LL1](#ll1), [LL2](#ll2).

- [schur10.py](proof-audit/schur10.py) · [log](proof-audit/logs/schur10.json)

## FSZ1

[Fourth trace](proof-audit/d15.md?plain=1#L3-L8) · p. 48

Uses [CI1](#ci1), [CI4](#ci4).


## FSZ2

[Polynomial check](proof-audit/d15.md?plain=1#L9-L12) · p. 48

Uses [FSZ1](#fsz1).

- [b15.py](proof-audit/b15.py) · [log](proof-audit/logs/b15.json)

## SX1

[Keeping the diagonal](proof-audit/six.md?plain=1#L3-L8) · p. 49

Uses [PC3](#pc3), [PC4](#pc4), [PC5](#pc5), [PC6](#pc6), [UN3](#un3).


## SX2

[Initial rank-six check](proof-audit/six.md?plain=1#L9-L14) · p. 49

Uses [SX1](#sx1), [PC7](#pc7).

- [six.py](proof-audit/six.py) · [log](proof-audit/logs/six.json)

## SX3

[Equal tail](proof-audit/six.md?plain=1#L15-L20) · p. 49

Uses [G3](#g3), [Sign](#sign).


## SX4

[Negative tails](proof-audit/six.md?plain=1#L21-L24) · p. 49

Uses [SX3](#sx3), [UN3](#un3).


## SX5

[Adding a clique](proof-audit/six.md?plain=1#L25-L28) · p. 49

Uses [SX4](#sx4), [JM2](#jm2), [JM3](#jm3).


## DSX2

[Three-ridge intersection](proof-audit/d6.md?plain=1#L15-L20) · p. 49

Uses [LL2](#ll2), [LL3](#ll3).


## DSX3

[Two leading terms](proof-audit/d6.md?plain=1#L21-L29) · p. 49

Uses [DSX2](#dsx2), [LK3](#lk3), [LT1](#lt1), [K3](#k3), [DF1](#df1).


## DV5

[Alternative two-term bounds](proof-audit/d7.md?plain=1#L35-L48) · p. 49

Uses [DSX3](#dsx3), [Inv2](#inv2).


## DSX4

[Prefix profiles](proof-audit/d6.md?plain=1#L30-L35) · p. 49

Uses [DSX3](#dsx3), [LL5](#ll5), [LL6](#ll6).

- [range6.py](proof-audit/range6.py) · [log](proof-audit/logs/range6.json)
- [range66.py](proof-audit/range66.py) · [log](proof-audit/logs/range66.json)

## DV6

[Lower profiles](proof-audit/d7.md?plain=1#L49-L52) · p. 50

Uses [DV5](#dv5), [DSX4](#dsx4).


## DV2

[Star projections](proof-audit/d7.md?plain=1#L10-L17) · p. 50

Uses [DV1](#dv1), [B0](#b0).


## DSX5

[Dimension six at rank six](proof-audit/d6.md?plain=1#L36-L39) · p. 50

Uses [DSX4](#dsx4), [DSX1](#dsx1), [DF5](#df5).

- [range66.py](proof-audit/range66.py) · [log](proof-audit/logs/range66.json)

## D6

[Dimension six](proof-audit/d6.md?plain=1#L40-L42) · p. 50

Uses [DSX5](#dsx5), [DSX4](#dsx4).

- [range6.py](proof-audit/range6.py) · [log](proof-audit/logs/range6.json)

## DV3

[Dimension-seven layers](proof-audit/d7.md?plain=1#L18-L25) · p. 50

Uses [DV2](#dv2), [LL1](#ll1), [DF3](#df3), [D6](#d6).

- [layer7.py](proof-audit/layer7.py) · [log](proof-audit/logs/layer7.json)

## DV4

[Common layers](proof-audit/d7.md?plain=1#L26-L34) · p. 50

Uses [DSX2](#dsx2), [DV3](#dv3), [LT5](#lt5).


## DV7

[Size bound](proof-audit/d7.md?plain=1#L53-L58) · p. 50

Uses [DV6](#dv6), [DV4](#dv4), [DF5](#df5), [LL7](#ll7).

- [range76.py](proof-audit/range76.py) · [log](proof-audit/logs/range76.json)

## DV8

[Rank six in dimension seven](proof-audit/d7.md?plain=1#L59-L62) · p. 50

Uses [DV7](#dv7).


## DV9

[Rank seven in dimension seven](proof-audit/d7.md?plain=1#L63-L68) · p. 50

Uses [DV8](#dv8), [DV4](#dv4), [DV6](#dv6).

- [range7.py](proof-audit/range7.py) · [log](proof-audit/logs/range7.json)

## D7

[Dimension seven](proof-audit/d7.md?plain=1#L69-L71) · p. 50

Uses [DV9](#dv9), [Dmin](#dmin).

- [range7.py](proof-audit/range7.py) · [log](proof-audit/logs/range7.json)

## DE1

[Two candidates](proof-audit/d8.md?plain=1#L3-L9) · p. 50

Uses [D7](#d7), [DV3](#dv3), [DV4](#dv4), [DSX2](#dsx2).

- [range8.py](proof-audit/range8.py) · [log](proof-audit/logs/range8.json)

## DE2

[Two-point selection](proof-audit/d8.md?plain=1#L10-L19) · p. 51

Uses [DE1](#de1), [DF4](#df4), [LL2](#ll2).


## DE3

[Rank-six deficit](proof-audit/d8.md?plain=1#L20-L23) · p. 51

Uses [DE2](#de2), [DSX3](#dsx3), [DF1](#df1).

- [range8.py](proof-audit/range8.py) · [log](proof-audit/logs/range8.json)

## DE4

[Rank-seven split](proof-audit/d8.md?plain=1#L24-L29) · p. 51

Uses [DE1](#de1), [DV1](#dv1), [DV5](#dv5), [LI2](#li2).


## DE5

[Uniform deficits](proof-audit/d8.md?plain=1#L30-L35) · p. 51

Uses [DV5](#dv5).


## DE6

[Lower ranks](proof-audit/d8.md?plain=1#L36-L43) · p. 51

Uses [DE3](#de3), [DE4](#de4), [DE5](#de5), [DV6](#dv6), [DF5](#df5), [LL7](#ll7).

- [range8.py](proof-audit/range8.py) · [log](proof-audit/logs/range8.json)

## D8

[Dimension eight](proof-audit/d8.md?plain=1#L44-L48) · p. 51

Uses [DE6](#de6), [DSX4](#dsx4), [Dmin](#dmin).

- [range8b.py](proof-audit/range8b.py) · [log](proof-audit/logs/range8b.json)

## DN1

[Two-point layers](proof-audit/d9.md?plain=1#L3-L10) · p. 51

Uses [D8](#d8), [DV3](#dv3), [DE1](#de1), [DE2](#de2).

- [range9.py](proof-audit/range9.py) · [log](proof-audit/logs/range9.json)

## DN4

[Four ridges](proof-audit/d9.md?plain=1#L21-L26) · p. 51

Uses [DN1](#dn1), [DV1](#dv1), [LT5](#lt5).


## DN5

[Five layers](proof-audit/d9.md?plain=1#L27-L30) · p. 51

Uses [DN4](#dn4).

- [range9b.py](proof-audit/range9b.py) · [log](proof-audit/logs/range9b.json)

## DN6

[Upper seven ranks](proof-audit/d9.md?plain=1#L31-L40) · p. 51

Uses [DN5](#dn5), [DSX4](#dsx4), [DV5](#dv5), [LL7](#ll7), [DF5](#df5).

- [range9b.py](proof-audit/range9b.py) · [log](proof-audit/logs/range9b.json)

## DN2

[Link deficits](proof-audit/d9.md?plain=1#L11-L16) · p. 52

Uses [DN1](#dn1), [DE3](#de3), [DE5](#de5), [DSX3](#dsx3).

- [range9.py](proof-audit/range9.py) · [log](proof-audit/logs/range9.json)

## DN3

[Lower three ranks](proof-audit/d9.md?plain=1#L17-L20) · p. 52

Uses [DN2](#dn2), [DV6](#dv6), [LL7](#ll7), [DF5](#df5).

- [range9.py](proof-audit/range9.py) · [log](proof-audit/logs/range9.json)

## D9

[Dimension nine](proof-audit/d9.md?plain=1#L41-L43) · p. 52

Uses [DN6](#dn6), [DN3](#dn3), [Dmin](#dmin).


## OM1

[Cross columns](proof-audit/omit15.md?plain=1#L3-L8) · p. 52

Uses [G3](#g3), [K5](#k5), [G2](#g2), [LL1](#ll1), [DF3](#df3).


## OM2

[Small main block](proof-audit/omit15.md?plain=1#L9-L16) · p. 52

Uses [OM1](#om1), [LL6](#ll6), [LI2](#li2).


## OM3

[Large main block](proof-audit/omit15.md?plain=1#L17-L26) · p. 52

Uses [OM1](#om1), [LL5](#ll5), [LT4](#lt4), [Inv2](#inv2).


## OM4

[Incomplete graph](proof-audit/omit15.md?plain=1#L27-L33) · p. 52

Uses [OM3](#om3).


## OM5

[Complete graph](proof-audit/omit15.md?plain=1#L34-L38) · p. 52

Uses [OM3](#om3).


## OM6

[Nine omissions](proof-audit/omit15.md?plain=1#L39-L41) · p. 53

Uses [OM2](#om2), [OM4](#om4), [OM5](#om5).

- [omit15.py](proof-audit/omit15.py) · [log](proof-audit/logs/omit15.json)

## DX1

[Two rank-six candidates](proof-audit/d10.md?plain=1#L3-L6) · p. 53

Uses [D9](#d9), [OM6](#om6), [DE2](#de2), [DV3](#dv3), [DV4](#dv4).


## DX2

[Corrected rank-six loss](proof-audit/d10.md?plain=1#L7-L12) · p. 53

Uses [DX1](#dx1), [DSX3](#dsx3), [DV5](#dv5).

- [range10six.py](proof-audit/range10six.py) · [log](proof-audit/logs/range10six.json)

## DX3

[Rank-six ranges](proof-audit/d10.md?plain=1#L13-L16) · p. 53

Uses [DX2](#dx2), [LL7](#ll7), [DF5](#df5), [DV6](#dv6).

- [range10six.py](proof-audit/range10six.py) · [log](proof-audit/logs/range10six.json)

## DX4

[Ranks seven through nine](proof-audit/d10.md?plain=1#L17-L20) · p. 53

Uses [DN1](#dn1), [D9](#d9), [DV3](#dv3), [DE1](#de1).


## DX5

[Deficit comparison](proof-audit/d10.md?plain=1#L21-L24) · p. 53

Uses [DX4](#dx4), [DV5](#dv5), [DSX3](#dsx3), [DX2](#dx2).

- [range10.py](proof-audit/range10.py) · [log](proof-audit/logs/range10.json)
- [range109.py](proof-audit/range109.py) · [log](proof-audit/logs/range109.json)

## DX6

[Degree boxes](proof-audit/d10.md?plain=1#L25-L28) · p. 53

Uses [DX5](#dx5), [DV6](#dv6), [DSX4](#dsx4), [DF5](#df5), [LL7](#ll7), [DX3](#dx3).

- [range10.py](proof-audit/range10.py) · [log](proof-audit/logs/range10.json)
- [range109.py](proof-audit/range109.py) · [log](proof-audit/logs/range109.json)

## DX7

[Six layers](proof-audit/d10.md?plain=1#L29-L34) · p. 53

Uses [D9](#d9), [DV1](#dv1), [LT5](#lt5), [LL3](#ll3).


## DX8

[Six-layer check](proof-audit/d10.md?plain=1#L35-L40) · p. 53

Uses [DX7](#dx7), [DV1](#dv1).

- [range10b.py](proof-audit/range10b.py) · [log](proof-audit/logs/range10b.json)

## DX9

[Ranks ten through sixteen](proof-audit/d10.md?plain=1#L41-L50) · p. 53

Uses [DX8](#dx8), [DV3](#dv3), [DV4](#dv4), [DSX4](#dsx4), [DV5](#dv5), [LL7](#ll7), [DF5](#df5).

- [range109.py](proof-audit/range109.py) · [log](proof-audit/logs/range109.json)
- [range10b.py](proof-audit/range10b.py) · [log](proof-audit/logs/range10b.json)

## D10

[Dimension ten](proof-audit/d10.md?plain=1#L51-L53) · p. 53

Uses [DX3](#dx3), [DX6](#dx6), [DX9](#dx9), [Dmin](#dmin).


## EL1

[Three candidates](proof-audit/d116.md?plain=1#L3-L6) · p. 53

Uses [D10](#d10), [DX1](#dx1), [DV1](#dv1), [OM6](#om6).


## EL2

[Rank-six loss](proof-audit/d116.md?plain=1#L7-L10) · p. 54

Uses [EL1](#el1), [DX2](#dx2), [DSX3](#dsx3).


## EL5

[Common direction](proof-audit/d116.md?plain=1#L24-L27) · p. 54

Uses [LL6](#ll6), [G1](#g1).


## EL3

[Second congruence](proof-audit/d116.md?plain=1#L11-L14) · p. 54

Uses [OM1](#om1), [OM2](#om2), [LL6](#ll6).


## EL4

[Quadratic criterion](proof-audit/d116.md?plain=1#L15-L23) · p. 54

Uses [EL3](#el3), [LL6](#ll6).


## EL6

[Common-ridge test](proof-audit/d116.md?plain=1#L28-L34) · p. 54

Uses [EL5](#el5), [EL4](#el4).


## EL7

[Rank six in dimension eleven](proof-audit/d116.md?plain=1#L35-L37) · p. 54

Uses [EL2](#el2), [EL6](#el6), [DV6](#dv6), [LL7](#ll7), [DF5](#df5).

- [range116.py](proof-audit/range116.py) · [log](proof-audit/logs/range116.json)

## ES3

[Dispersed third prefix](proof-audit/d117.md?plain=1#L13-L16) · p. 54

Uses [G3](#g3), [Inv2](#inv2), [LL2](#ll2).


## ES4

[Four concentrated ridges](proof-audit/d117.md?plain=1#L17-L20) · p. 54

Uses [G3](#g3), [LT5](#lt5), [LL2](#ll2).


## ES5

[Three-ridge space](proof-audit/d117.md?plain=1#L21-L24) · p. 54

Uses [ES3](#es3), [ES4](#es4), [Sign](#sign).


## ES1

[Three candidates and layers](proof-audit/d117.md?plain=1#L3-L8) · p. 54

Uses [D10](#d10), [DV3](#dv3), [DX4](#dx4), [LT5](#lt5), [EL1](#el1).


## ES2

[Variable deficits](proof-audit/d117.md?plain=1#L9-L12) · p. 54

Uses [ES1](#es1), [DX2](#dx2), [DV5](#dv5).

- [range117.py](proof-audit/range117.py) · [log](proof-audit/logs/range117.json)
- [range118.py](proof-audit/range118.py) · [log](proof-audit/logs/range118.json)

## ES6

[Rank-seven coverage](proof-audit/d117.md?plain=1#L25-L28) · p. 54

Uses [ES5](#es5), [ES2](#es2), [DV6](#dv6), [LL6](#ll6), [LL7](#ll7), [DF5](#df5).

- [range117.py](proof-audit/range117.py) · [log](proof-audit/logs/range117.json)

## ES7

[Negative inertia](proof-audit/d117.md?plain=1#L29-L32) · p. 55

Uses [LL2](#ll2), [LL6](#ll6), [DF5](#df5).

- [range118.py](proof-audit/range118.py) · [log](proof-audit/logs/range118.json)

## ES8

[Rank eight](proof-audit/d117.md?plain=1#L33-L35) · p. 55

Uses [ES2](#es2), [ES7](#es7), [DV6](#dv6), [LL7](#ll7), [ES6](#es6).

- [range118.py](proof-audit/range118.py) · [log](proof-audit/logs/range118.json)

## EN1

[Ranks nine through seventeen](proof-audit/d11.md?plain=1#L3-L6) · p. 55

Uses [D10](#d10), [DV3](#dv3), [DX4](#dx4), [DV5](#dv5).

- [range11.py](proof-audit/range11.py) · [log](proof-audit/logs/range11.json)

## EN2

[Sixteen faces](proof-audit/d11.md?plain=1#L7-L10) · p. 55

Uses [Sign](#sign).


## EN3

[Local support](proof-audit/d11.md?plain=1#L11-L18) · p. 55

Uses [EN1](#en1), [EN2](#en2), [DF3](#df3), [AN1](#an1), [LL7](#ll7), [ES6](#es6), [DF5](#df5), [DSX4](#dsx4).

- [range11.py](proof-audit/range11.py) · [log](proof-audit/logs/range11.json)

## D11

[Dimension eleven](proof-audit/d11.md?plain=1#L19-L21) · p. 55

Uses [EL7](#el7), [ES6](#es6), [ES8](#es8), [EN3](#en3), [Dmin](#dmin).

- [range11.py](proof-audit/range11.py) · [log](proof-audit/logs/range11.json)

## DT1

[Three candidates](proof-audit/d126.md?plain=1#L26-L29) · p. 55

Uses [D11](#d11), [EL1](#el1), [DX2](#dx2), [ES1](#es1), [ES2](#es2).


## DT2

[Third term](proof-audit/d126.md?plain=1#L30-L35) · p. 55

Uses [DT1](#dt1), [ES3](#es3), [ES4](#es4), [ES5](#es5).


## CY1

[Cycle projection](proof-audit/d126.md?plain=1#L3-L6) · p. 55

Uses [AN1](#an1).


## CY2

[Truncation](proof-audit/d126.md?plain=1#L7-L14) · p. 55

Uses [CY1](#cy1), [AN2](#an2).


## CY3

[Cyclic prefixes](proof-audit/d126.md?plain=1#L15-L25) · p. 55

Uses [CY2](#cy2), [AN2](#an2), [LL4](#ll4), [DF3](#df3).

- [range126.py](proof-audit/range126.py) · [log](proof-audit/logs/range126.json)

## DT3

[Dimension twelve at rank six](proof-audit/d126.md?plain=1#L36-L38) · p. 55

Uses [DT2](#dt2), [CY3](#cy3), [EL6](#el6), [ES6](#es6), [LL7](#ll7), [DF5](#df5).

- [range126.py](proof-audit/range126.py) · [log](proof-audit/logs/range126.json)

## TT1

[Ranks seven and eight](proof-audit/d127.md?plain=1#L3-L8) · p. 56

Uses [D11](#d11), [ES1](#es1), [ES2](#es2), [DT1](#dt1).

- [range127.py](proof-audit/range127.py) · [log](proof-audit/logs/range127.json)

## TT2

[Changing the vertex](proof-audit/d127.md?plain=1#L9-L12) · p. 56

Uses [TT1](#tt1), [CY3](#cy3), [ES6](#es6), [DF5](#df5).


## TT3

[Outside four ridges](proof-audit/d127.md?plain=1#L13-L16) · p. 56

Uses [TT2](#tt2), [DV1](#dv1), [LL2](#ll2).


## TT4

[Three finite prefixes](proof-audit/d127.md?plain=1#L17-L22) · p. 56

Uses [TT3](#tt3), [DSX3](#dsx3), [LT1](#lt1), [K4](#k4), [ES3](#es3).

- [range127.py](proof-audit/range127.py) · [log](proof-audit/logs/range127.json)

## TT5

[Third-prefix tail](proof-audit/d127.md?plain=1#L23-L26) · p. 56

Uses [TT3](#tt3), [ES5](#es5).


## TT6

[Finite and infinite tests](proof-audit/d127.md?plain=1#L27-L31) · p. 56

Uses [TT4](#tt4), [TT5](#tt5), [CY3](#cy3), [ES6](#es6), [LL7](#ll7), [DF5](#df5).

- [range127.py](proof-audit/range127.py) · [log](proof-audit/logs/range127.json)

## TWL1

[Higher ranks](proof-audit/d12.md?plain=1#L3-L6) · p. 56

Uses [D11](#d11), [EN1](#en1), [ES1](#es1), [DV3](#dv3).


## TWL2

[Exterior trace](proof-audit/d12.md?plain=1#L7-L10) · p. 56

Uses [ES7](#es7), [EN2](#en2), [Sign](#sign).


## TWL3

[Rank partition](proof-audit/d12.md?plain=1#L11-L16) · p. 56

Uses [TWL1](#twl1), [TWL2](#twl2), [CY3](#cy3), [EN3](#en3), [ES6](#es6).

- [range12.py](proof-audit/range12.py) · [log](proof-audit/logs/range12.json)

## D12

[Dimension twelve](proof-audit/d12.md?plain=1#L17-L21) · p. 56

Uses [D11](#d11), [DT3](#dt3), [TT6](#tt6), [TWL3](#twl3), [Dmin](#dmin).

- [range12.py](proof-audit/range12.py) · [log](proof-audit/logs/range12.json)

## TH1

[Dimension thirteen](proof-audit/d136.md?plain=1#L3-L6) · p. 56

Uses [D12](#d12), [DT1](#dt1), [OM6](#om6).

- [range136.py](proof-audit/range136.py) · [log](proof-audit/logs/range136.json)

## TSX1

[Lower-rank candidates](proof-audit/d137.md?plain=1#L3-L6) · p. 56

Uses [D12](#d12), [TT1](#tt1), [TH1](#th1).


## TSX2

[Layers and crossing](proof-audit/d137.md?plain=1#L7-L10) · p. 57

Uses [TSX1](#tsx1), [TT2](#tt2), [TT3](#tt3), [CY3](#cy3).


## TSX3

[Third prefix](proof-audit/d137.md?plain=1#L11-L14) · p. 57

Uses [TSX2](#tsx2), [TT4](#tt4), [TT5](#tt5), [ES5](#es5).

- [range137.py](proof-audit/range137.py) · [log](proof-audit/logs/range137.json)

## TSX4

[Ranks seven and eight](proof-audit/d137.md?plain=1#L15-L19) · p. 57

Uses [TSX3](#tsx3), [LL7](#ll7), [CY3](#cy3), [DF5](#df5), [ES6](#es6).

- [range137.py](proof-audit/range137.py) · [log](proof-audit/logs/range137.json)

## HN1

[High-rank selection](proof-audit/d13.md?plain=1#L3-L8) · p. 57

Uses [D12](#d12), [TWL1](#twl1), [TSX4](#tsx4), [DV5](#dv5).


## HN2

[Prefix comparison](proof-audit/d13.md?plain=1#L9-L12) · p. 57

Uses [HN1](#hn1), [LL7](#ll7), [CY3](#cy3), [DSX4](#dsx4).

- [range13.py](proof-audit/range13.py) · [log](proof-audit/logs/range13.json)

## TL1

[Intermediate layers](proof-audit/third14.md?plain=1#L3-L6) · p. 57

Uses [DV1](#dv1).


## TL2

[Layer exclusion](proof-audit/third14.md?plain=1#L7-L10) · p. 57

Uses [TL1](#tl1), [LL2](#ll2), [TT3](#tt3).


## TL3

[Three ridges](proof-audit/third14.md?plain=1#L11-L14) · p. 57

Uses [TL2](#tl2), [G2](#g2).


## TH2

[Signed crossing](proof-audit/d136.md?plain=1#L7-L11) · p. 57

Uses [TH1](#th1), [ES3](#es3), [Sign](#sign).


## TH3

[Three-ridge norm](proof-audit/d136.md?plain=1#L12-L15) · p. 57

Uses [TH2](#th2), [LL2](#ll2).


## TH4

[Three-ridge trace](proof-audit/d136.md?plain=1#L16-L19) · p. 57

Uses [TH3](#th3).


## TH5

[Two pairs](proof-audit/d136.md?plain=1#L20-L23) · p. 57

Uses [TH3](#th3), [ES5](#es5), [DT2](#dt2).


## TH6

[Schur complement](proof-audit/d136.md?plain=1#L24-L31) · p. 58

Uses [TH4](#th4), [TH5](#th5), [TH2](#th2), [LK3](#lk3).

- [range136.py](proof-audit/range136.py) · [log](proof-audit/logs/range136.json)

## TL4

[Infinite third-prefix tail](proof-audit/third14.md?plain=1#L15-L18) · p. 58

Uses [TL3](#tl3), [TH2](#th2), [TH3](#th3), [TH4](#th4), [TH6](#th6).


## TL5

[Finite third prefixes](proof-audit/third14.md?plain=1#L19-L21) · p. 58

Uses [TL4](#tl4), [DSX3](#dsx3), [LK3](#lk3).

- [third14.py](proof-audit/third14.py) · [log](proof-audit/logs/third14.json)

## HN3

[High-rank check](proof-audit/d13.md?plain=1#L13-L16) · p. 58

Uses [HN2](#hn2), [TWL2](#twl2), [TL5](#tl5), [ES6](#es6), [DF5](#df5).

- [range13.py](proof-audit/range13.py) · [log](proof-audit/logs/range13.json)

## TH7

[Rank six in dimension thirteen](proof-audit/d136.md?plain=1#L32-L36) · p. 58

Uses [TH6](#th6), [DT3](#dt3), [CY3](#cy3).

- [range136.py](proof-audit/range136.py) · [log](proof-audit/logs/range136.json)

## D13

[Dimension thirteen](proof-audit/d13.md?plain=1#L17-L19) · p. 58

Uses [D12](#d12), [HN3](#hn3), [TH7](#th7), [TSX4](#tsx4), [Dmin](#dmin).


## SX6

[After six cliques](proof-audit/six.md?plain=1#L29-L34) · p. 59

Uses [SX2](#sx2), [SX5](#sx5), [H8](#h8), [LT5](#lt5), [DO1](#do1), [D13](#d13), [K5](#k5).

- [six.py](proof-audit/six.py) · [log](proof-audit/logs/six.json)

## SX7

[First-loss forest](proof-audit/six.md?plain=1#L35-L38) · p. 59

Uses [DO1](#do1), [SX5](#sx5).


## SX8

[Two addition orders](proof-audit/six.md?plain=1#L39-L44) · p. 59

Uses [SX7](#sx7), [DO2](#do2).


## MC1

[Multiple cuts](proof-audit/d146.md?plain=1#L3-L6) · p. 59

Uses [DV1](#dv1).


## FT1

[Two-dimensional induction](proof-audit/d146.md?plain=1#L7-L12) · p. 59

Uses [D13](#d13), [OM6](#om6), [DF3](#df3), [CI5](#ci5), [LL2](#ll2), [LL3](#ll3), [DV4](#dv4), [DV2](#dv2), [DV3](#dv3), [MC1](#mc1).

- [range146.py](proof-audit/range146.py) · [log](proof-audit/logs/range146.json)

## FT2

[Three candidates](proof-audit/d146.md?plain=1#L13-L18) · p. 59

Uses [FT1](#ft1), [DN1](#dn1).


## FT3

[Two leading terms](proof-audit/d146.md?plain=1#L19-L22) · p. 59

Uses [FT2](#ft2), [DSX3](#dsx3), [DT1](#dt1).

- [range146.py](proof-audit/range146.py) · [log](proof-audit/logs/range146.json)

## FT4

[Four and five cliques](proof-audit/d146.md?plain=1#L23-L26) · p. 59

Uses [FT2](#ft2), [MC1](#mc1).


## FT5

[Third prefixes](proof-audit/d146.md?plain=1#L27-L32) · p. 59

Uses [FT3](#ft3), [FT4](#ft4), [TL4](#tl4), [TH6](#th6), [LK3](#lk3).

- [range146.py](proof-audit/range146.py) · [log](proof-audit/logs/range146.json)

## FT6

[Dimensions fourteen and fifteen](proof-audit/d146.md?plain=1#L33-L37) · p. 59

Uses [FT5](#ft5), [DT3](#dt3), [CY3](#cy3), [DF5](#df5), [K5](#k5).

- [range146.py](proof-audit/range146.py) · [log](proof-audit/logs/range146.json)

## K6

[Rank six](proof-audit/six.md?plain=1#L45-L47) · p. 59

Uses [SX6](#sx6), [SX8](#sx8), [FT6](#ft6), [CI5](#ci5).

- [six.py](proof-audit/six.py) · [log](proof-audit/logs/six.json)

## SV1

[Rank-seven size bound](proof-audit/seven.md?plain=1#L3-L6) · p. 60

Uses [K6](#k6), [D13](#d13), [CI5](#ci5), [H8](#h8), [SX2](#sx2), [DO1](#do1).

- [seven.py](proof-audit/seven.py) · [log](proof-audit/logs/seven.json)

## SV2

[Positive triangles](proof-audit/seven.md?plain=1#L7-L10) · p. 60

Uses [SX8](#sx8).


## SV3

[Dimensions 21 through 157](proof-audit/seven.md?plain=1#L11-L14) · p. 60

Uses [SV1](#sv1), [SV2](#sv2), [SX4](#sx4), [SX5](#sx5).

- [seven.py](proof-audit/seven.py) · [log](proof-audit/logs/seven.json)

## SV4

[Corrected old prefix](proof-audit/seven.md?plain=1#L15-L22) · p. 60

Uses [UN3](#un3), [H6](#h6), [SX3](#sx3).


## SV5

[Ridge components](proof-audit/seven.md?plain=1#L23-L28) · p. 60

Uses [SX5](#sx5), [LT5](#lt5), [DO1](#do1).


## SV6

[Reselecting a batch](proof-audit/seven.md?plain=1#L29-L32) · p. 60

Uses [SV5](#sv5), [JM3](#jm3).

- [sevenlow.py](proof-audit/sevenlow.py) · [log](proof-audit/logs/sevenlow.json)

## SV7

[Initial component](proof-audit/seven.md?plain=1#L33-L36) · p. 60

Uses [SV2](#sv2), [SV6](#sv6), [SX7](#sx7).


## K7

[Rank seven](proof-audit/seven.md?plain=1#L37-L41) · p. 60

Uses [SV3](#sv3), [SV4](#sv4), [SV7](#sv7).

- [sevenfast.py](proof-audit/sevenfast.py) · [log](proof-audit/logs/sevenfast.json)
- [sevenlow.py](proof-audit/sevenlow.py) · [log](proof-audit/logs/sevenlow.json)

## EIL1

[Two layers](proof-audit/eight.md?plain=1#L33-L38) · p. 60

Uses [K7](#k7), [TSX1](#tsx1), [FT2](#ft2), [LT5](#lt5), [DSX2](#dsx2), [DV4](#dv4).

- [range148.py](proof-audit/range148.py) · [log](proof-audit/logs/range148.json)

## EIL2

[Four ridges](proof-audit/eight.md?plain=1#L39-L44) · p. 60

Uses [EIL1](#eil1), [FT4](#ft4), [FT3](#ft3), [TT4](#tt4), [TH2](#th2), [TL4](#tl4).


## EIL3

[Angle grid](proof-audit/eight.md?plain=1#L45-L48) · p. 60

Uses [EIL2](#eil2), [DT3](#dt3), [CY3](#cy3), [DF5](#df5).


## EIT1

[Cubic maximum](proof-audit/eight.md?plain=1#L3-L10) · p. 61

Uses [K7](#k7), [SV3](#sv3), [SV7](#sv7).

- [eight.py](proof-audit/eight.py) · [log](proof-audit/logs/eight.json)

## EIT2

[Initial contacts](proof-audit/eight.md?plain=1#L11-L16) · p. 61

Uses [SV7](#sv7).


## EIT3

[Separated ridges](proof-audit/eight.md?plain=1#L17-L20) · p. 61

Uses [EIT2](#eit2), [SX3](#sx3).


## EIT4

[Row interpolation](proof-audit/eight.md?plain=1#L21-L26) · p. 61

Uses [CI1](#ci1), [JM3](#jm3).


## EIT5

[Rank eight above dimension fourteen](proof-audit/eight.md?plain=1#L27-L32) · p. 61

Uses [EIT1](#eit1), [EIT3](#eit3), [EIT4](#eit4), [SV4](#sv4).

- [eight.py](proof-audit/eight.py) · [log](proof-audit/logs/eight.json)

## K8

[Rank eight](proof-audit/eight.md?plain=1#L49-L51) · p. 61

Uses [EIL3](#eil3), [EIT5](#eit5), [D13](#d13).

- [range148.py](proof-audit/range148.py) · [log](proof-audit/logs/range148.json)

## FN1

[Twelve-point budget](proof-audit/d14.md?plain=1#L3-L8) · p. 61

Uses [K8](#k8), [D13](#d13), [EIL1](#eil1), [FT1](#ft1).

- [range14.py](proof-audit/range14.py) · [log](proof-audit/logs/range14.json)

## FN2

[Upper ranks in dimension fourteen](proof-audit/d14.md?plain=1#L9-L14) · p. 61

Uses [FN1](#fn1), [HN1](#hn1), [HN2](#hn2), [DF5](#df5).

- [range14.py](proof-audit/range14.py) · [log](proof-audit/logs/range14.json)

## FN3

[Lower candidates](proof-audit/d14.md?plain=1#L15-L20) · p. 61

Uses [FN1](#fn1), [FT1](#ft1), [MC1](#mc1), [EIL1](#eil1).

- [range14b.py](proof-audit/range14b.py) · [log](proof-audit/logs/range14b.json)

## FN4

[Four ridges](proof-audit/d14.md?plain=1#L21-L24) · p. 62

Uses [FN3](#fn3), [FT4](#ft4).


## FN5

[Third prefix](proof-audit/d14.md?plain=1#L25-L28) · p. 62

Uses [FN4](#fn4), [TL5](#tl5).


## FN6

[Lower ranks in dimension fourteen](proof-audit/d14.md?plain=1#L29-L32) · p. 62

Uses [FN5](#fn5), [FN2](#fn2), [TWL2](#twl2), [EIL3](#eil3).

- [range14b.py](proof-audit/range14b.py) · [log](proof-audit/logs/range14b.json)

## D14

[Dimension fourteen](proof-audit/d14.md?plain=1#L33-L35) · p. 62

Uses [Dmin](#dmin), [K8](#k8), [D13](#d13), [FN2](#fn2), [FN6](#fn6).


## FVN1

[Ten-layer weights](proof-audit/d15.md?plain=1#L13-L16) · p. 62

Uses [D14](#d14), [FN3](#fn3), [FSZ2](#fsz2).


## FVN2

[Four and five ridges](proof-audit/d15.md?plain=1#L17-L20) · p. 62

Uses [FVN1](#fvn1), [FN4](#fn4).


## FVN3

[Large third prefix](proof-audit/d15.md?plain=1#L21-L24) · p. 62

Uses [FVN2](#fvn2), [FN5](#fn5).


## FVN6

[Fourth prefix](proof-audit/d15.md?plain=1#L35-L38) · p. 62

Uses [FVN2](#fvn2), [TH6](#th6), [FVN3](#fvn3).


## FVN4

[Second outer ridge](proof-audit/d15.md?plain=1#L25-L30) · p. 62

Uses [FVN2](#fvn2), [FN2](#fn2), [FT3](#ft3).


## FVN5

[Twenty rows](proof-audit/d15.md?plain=1#L31-L34) · p. 62

Uses [FVN4](#fvn4), [EIL2](#eil2).

- [b15.py](proof-audit/b15.py) · [log](proof-audit/logs/b15.json)

## FVN7

[Lower ranks in dimension fifteen](proof-audit/d15.md?plain=1#L39-L44) · p. 62

Uses [FVN6](#fvn6), [FVN5](#fvn5), [EIL3](#eil3), [TWL2](#twl2).

- [range15b.py](proof-audit/range15b.py) · [log](proof-audit/logs/range15b.json)

## FVN8

[Higher ranks in dimension fifteen](proof-audit/d15.md?plain=1#L45-L48) · p. 62

Uses [FVN3](#fvn3), [FVN4](#fvn4), [FN6](#fn6).

- [range15.py](proof-audit/range15.py) · [log](proof-audit/logs/range15.json)

## D15

[Dimension fifteen](proof-audit/d15.md?plain=1#L49-L51) · p. 63

Uses [FVN7](#fvn7), [FVN8](#fvn8), [D14](#d14), [K8](#k8), [Dmin](#dmin).


## JE1

[Projection loss on deletion](proof-audit/jex.md?plain=1#L5-L8) · p. 63

Uses [G3](#g3).


## JE2

[One-face exchange](proof-audit/jex.md?plain=1#L9-L18) · p. 63

Uses [JE1](#je1), [Sign](#sign).


## JE3

[Weighted losses](proof-audit/jex.md?plain=1#L19-L24) · p. 63

Uses [DO1](#do1), [JE2](#je2).


## JE4

[Joint projection](proof-audit/jex.md?plain=1#L25-L35) · p. 63

Uses [SV4](#sv4), [G1](#g1).


## JE5

[Necessary inequalities](proof-audit/jex.md?plain=1#L36-L44) · p. 63

Uses [JE3](#je3), [JE4](#je4).


## JE6

[Endpoint calculation](proof-audit/jex.md?plain=1#L45-L48) · p. 63

Uses [SX2](#sx2).

- [jex.py](proof-audit/jex.py) · [log](proof-audit/logs/jex.json)

## JE7

[Dimension table through rank 74](proof-audit/jex.md?plain=1#L49-L52) · p. 63

Uses [JE5](#je5), [JE6](#je6).

- [jex.py](proof-audit/jex.py) · [log](proof-audit/logs/jex.json)

## NX1

[Rank-nine entry](proof-audit/nine.md?plain=1#L3-L6) · p. 63

Uses [D15](#d15), [JE7](#je7), [K8](#k8), [H8](#h8), [CI5](#ci5), [SX2](#sx2), [SV5](#sv5).

- [entry9.py](proof-audit/entry9.py) · [log](proof-audit/logs/entry9.json)

## NX4

[Degree threshold](proof-audit/nine.md?plain=1#L19-L26) · p. 63

Uses [NX3](#nx3), [FSZ2](#fsz2), [NX1](#nx1).

- [zero9.py](proof-audit/zero9.py) · [log](proof-audit/logs/zero9.json)

## NX2

[Dimensions 21 through 84](proof-audit/nine.md?plain=1#L7-L12) · p. 63

Uses [NX1](#nx1), [EIT5](#eit5), [FSZ2](#fsz2).

- [ninehigh.py](proof-audit/ninehigh.py) · [log](proof-audit/logs/ninehigh.json)

## NX7

[Distance and increments](proof-audit/nine.md?plain=1#L37-L42) · p. 64

Uses [NX6](#nx6), [SV5](#sv5), [MC1](#mc1).


## NX8

[Initial components](proof-audit/nine.md?plain=1#L43-L46) · p. 64

Uses [NX7](#nx7), [EIT3](#eit3), [SV6](#sv6).


## JE8

[High ranks](proof-audit/jex.md?plain=1#L53-L61) · p. 64

Uses [JE7](#je7).


## K9

[Rank nine](proof-audit/nine.md?plain=1#L47-L49) · p. 64

Uses [NX2](#nx2), [NX4](#nx4), [NX8](#nx8), [JE8](#je8).

- [ninelow.py](proof-audit/ninelow.py) · [log](proof-audit/logs/ninelow.json)
- [proj9.py](proof-audit/proj9.py) · [log](proof-audit/logs/proj9.json)

## TK1

[Fourth moment by rows](proof-audit/ten.md?plain=1#L25-L30) · p. 64

Uses [SC4](#sc4), [NX4](#nx4), [K9](#k9).


## TK2

[Large components](proof-audit/ten.md?plain=1#L31-L34) · p. 64

Uses [TK1](#tk1), [NX7](#nx7).


## TK3

[Merging groups](proof-audit/ten.md?plain=1#L35-L38) · p. 64

Uses [TK2](#tk2).


## K10

[Rank ten](proof-audit/ten.md?plain=1#L39-L41) · p. 64

Uses [TK3](#tk3), [NX8](#nx8), [NX2](#nx2).

- [ten.py](proof-audit/ten.py) · [log](proof-audit/logs/ten.json)

## SH1

[Nested cuts](proof-audit/high16.md?plain=1#L3-L10) · p. 64

Uses [DV1](#dv1).


## SH2

[Three candidates](proof-audit/high16.md?plain=1#L11-L16) · p. 64

Uses [SH1](#sh1), [FVN1](#fvn1), [D15](#d15).


## SH3

[Four ridges](proof-audit/high16.md?plain=1#L17-L22) · p. 64

Uses [SH2](#sh2), [FVN3](#fvn3), [MC1](#mc1).


## SH4

[Higher ranks in dimension sixteen](proof-audit/high16.md?plain=1#L23-L25) · p. 64

Uses [SH3](#sh3), [FVN8](#fvn8).

- [range16.py](proof-audit/range16.py) · [log](proof-audit/logs/range16.json)

## LR1

[Lower-rank selection](proof-audit/lowR.md?plain=1#L3-L6) · p. 65

Uses [SH2](#sh2), [FN3](#fn3).

- [proj16.py](proof-audit/proj16.py) · [log](proof-audit/logs/proj16.json)

## LR2

[Four and five ridges](proof-audit/lowR.md?plain=1#L7-L12) · p. 65

Uses [LR1](#lr1), [MC1](#mc1), [LT5](#lt5).


## LR3

[Complementary prefixes](proof-audit/lowR.md?plain=1#L13-L18) · p. 65

Uses [K9](#k9), [JE4](#je4), [LK3](#lk3), [UN3](#un3).


## LR4

[Projection endpoints](proof-audit/lowR.md?plain=1#L19-L24) · p. 65

Uses [LR2](#lr2), [LR3](#lr3).

- [proj16.py](proof-audit/proj16.py) · [log](proof-audit/logs/proj16.json)

## LR5

[Large remainders](proof-audit/lowR.md?plain=1#L25-L28) · p. 65

Uses [LR4](#lr4).


## LR6

[Exterior cases](proof-audit/lowR.md?plain=1#L29-L32) · p. 65

Uses [LR5](#lr5), [DSX3](#dsx3).

- [proj16.py](proof-audit/proj16.py) · [log](proof-audit/logs/proj16.json)

## LR7

[Lower ranks in dimension sixteen](proof-audit/lowR.md?plain=1#L33-L38) · p. 65

Uses [LR6](#lr6), [FVN7](#fvn7), [HN1](#hn1).

- [lowR.py](proof-audit/lowR.py) · [log](proof-audit/logs/lowR.json)

## D16

[Dimension sixteen](proof-audit/lowR.md?plain=1#L39-L41) · p. 65

Uses [D15](#d15), [K9](#k9), [Dmin](#dmin), [SH4](#sh4), [LR7](#lr7).


## CA1

[Smaller side](proof-audit/chain.md?plain=1#L5-L10) · p. 65

Uses [SC1](#sc1).


## CA2

[Finite ranks](proof-audit/chain.md?plain=1#L11-L16) · p. 65

Uses [CA1](#ca1).

- [compcut.py](proof-audit/compcut.py) · [log](proof-audit/logs/compcut.json)

## CA3

[Small trace](proof-audit/chain.md?plain=1#L17-L24) · p. 65

Uses [SC1](#sc1).


## CA4

[All-rank cuts](proof-audit/chain.md?plain=1#L25-L28) · p. 66

Uses [CA2](#ca2), [CA3](#ca3).

- [compcut.py](proof-audit/compcut.py) · [log](proof-audit/logs/compcut.json)

## CA5

[Continuous improvement](proof-audit/chain.md?plain=1#L29-L35) · p. 66

Uses [CA4](#ca4), [SC2](#sc2), [SH1](#sh1).


## NN1

[Layers in dimensions 17 through 20](proof-audit/d17.md?plain=1#L3-L8) · p. 66

Uses [D16](#d16), [CA5](#ca5), [LR1](#lr1).

- [chain.py](proof-audit/chain.py) · [log](proof-audit/logs/chain.json)

## NN2

[Stronger ridge bounds](proof-audit/d17.md?plain=1#L9-L14) · p. 66

Uses [NN1](#nn1), [CA4](#ca4), [LR2](#lr2).

- [chain.py](proof-audit/chain.py) · [log](proof-audit/logs/chain.json)

## NN3

[Spectral comparisons](proof-audit/d17.md?plain=1#L15-L21) · p. 66

Uses [NN2](#nn2), [LR6](#lr6).

- [proj16.py](proof-audit/proj16.py) · [log](proof-audit/logs/proj16.json)

## NN4

[Ranks eleven and twelve](proof-audit/d17.md?plain=1#L22-L25) · p. 66

Uses [NN3](#nn3), [LR7](#lr7).

- [lowR.py](proof-audit/lowR.py) · [log](proof-audit/logs/lowR.json)

## NN5

[Higher-rank choice](proof-audit/d17.md?plain=1#L26-L29) · p. 66

Uses [NN1](#nn1), [SH2](#sh2).

- [range17.py](proof-audit/range17.py) · [log](proof-audit/logs/range17.json)

## NN6

[Five supplemental rows](proof-audit/d17.md?plain=1#L30-L39) · p. 66

Uses [NN5](#nn5), [NN3](#nn3), [SH3](#sh3).

- [proj17.py](proof-audit/proj17.py) · [log](proof-audit/logs/proj17.json)

## NN7

[Ranks thirteen through twenty-three](proof-audit/d17.md?plain=1#L40-L43) · p. 66

Uses [NN6](#nn6), [SH4](#sh4).

- [range17.py](proof-audit/range17.py) · [log](proof-audit/logs/range17.json)

## D17

[Dimension seventeen](proof-audit/d17.md?plain=1#L44-L46) · p. 66

Uses [K10](#k10), [D16](#d16), [NN4](#nn4), [NN7](#nn7), [Dmin](#dmin).


## RXI1

[Second-degree cap](proof-audit/eleven.md?plain=1#L3-L8) · p. 66

Uses [D17](#d17), [NN1](#nn1), [CA5](#ca5), [LR3](#lr3), [CY3](#cy3), [DF5](#df5), [FSZ2](#fsz2).

- [small11.py](proof-audit/small11.py) · [log](proof-audit/logs/small11.json)

## MS4

[Density pairs](proof-audit/multi.md?plain=1#L23-L26) · p. 66

Uses [SC3](#sc3), [LL2](#ll2).


## MS1

[Simultaneous exchange](proof-audit/multi.md?plain=1#L3-L12) · p. 67

Uses [JE2](#je2).


## MS2

[Five faces through dimension 54](proof-audit/multi.md?plain=1#L13-L18) · p. 67

Uses [MS1](#ms1), [JE1](#je1).


## MS3

[Layer tables](proof-audit/multi.md?plain=1#L19-L22) · p. 67

Uses [MS2](#ms2), [SC4](#sc4).

- [tables.py](proof-audit/tables.py) · [log](proof-audit/logs/tables.json)

## MS5

[Endpoint cliques](proof-audit/multi.md?plain=1#L27-L29) · p. 67

Uses [MS4](#ms4), [MS3](#ms3).

- [contacts.py](proof-audit/contacts.py) · [log](proof-audit/logs/contacts.json)

## RXI2

[Rank-eleven components](proof-audit/eleven.md?plain=1#L9-L12) · p. 67

Uses [TK2](#tk2), [MS5](#ms5).


## RXI3

[Active signs](proof-audit/eleven.md?plain=1#L13-L16) · p. 67

Uses [RXI2](#rxi2), [TK3](#tk3).


## RXI4

[Upper rank-eleven ranges](proof-audit/eleven.md?plain=1#L17-L22) · p. 67

Uses [EIT1](#eit1), [NX8](#nx8), [RXI2](#rxi2).


## RXI5

[Initial fourth trace](proof-audit/eleven.md?plain=1#L23-L30) · p. 67

Uses [D17](#d17), [K10](#k10), [JE7](#je7), [CI5](#ci5), [H8](#h8), [SX2](#sx2), [FSZ1](#fsz1), [FSZ2](#fsz2), [TK1](#tk1).

- [eleven.py](proof-audit/eleven.py) · [log](proof-audit/logs/eleven.json)

## K11

[Rank eleven](proof-audit/eleven.md?plain=1#L31-L33) · p. 67

Uses [RXI1](#rxi1), [RXI3](#rxi3), [RXI4](#rxi4), [RXI5](#rxi5), [K10](#k10).

- [eleven.py](proof-audit/eleven.py) · [log](proof-audit/logs/eleven.json)

## MP1

[Mutual containment](proof-audit/d18.md?plain=1#L3-L8) · p. 67

Uses [G3](#g3), [LL2](#ll2), [Sign](#sign).


## MP2

[Multiple vertices](proof-audit/d18.md?plain=1#L9-L15) · p. 67

Uses [MP1](#mp1), [LL4](#ll4), [LL5](#ll5), [TWL2](#twl2).

- [many.py](proof-audit/many.py) · [log](proof-audit/logs/many.json)

## R18A

[Low ranks](proof-audit/d18.md?plain=1#L16-L19) · p. 68

Uses [MP2](#mp2), [NN1](#nn1), [D17](#d17).

- [proj18.py](proof-audit/proj18.py) · [log](proof-audit/logs/proj18.json)

## R18B

[Four and five ridges](proof-audit/d18.md?plain=1#L20-L25) · p. 68

Uses [R18A](#r18a), [CA4](#ca4), [CA5](#ca5), [LL2](#ll2).


## R18C

[Outer projections](proof-audit/d18.md?plain=1#L26-L31) · p. 68

Uses [R18B](#r18b), [NN3](#nn3), [LR4](#lr4), [DSX3](#dsx3).

- [proj18.py](proof-audit/proj18.py) · [log](proof-audit/logs/proj18.json)

## R18D

[Low-rank ranges](proof-audit/d18.md?plain=1#L32-L35) · p. 68

Uses [R18C](#r18c), [NN4](#nn4).

- [low18.py](proof-audit/low18.py) · [log](proof-audit/logs/low18.json)

## R18E

[First layer](proof-audit/d18.md?plain=1#L36-L41) · p. 68

Uses [D17](#d17), [NN5](#nn5), [MP2](#mp2), [CA5](#ca5), [SH2](#sh2), [FSZ2](#fsz2).


## R18F

[Higher-rank projections](proof-audit/d18.md?plain=1#L42-L45) · p. 68

Uses [R18E](#r18e), [R18C](#r18c).

- [proj18h.py](proof-audit/proj18h.py) · [log](proof-audit/logs/proj18h.json)

## R18G

[Higher-rank ranges](proof-audit/d18.md?plain=1#L46-L49) · p. 68

Uses [R18F](#r18f), [NN7](#nn7), [CY3](#cy3), [DF5](#df5).

- [group90.py](proof-audit/group90.py) · [log](proof-audit/logs/group90.json)

## D18

[Dimension eighteen](proof-audit/d18.md?plain=1#L50-L52) · p. 68

Uses [D17](#d17), [K11](#k11), [Dmin](#dmin), [R18D](#r18d), [R18G](#r18g).


## R19A

[Mixed skipped points](proof-audit/d20.md?plain=1#L3-L13) · p. 68

Uses [MP2](#mp2), [NN1](#nn1).

- [proj19.py](proof-audit/proj19.py) · [log](proof-audit/logs/proj19.json)

## R19B

[Endpoint cuts](proof-audit/d20.md?plain=1#L14-L19) · p. 68

Uses [CA5](#ca5), [LL2](#ll2).


## R19C

[Several ridges](proof-audit/d20.md?plain=1#L20-L23) · p. 68

Uses [R19A](#r19a), [R19B](#r19b), [R18B](#r18b).


## R19D

[Lower projections](proof-audit/d20.md?plain=1#L24-L30) · p. 68

Uses [R19C](#r19c), [R18C](#r18c).

- [proj19.py](proof-audit/proj19.py) · [log](proof-audit/logs/proj19.json)

## R19E

[Lower ranges](proof-audit/d20.md?plain=1#L31-L34) · p. 69

Uses [R19D](#r19d), [R18D](#r18d).

- [low19.py](proof-audit/low19.py) · [log](proof-audit/logs/low19.json)

## R20A

[High-rank choices](proof-audit/d20.md?plain=1#L35-L38) · p. 69

Uses [R18E](#r18e), [MP2](#mp2).


## R20B

[Multiple ridges](proof-audit/d20.md?plain=1#L39-L42) · p. 69

Uses [R20A](#r20a), [R18B](#r18b).


## R20C

[Higher projections](proof-audit/d20.md?plain=1#L43-L50) · p. 69

Uses [R20B](#r20b), [R19D](#r19d).

- [proj20.py](proof-audit/proj20.py) · [log](proof-audit/logs/proj20.json)

## R20D

[Higher ranges](proof-audit/d20.md?plain=1#L51-L56) · p. 69

Uses [R20C](#r20c), [R18G](#r18g), [TWL2](#twl2).

- [group112.py](proof-audit/group112.py) · [log](proof-audit/logs/group112.json)

## D19

[Dimension nineteen](proof-audit/d20.md?plain=1#L57-L60) · p. 69

Uses [D18](#d18), [Dmin](#dmin), [K11](#k11), [R19E](#r19e), [R20D](#r20d).


## D20

[Dimension twenty](proof-audit/d20.md?plain=1#L61-L63) · p. 69

Uses [D19](#d19), [Dmin](#dmin), [K11](#k11), [R19E](#r19e), [R20D](#r20d).


## V12B

[Two large ridges](proof-audit/twelve.md?plain=1#L17-L25) · p. 69

Uses [R19B](#r19b), [MS4](#ms4), [CA5](#ca5), [SX2](#sx2).


## V12C

[Intersection count](proof-audit/twelve.md?plain=1#L26-L31) · p. 69

Uses [V12B](#v12b), [NN5](#nn5), [MS3](#ms3), [LL2](#ll2).

- [link12.py](proof-audit/link12.py) · [log](proof-audit/logs/link12.json)

## V12A

[Variable angle](proof-audit/twelve.md?plain=1#L3-L16) · p. 69

Uses [CY3](#cy3).


## V12D

[Constrained profiles](proof-audit/twelve.md?plain=1#L32-L35) · p. 69

Uses [V12C](#v12c), [V12A](#v12a), [RXI1](#rxi1), [LR3](#lr3), [NN1](#nn1).

- [link12.py](proof-audit/link12.py) · [log](proof-audit/logs/link12.json)

## V12K

[Link angles](proof-audit/twelve.md?plain=1#L71-L74) · p. 69

Uses [V12D](#v12d).

- [link12.py](proof-audit/link12.py) · [log](proof-audit/logs/link12.json)

## V12J

[Component tree](proof-audit/twelve.md?plain=1#L67-L70) · p. 70

Uses [MS5](#ms5), [MC1](#mc1), [RXI2](#rxi2).


## V12E

[Fourth moment](proof-audit/twelve.md?plain=1#L36-L42) · p. 70

Uses [CI4](#ci4), [NX4](#nx4).


## V12F

[Leading cliques](proof-audit/twelve.md?plain=1#L43-L48) · p. 70

Uses [V12E](#v12e), [MP1](#mp1), [UN3](#un3), [RXI5](#rxi5).


## V12G

[Projection split](proof-audit/twelve.md?plain=1#L49-L56) · p. 70

Uses [JE1](#je1), [JE3](#je3), [JE5](#je5).

- [mass12.py](proof-audit/mass12.py) · [log](proof-audit/logs/mass12.json)

## V12H

[Unbounded first clique](proof-audit/twelve.md?plain=1#L57-L62) · p. 70

Uses [V12G](#v12g), [V12E](#v12e), [MP1](#mp1).


## V12I

[Projection mass](proof-audit/twelve.md?plain=1#L63-L66) · p. 70

Uses [V12H](#v12h), [SX2](#sx2).

- [mass12.py](proof-audit/mass12.py) · [log](proof-audit/logs/mass12.json)

## V12L

[Low and high ranges](proof-audit/twelve.md?plain=1#L75-L82) · p. 70

Uses [V12K](#v12k), [V12J](#v12j), [V12F](#v12f), [V12I](#v12i), [RXI3](#rxi3), [RXI4](#rxi4), [K11](#k11), [H8](#h8), [SX2](#sx2).

- [twelveA.py](proof-audit/twelveA.py) · [log](proof-audit/logs/twelveA.json)

## V12M

[Intermediate range](proof-audit/twelve.md?plain=1#L83-L86) · p. 70

Uses [V12L](#v12l).

- [twelveC.py](proof-audit/twelveC.py) · [log](proof-audit/logs/twelveC.json)

## K12

[Rank twelve](proof-audit/twelve.md?plain=1#L87-L89) · p. 70

Uses [V12M](#v12m), [D20](#d20), [K11](#k11), [JE7](#je7).


## R21A

[Seven ridges](proof-audit/d23.md?plain=1#L5-L12) · p. 70

Uses [R20A](#r20a), [R20B](#r20b), [MP1](#mp1), [MP2](#mp2).


## R21B

[Projection table](proof-audit/d23.md?plain=1#L13-L16) · p. 70

Uses [R21A](#r21a), [R20C](#r20c).

- [proj21.py](proof-audit/proj21.py) · [log](proof-audit/logs/proj21.json)

## R21C

[Upper range](proof-audit/d23.md?plain=1#L57-L60) · p. 70

Uses [R21B](#r21b), [R20D](#r20d), [V12A](#v12a).

- [high21.py](proof-audit/high21.py) · [log](proof-audit/logs/high21.json)

## D21

[Dimension twenty-one](proof-audit/d23.md?plain=1#L69-L72) · p. 71

Uses [D20](#d20), [K12](#k12), [Dmin](#dmin), [R21C](#r21c).


## R22A

[Six ridges](proof-audit/d23.md?plain=1#L17-L22) · p. 71

Uses [R21A](#r21a), [MP1](#mp1), [MP2](#mp2).


## R22B

[Two exterior branches](proof-audit/d23.md?plain=1#L23-L30) · p. 71

Uses [R22A](#r22a), [R21B](#r21b), [MP1](#mp1).

- [proj22.py](proof-audit/proj22.py) · [log](proof-audit/logs/proj22.json)

## R22C

[Upper range](proof-audit/d23.md?plain=1#L61-L64) · p. 71

Uses [R22B](#r22b), [R21C](#r21c).

- [high22.py](proof-audit/high22.py) · [log](proof-audit/logs/high22.json)

## D22

[Dimension twenty-two](proof-audit/d23.md?plain=1#L73-L76) · p. 71

Uses [D21](#d21), [K12](#k12), [Dmin](#dmin), [R22C](#r22c).


## R23A

[Successive compression](proof-audit/d23.md?plain=1#L31-L38) · p. 71

Uses [R22A](#r22a), [MP1](#mp1).

- [high23.py](proof-audit/high23.py) · [log](proof-audit/logs/high23.json)

## R23B

[Three to six ridges](proof-audit/d23.md?plain=1#L39-L44) · p. 71

Uses [R23A](#r23a), [R19B](#r19b), [R22A](#r22a).


## R23C

[Exterior alternatives](proof-audit/d23.md?plain=1#L45-L56) · p. 71

Uses [R23B](#r23b), [R22B](#r22b), [DSX3](#dsx3), [SH2](#sh2).

- [proj23.py](proof-audit/proj23.py) · [log](proof-audit/logs/proj23.json)

## R23D

[Upper comparison](proof-audit/d23.md?plain=1#L65-L68) · p. 71

Uses [R23C](#r23c), [R22C](#r22c).

- [high23.py](proof-audit/high23.py) · [log](proof-audit/logs/high23.json)

## D23

[Dimension twenty-three](proof-audit/d23.md?plain=1#L77-L79) · p. 71

Uses [D22](#d22), [K12](#k12), [Dmin](#dmin), [R23D](#r23d).


## BA1

[Prefix breakpoints](proof-audit/big.md?plain=1#L3-L10) · p. 72

Uses [LL1](#ll1), [LL5](#ll5), [V12A](#v12a), [DF3](#df3), [MP2](#mp2).

- [band.py](proof-audit/band.py) · [log](proof-audit/logs/band.json)

## BA2

[Three points](proof-audit/big.md?plain=1#L11-L16) · p. 72

Uses [CI5](#ci5), [D20](#d20), [Dmin](#dmin), [NN5](#nn5), [R20A](#r20a), [SH2](#sh2), [MP1](#mp1), [LL1](#ll1), [BA1](#ba1).


## BA3

[First band](proof-audit/big.md?plain=1#L17-L20) · p. 72

Uses [BA1](#ba1), [BA2](#ba2), [LL1](#ll1).

- [band.py](proof-audit/band.py) · [log](proof-audit/logs/band.json)
- [omit.py](proof-audit/omit.py) · [log](proof-audit/logs/omit.json)

## BA6

[Successive interlacing](proof-audit/big.md?plain=1#L33-L40) · p. 72

Uses [UN3](#un3), [LR3](#lr3), [Inv2](#inv2).

- [large.py](proof-audit/large.py) · [log](proof-audit/logs/large.json)
- [sixty.py](proof-audit/sixty.py) · [log](proof-audit/logs/sixty.json)
- [tri.py](proof-audit/tri.py) · [log](proof-audit/logs/tri.json)

## BA4

[Candidate count](proof-audit/big.md?plain=1#L21-L26) · p. 72

Uses [CA4](#ca4), [LL2](#ll2), [CI5](#ci5), [G3](#g3).


## BA7

[Omission graph](proof-audit/big.md?plain=1#L41-L48) · p. 72

Uses [MP1](#mp1), [BA4](#ba4), [BA1](#ba1).


## BA9

[Second band](proof-audit/big.md?plain=1#L57-L60) · p. 72

Uses [BA3](#ba3), [BA6](#ba6), [BA7](#ba7).

- [large.py](proof-audit/large.py) · [log](proof-audit/logs/large.json)

## BA5

[High-degree cut](proof-audit/big.md?plain=1#L27-L32) · p. 72

Uses [G3](#g3), [LL2](#ll2), [BA4](#ba4).


## BA8

[Incidence count](proof-audit/big.md?plain=1#L49-L56) · p. 72

Uses [BA7](#ba7), [BA5](#ba5).


## BA10

[Third band](proof-audit/big.md?plain=1#L61-L64) · p. 72

Uses [BA9](#ba9), [BA8](#ba8).

- [tri.py](proof-audit/tri.py) · [log](proof-audit/logs/tri.json)

## BA11

[Middle bands](proof-audit/big.md?plain=1#L65-L68) · p. 72

Uses [BA3](#ba3), [BA6](#ba6), [BA8](#ba8), [BA9](#ba9).

- [sixty.py](proof-audit/sixty.py) · [log](proof-audit/logs/sixty.json)

## BA12

[Fourth band](proof-audit/big.md?plain=1#L69-L72) · p. 73

Uses [BA11](#ba11).

- [sixty.py](proof-audit/sixty.py) · [log](proof-audit/logs/sixty.json)

## UB1

[Multiplicities](proof-audit/upper.md?plain=1#L3-L12) · p. 73

Uses [G3](#g3), [JE3](#je3).


## UB2

[Covered trace](proof-audit/upper.md?plain=1#L13-L23) · p. 73

Uses [UB1](#ub1), [PC11](#pc11), [JE4](#je4).


## UB3

[Trace errors](proof-audit/upper.md?plain=1#L24-L29) · p. 73

Uses [UB2](#ub2), [PC4](#pc4).


## UB4

[Iteration](proof-audit/upper.md?plain=1#L30-L37) · p. 73

Uses [UB3](#ub3), [PC3](#pc3), [PC5](#pc5), [UN3](#un3).


## UB5

[Negative-clique vector](proof-audit/upper.md?plain=1#L38-L53) · p. 73

Uses [UB1](#ub1), [JE4](#je4), [Sign](#sign).


## UB6

[Exceptional projections](proof-audit/upper.md?plain=1#L54-L59) · p. 73

Uses [UB5](#ub5), [UB2](#ub2).


## UB7

[Total vertex loss](proof-audit/upper.md?plain=1#L60-L67) · p. 73

Uses [UB4](#ub4), [UB6](#ub6), [JE5](#je5).


## UB8

[Continuous rectangles](proof-audit/upper.md?plain=1#L68-L71) · p. 73

Uses [UB7](#ub7).

- [boxes.py](proof-audit/boxes.py) · [log](proof-audit/logs/boxes.json)

## UB9

[Discrete rectangles](proof-audit/upper.md?plain=1#L72-L75) · p. 73

Uses [UB7](#ub7), [JE7](#je7), [UB8](#ub8).

- [finite.py](proof-audit/finite.py) · [log](proof-audit/logs/finite.json)

## High

[Ranks at least fifty](proof-audit/upper.md?plain=1#L76-L79) · p. 73

Uses [G3](#g3), [P267](#p267), [Dmin](#dmin), [D23](#d23), [K12](#k12), [BA10](#ba10), [BA12](#ba12), [UB8](#ub8), [UB9](#ub9).


## FM7

[Five-thirds count](proof-audit/front.md?plain=1#L3-L6) · p. 74

Uses [BA8](#ba8).


## FM2

[Combining compressions](proof-audit/square.md?plain=1#L48-L51) · p. 74

Uses [BA7](#ba7), [BA8](#ba8).

- [multi44.py](proof-audit/multi44.py) · [log](proof-audit/logs/multi44.json)

## WN10

[Eight large ridges](proof-audit/window.md?plain=1#L59-L62) · p. 74

Uses [FM7](#fm7), [FM2](#fm2), [BA8](#ba8).


## FM4

[Exchanging adjacent ridges](proof-audit/square.md?plain=1#L58-L61) · p. 74

Uses [BA4](#ba4), [BA5](#ba5).


## FM5

[Signed crossings](proof-audit/square.md?plain=1#L62-L67) · p. 74

Uses [BA6](#ba6), [Sign](#sign).

- [signed42.py](proof-audit/signed42.py) · [log](proof-audit/logs/signed42.json)

## WN1

[Basic links for ranks 22 through 36](proof-audit/window.md?plain=1#L3-L10) · p. 74

Uses [High](#high), [BA3](#ba3), [FM2](#fm2), [FM4](#fm4), [FM5](#fm5), [BA8](#ba8), [BA6](#ba6).

- [low36.py](proof-audit/low36.py) · [log](proof-audit/logs/low36.json)

## WN2

[Simultaneous exchanges](proof-audit/window.md?plain=1#L11-L14) · p. 74

Uses [FM4](#fm4), [BA5](#ba5).


## AT2

[Residual inner products](proof-audit/front.md?plain=1#L31-L34) · p. 74

Uses [UB5](#ub5), [UB6](#ub6).


## TRQ3

[Centered projection](proof-audit/square.md?plain=1#L22-L27) · p. 74

Uses [UB2](#ub2).


## TRQ4

[Shared compression error](proof-audit/square.md?plain=1#L28-L35) · p. 74

Uses [TRQ3](#trq3), [UB3](#ub3), [UB4](#ub4).

- [square.py](proof-audit/square.py) · [log](proof-audit/logs/square.json)

## TRQ1

[Integral kernel](proof-audit/square.md?plain=1#L3-L15) · p. 74

Uses [PC2](#pc2).


## TRQ2

[Polynomial tail](proof-audit/square.md?plain=1#L16-L21) · p. 75

Uses [TRQ1](#trq1), [UB4](#ub4).

- [square.py](proof-audit/square.py) · [log](proof-audit/logs/square.json)

## AT1

[Exact trace](proof-audit/front.md?plain=1#L19-L30) · p. 75

Uses [TRQ4](#trq4), [TRQ2](#trq2).


## AT3

[Negative triangles](proof-audit/front.md?plain=1#L35-L42) · p. 75

Uses [AT1](#at1), [TRQ3](#trq3), [BA4](#ba4), [Sign](#sign).


## TRQ5

[First-loss weights](proof-audit/square.md?plain=1#L36-L41) · p. 75

Uses [UB6](#ub6), [UB7](#ub7), [JE3](#je3).


## AT4

[Largest initial component](proof-audit/front.md?plain=1#L43-L46) · p. 75

Uses [TRQ5](#trq5), [UB1](#ub1).


## TRQ6

[Integer thresholds](proof-audit/square.md?plain=1#L42-L47) · p. 75

Uses [TRQ2](#trq2), [TRQ4](#trq4), [TRQ5](#trq5), [UB9](#ub9).

- [square.py](proof-audit/square.py) · [log](proof-audit/logs/square.json)

## FM9

[Stronger two-clique cut](proof-audit/front.md?plain=1#L11-L14) · p. 75

Uses [BA5](#ba5).


## FM1

[Two-step lower bounds](proof-audit/upper.md?plain=1#L80-L82) · p. 75

Uses [High](#high), [BA8](#ba8), [BA6](#ba6).

- [forty.py](proof-audit/forty.py) · [log](proof-audit/logs/forty.json)

## BA13

[Final bands](proof-audit/big.md?plain=1#L73-L75) · p. 75

Uses [BA8](#ba8), [BA6](#ba6).

- [sixty.py](proof-audit/sixty.py) · [log](proof-audit/logs/sixty.json)

## FM3

[Ranks 44 through 49](proof-audit/square.md?plain=1#L52-L57) · p. 75

Uses [FM1](#fm1), [BA13](#ba13), [TRQ6](#trq6), [FM2](#fm2).

- [multi44.py](proof-audit/multi44.py) · [log](proof-audit/logs/multi44.json)

## FM6

[Ranks 42 and 43](proof-audit/square.md?plain=1#L68-L72) · p. 75

Uses [FM3](#fm3), [FM4](#fm4), [FM5](#fm5).

- [signed42.py](proof-audit/signed42.py) · [log](proof-audit/logs/signed42.json)

## FM8

[Ten link intervals](proof-audit/front.md?plain=1#L7-L10) · p. 75

Uses [FM6](#fm6), [FM7](#fm7).

- [ridge.py](proof-audit/ridge.py) · [log](proof-audit/logs/ridge.json)

## FM10

[Last links for ranks 39 through 41](proof-audit/front.md?plain=1#L15-L18) · p. 76

Uses [FM9](#fm9), [FM8](#fm8).

- [extra39.py](proof-audit/extra39.py) · [log](proof-audit/logs/extra39.json)

## AT5

[Ranks 40 and 41](proof-audit/front.md?plain=1#L47-L50) · p. 76

Uses [AT2](#at2), [AT3](#at3), [AT4](#at4), [TRQ6](#trq6), [FM10](#fm10).

- [average.py](proof-audit/average.py) · [log](proof-audit/logs/average.json)

## AT6

[Designated ridges](proof-audit/front.md?plain=1#L51-L56) · p. 76

Uses [AT5](#at5).


## AT7

[Rank 39](proof-audit/front.md?plain=1#L57-L60) · p. 76

Uses [AT6](#at6).

- [couple.py](proof-audit/couple.py) · [log](proof-audit/logs/couple.json)

## AT8

[Joint directions](proof-audit/front.md?plain=1#L61-L70) · p. 76

Uses [AT7](#at7), [JE1](#je1), [JE2](#je2).


## WN4

[Lost coordinates](proof-audit/window.md?plain=1#L21-L24) · p. 76

Uses [AT8](#at8), [AT6](#at6).


## WN5

[Unique neighbors](proof-audit/window.md?plain=1#L25-L30) · p. 76

Uses [AT1](#at1), [AT4](#at4), [AT6](#at6), [TRQ5](#trq5).


## AT9

[Rank 38](proof-audit/front.md?plain=1#L71-L73) · p. 76

Uses [AT8](#at8), [FM8](#fm8).

- [couple.py](proof-audit/couple.py) · [log](proof-audit/logs/couple.json)

## WN3

[Four intermediate ranks](proof-audit/window.md?plain=1#L15-L20) · p. 76

Uses [WN2](#wn2), [WN1](#wn1), [FM7](#fm7), [FM8](#fm8), [FM9](#fm9), [FM10](#fm10).

- [mixed.py](proof-audit/mixed.py) · [log](proof-audit/logs/mixed.json)

## WN6

[Ranks 27 through 37](proof-audit/window.md?plain=1#L31-L34) · p. 76

Uses [WN4](#wn4), [WN5](#wn5), [AT9](#at9), [WN3](#wn3).

- [near.py](proof-audit/near.py) · [log](proof-audit/logs/near.json)
- [nearB.py](proof-audit/nearB.py) · [log](proof-audit/logs/nearB.json)
- [nearC.py](proof-audit/nearC.py) · [log](proof-audit/logs/nearC.json)

## WN7

[Grouping projections](proof-audit/window.md?plain=1#L35-L40) · p. 76

Uses [BA5](#ba5), [UN3](#un3).


## WN8

[Two-point omissions](proof-audit/window.md?plain=1#L41-L46) · p. 76

Uses [XC1](#xc1), [G3](#g3).


## WN9

[Tangent angles](proof-audit/window.md?plain=1#L47-L58) · p. 77

Uses [BA1](#ba1), [LL4](#ll4), [G3](#g3).


## WN11

[Ranks 27 through 30](proof-audit/window.md?plain=1#L63-L66) · p. 77

Uses [WN1](#wn1), [WN2](#wn2), [WN6](#wn6), [WN7](#wn7), [WN8](#wn8), [WN9](#wn9), [WN10](#wn10), [FM8](#fm8).

- [split.py](proof-audit/split.py) · [log](proof-audit/logs/split.json)

## WN12

[Ranks 24 through 26](proof-audit/window.md?plain=1#L67-L70) · p. 77

Uses [WN11](#wn11).

- [short.py](proof-audit/short.py) · [log](proof-audit/logs/short.json)

## WN13

[Ranks 22 and 23](proof-audit/window.md?plain=1#L71-L73) · p. 77

Uses [WN12](#wn12).

- [bottom.py](proof-audit/bottom.py) · [log](proof-audit/logs/bottom.json)

## LW1

[Oriented deletion](proof-audit/lowerwin.md?plain=1#L5-L10) · p. 78

Uses [WN10](#wn10), [WN13](#wn13), [BA7](#ba7).


## AV1

[Average starting size](proof-audit/means.md?plain=1#L3-L12) · p. 78

Uses [WN5](#wn5), [TRQ5](#trq5), [JE1](#je1).


## AV2

[Trace weights](proof-audit/means.md?plain=1#L13-L26) · p. 78

Uses [AV1](#av1), [TRQ5](#trq5), [AT8](#at8).

- [weights.py](proof-audit/weights.py) · [log](proof-audit/logs/weights.json)

## AV3

[Representative ridges](proof-audit/means.md?plain=1#L27-L47) · p. 78

Uses [AV1](#av1), [WN5](#wn5).


## AV4

[Shared candidates](proof-audit/means.md?plain=1#L48-L53) · p. 78

Uses [AV3](#av3).


## AV9

[Higher dimensions at ranks 22 through 26](proof-audit/means.md?plain=1#L80-L83) · p. 78

Uses [AV2](#av2), [AV4](#av4), [WN13](#wn13).

- [mean.py](proof-audit/mean.py) · [log](proof-audit/logs/mean.json)
- [mean22.py](proof-audit/mean22.py) · [log](proof-audit/logs/mean22.json)
- [mean23.py](proof-audit/mean23.py) · [log](proof-audit/logs/mean23.json)
- [mean24.py](proof-audit/mean24.py) · [log](proof-audit/logs/mean24.json)
- [mean25.py](proof-audit/mean25.py) · [log](proof-audit/logs/mean25.json)

## AV5

[Coordinate norm](proof-audit/means.md?plain=1#L54-L57) · p. 78

Uses [WN4](#wn4).


## AV10

[Nine upper bounds](proof-audit/means.md?plain=1#L84-L87) · p. 78

Uses [AV9](#av9), [AV5](#av5).

- [radial.py](proof-audit/radial.py) · [log](proof-audit/logs/radial.json)

## LW2

[Lower ranges for 18 through 21](proof-audit/lowerwin.md?plain=1#L11-L14) · p. 78

Uses [LW1](#lw1), [AV10](#av10).

- [prior.py](proof-audit/prior.py) · [log](proof-audit/logs/prior.json)

## LW3

[Uniform recursion](proof-audit/lowerwin.md?plain=1#L15-L28) · p. 78

Uses [FM5](#fm5), [LL5](#ll5).


## LW4

[Two tangents](proof-audit/lowerwin.md?plain=1#L29-L38) · p. 78

Uses [WN2](#wn2), [WN7](#wn7), [WN8](#wn8).


## LW5

[Nine more pairs](proof-audit/lowerwin.md?plain=1#L39-L42) · p. 79

Uses [LW2](#lw2), [LW3](#lw3), [LW4](#lw4).

- [dlink.py](proof-audit/dlink.py) · [log](proof-audit/logs/dlink.json)

## LW6

[Larger exchange](proof-audit/lowerwin.md?plain=1#L43-L52) · p. 79

Uses [LW4](#lw4).


## LW8

[Negative slope](proof-audit/lowerwin.md?plain=1#L61-L68) · p. 79

Uses [LW4](#lw4), [LW1](#lw1).


## LW7

[Fourth prefix](proof-audit/lowerwin.md?plain=1#L53-L60) · p. 79

Uses [LW3](#lw3).


## LW9

[Majorization](proof-audit/lowerwin.md?plain=1#L69-L74) · p. 79

Uses [LW8](#lw8), [LW7](#lw7), [WN9](#wn9).


## LW10

[Six link branches](proof-audit/lowerwin.md?plain=1#L75-L78) · p. 79

Uses [LW5](#lw5), [LW6](#lw6), [LW9](#lw9).

- [augment.py](proof-audit/augment.py) · [log](proof-audit/logs/augment.json)

## LW11

[Reselecting the vertex](proof-audit/lowerwin.md?plain=1#L79-L82) · p. 79

Uses [LW10](#lw10).

- [later.py](proof-audit/later.py) · [log](proof-audit/logs/later.json)

## LW13

[Six omissions at degree 501](proof-audit/lowerwin.md?plain=1#L95-L101) · p. 79

Uses [LW11](#lw11).

- [nine.py](proof-audit/nine.py) · [log](proof-audit/logs/nine.json)

## LW12

[Two-clique projection](proof-audit/lowerwin.md?plain=1#L83-L94) · p. 79

Uses [UN3](#un3), [LW7](#lw7).

- [nine.py](proof-audit/nine.py) · [log](proof-audit/logs/nine.json)

## LW14

[Nine ridges in dimension 28](proof-audit/lowerwin.md?plain=1#L102-L105) · p. 79

Uses [LW13](#lw13), [LW12](#lw12).

- [nine.py](proof-audit/nine.py) · [log](proof-audit/logs/nine.json)

## LW15

[Two cuts in dimension 29](proof-audit/lowerwin.md?plain=1#L106-L113) · p. 79

Uses [LW11](#lw11).

- [moderate.py](proof-audit/moderate.py) · [log](proof-audit/logs/moderate.json)

## LW16

[Medium and large ridges](proof-audit/lowerwin.md?plain=1#L114-L119) · p. 80

Uses [LW14](#lw14), [LW15](#lw15).

- [moderate.py](proof-audit/moderate.py) · [log](proof-audit/logs/moderate.json)

## LW17

[Dimension 29](proof-audit/lowerwin.md?plain=1#L120-L125) · p. 80

Uses [LW16](#lw16).

- [moderate.py](proof-audit/moderate.py) · [log](proof-audit/logs/moderate.json)

## LW18

[Rank sixteen in dimensions 24 to 26](proof-audit/lowerwin.md?plain=1#L126-L133) · p. 80

Uses [LW17](#lw17).

- [giants.py](proof-audit/giants.py) · [log](proof-audit/logs/giants.json)

## LW19

[Large cliques and two cuts](proof-audit/lowerwin.md?plain=1#L134-L139) · p. 80

Uses [LW18](#lw18).

- [giants.py](proof-audit/giants.py) · [log](proof-audit/logs/giants.json)

## LW20

[Eleven and twelve points](proof-audit/lowerwin.md?plain=1#L140-L145) · p. 80

Uses [LW19](#lw19).

- [giants.py](proof-audit/giants.py) · [log](proof-audit/logs/giants.json)

## LW21

[Thirteen points](proof-audit/lowerwin.md?plain=1#L146-L149) · p. 80

Uses [LW19](#lw19), [LW20](#lw20).

- [giants.py](proof-audit/giants.py) · [log](proof-audit/logs/giants.json)

## LW22

[Local losses](proof-audit/lowerwin.md?plain=1#L150-L157) · p. 80

Uses [LW18](#lw18), [LW12](#lw12).

- [triple.py](proof-audit/triple.py) · [log](proof-audit/logs/triple.json)

## LW23

[Concentration](proof-audit/lowerwin.md?plain=1#L158-L165) · p. 80

Uses [XC1](#xc1), [LW8](#lw8).


## LW24

[Third cut](proof-audit/lowerwin.md?plain=1#L166-L171) · p. 80

Uses [LW22](#lw22), [LW23](#lw23).

- [triple.py](proof-audit/triple.py) · [log](proof-audit/logs/triple.json)

## LW25

[Fourteen points](proof-audit/lowerwin.md?plain=1#L172-L177) · p. 80

Uses [LW24](#lw24).

- [triple.py](proof-audit/triple.py) · [log](proof-audit/logs/triple.json)

## LW26

[Fifteen points](proof-audit/lowerwin.md?plain=1#L178-L183) · p. 80

Uses [LW24](#lw24), [LW25](#lw25).

- [triple.py](proof-audit/triple.py) · [log](proof-audit/logs/triple.json)

## LW27

[Sixteen points](proof-audit/lowerwin.md?plain=1#L184-L189) · p. 81

Uses [LW24](#lw24).

- [triple.py](proof-audit/triple.py) · [log](proof-audit/logs/triple.json)

## AV7

[Loss-free steps](proof-audit/means.md?plain=1#L62-L75) · p. 81

Uses [AV4](#av4), [AT6](#at6).


## AV8

[Connected designated ridges](proof-audit/means.md?plain=1#L76-L79) · p. 81

Uses [AV7](#av7).


## AV14

[Weighted traversals](proof-audit/means.md?plain=1#L119-L128) · p. 81

Uses [AV2](#av2), [AV8](#av8).


## AV23

[Four common-face cases](proof-audit/means.md?plain=1#L169-L176) · p. 81

Uses [AV14](#av14), [AV7](#av7).


## AV6

[Component cuts](proof-audit/means.md?plain=1#L58-L61) · p. 81

Uses [WN7](#wn7), [LL2](#ll2), [UN3](#un3).

- [component.py](proof-audit/component.py) · [log](proof-audit/logs/component.json)

## AV11

[Weighted squares](proof-audit/means.md?plain=1#L88-L104) · p. 81

Uses [AT1](#at1), [TRQ4](#trq4), [AV3](#av3), [AV5](#av5), [AV6](#av6).


## AV17

[Integer thresholds](proof-audit/means.md?plain=1#L137-L142) · p. 81

Uses [CI5](#ci5), [TRQ2](#trq2), [AV7](#av7), [AV6](#av6), [AV10](#av10), [AV11](#av11).


## AV15

[Boundary dimensions](proof-audit/means.md?plain=1#L129-L132) · p. 81

Uses [AV9](#av9), [AV6](#av6), [WN12](#wn12).

- [edge25.py](proof-audit/edge25.py) · [log](proof-audit/logs/edge25.json)
- [edge49.py](proof-audit/edge49.py) · [log](proof-audit/logs/edge49.json)
- [lowEdge47.py](proof-audit/lowEdge47.py) · [log](proof-audit/logs/lowEdge47.json)
- [lowEdge48.py](proof-audit/lowEdge48.py) · [log](proof-audit/logs/lowEdge48.json)

## AV16

[Rank 24 in dimension 46](proof-audit/means.md?plain=1#L133-L136) · p. 81

Uses [AV15](#av15), [WN7](#wn7).

- [lowEdge46.py](proof-audit/lowEdge46.py) · [log](proof-audit/logs/lowEdge46.json)

## AV18

[Ranks 22 and 23](proof-audit/means.md?plain=1#L143-L146) · p. 81

Uses [AV17](#av17), [AV16](#av16).

- [group23.py](proof-audit/group23.py) · [log](proof-audit/logs/group23.json)
- [sm23_42.py](proof-audit/sm23_42.py) · [log](proof-audit/logs/sm23_42.json)
- [sm23_44.py](proof-audit/sm23_44.py) · [log](proof-audit/logs/sm23_44.json)
- [sync22.py](proof-audit/sync22.py) · [log](proof-audit/logs/sync22.json)

## AV19

[First nine-rank pass](proof-audit/means.md?plain=1#L147-L150) · p. 82

Uses [AV18](#av18).

- [sync13.py](proof-audit/sync13.py) · [log](proof-audit/logs/sync13.json)
- [sync16.py](proof-audit/sync16.py) · [log](proof-audit/logs/sync16.json)
- [sync19.py](proof-audit/sync19.py) · [log](proof-audit/logs/sync19.json)

## AV12

[Adjacent matching](proof-audit/means.md?plain=1#L105-L114) · p. 82

Uses [AV11](#av11), [AT3](#at3), [AT2](#at2).


## AV13

[Repeated coverage](proof-audit/means.md?plain=1#L115-L118) · p. 82

Uses [AV7](#av7), [AT6](#at6).


## AV20

[Matching check](proof-audit/means.md?plain=1#L151-L156) · p. 82

Uses [AV19](#av19), [AV12](#av12), [AV13](#av13), [AV14](#av14).

- [m19_36_39.py](proof-audit/m19_36_39.py) · [log](proof-audit/logs/m19_36_39.json)
- [m20_35_36.py](proof-audit/m20_35_36.py) · [log](proof-audit/logs/m20_35_36.json)
- [m20_37_41.py](proof-audit/m20_37_41.py) · [log](proof-audit/logs/m20_37_41.json)
- [match.py](proof-audit/match.py) · [log](proof-audit/logs/match.json)

## AV21

[Isolated start](proof-audit/means.md?plain=1#L157-L164) · p. 82

Uses [AV20](#av20).


## AV22

[Rank nineteen](proof-audit/means.md?plain=1#L165-L168) · p. 82

Uses [AV21](#av21).

- [m19_34_35.py](proof-audit/m19_34_35.py) · [log](proof-audit/logs/m19_34_35.json)

## AV24

[Second pass](proof-audit/means.md?plain=1#L177-L180) · p. 82

Uses [AV23](#av23), [AV22](#av22).

- [sm13_34.py](proof-audit/sm13_34.py) · [log](proof-audit/logs/sm13_34.json)
- [sm16_34.py](proof-audit/sm16_34.py) · [log](proof-audit/logs/sm16_34.json)
- [sm18_33.py](proof-audit/sm18_33.py) · [log](proof-audit/logs/sm18_33.json)
- [sm19_33.py](proof-audit/sm19_33.py) · [log](proof-audit/logs/sm19_33.json)

## AV25

[Group enumeration](proof-audit/means.md?plain=1#L181-L192) · p. 82

Uses [AV24](#av24).

- [partition.py](proof-audit/partition.py) · [log](proof-audit/logs/partition.json)

## AV26

[A fifth class](proof-audit/means.md?plain=1#L193-L198) · p. 82

Uses [AV25](#av25), [AV12](#av12).


## AV27

[Separated pairs](proof-audit/means.md?plain=1#L199-L206) · p. 82

Uses [AV25](#av25), [LW4](#lw4).

- [partition.py](proof-audit/partition.py) · [log](proof-audit/logs/partition.json)

## NG1

[Original component spectrum](proof-audit/means.md?plain=1#L239-L254) · p. 82

Uses [LW4](#lw4), [AV17](#av17), [G3](#g3), [WN7](#wn7), [UN3](#un3), [LL2](#ll2).

- [netproof.py](proof-audit/netproof.py) · [log](proof-audit/logs/netproof.json)

## NG2

[Zero net correction](proof-audit/means.md?plain=1#L255-L267) · p. 83

Uses [NG1](#ng1), [AV2](#av2), [AV14](#av14), [AV6](#av6).

- [netproof.py](proof-audit/netproof.py) · [log](proof-audit/logs/netproof.json)

## AV28

[Seven boundary dimensions](proof-audit/means.md?plain=1#L207-L210) · p. 83

Uses [AV26](#av26), [AV27](#av27), [NG2](#ng2).

- [compact13.py](proof-audit/compact13.py) · [log](proof-audit/logs/compact13.json)
- [compact14.py](proof-audit/compact14.py) · [log](proof-audit/logs/compact14.json)
- [compact15.py](proof-audit/compact15.py) · [log](proof-audit/logs/compact15.json)
- [compact16.py](proof-audit/compact16.py) · [log](proof-audit/logs/compact16.json)
- [compact17.py](proof-audit/compact17.py) · [log](proof-audit/logs/compact17.json)
- [compact18.py](proof-audit/compact18.py) · [log](proof-audit/logs/compact18.json)
- [ref19.py](proof-audit/ref19.py) · [log](proof-audit/logs/ref19.json)

## AV29

[Matching projection](proof-audit/means.md?plain=1#L211-L224) · p. 83

Uses [AV13](#av13), [AV12](#av12), [AT3](#at3).


## AV30

[Half weights](proof-audit/means.md?plain=1#L225-L230) · p. 83

Uses [AV27](#av27), [AV23](#av23).

- [paired.py](proof-audit/paired.py) · [log](proof-audit/logs/paired.json)

## AV31

[Final high ends](proof-audit/means.md?plain=1#L231-L234) · p. 83

Uses [AV28](#av28), [AV29](#av29), [AV30](#av30).

- [du16_30.py](proof-audit/du16_30.py) · [log](proof-audit/logs/du16_30.json)
- [du16_31.py](proof-audit/du16_31.py) · [log](proof-audit/logs/du16_31.json)
- [du17_30.py](proof-audit/du17_30.py) · [log](proof-audit/logs/du17_30.json)
- [du17_31.py](proof-audit/du17_31.py) · [log](proof-audit/logs/du17_31.json)
- [du18_31.py](proof-audit/du18_31.py) · [log](proof-audit/logs/du18_31.json)
- [paired.py](proof-audit/paired.py) · [log](proof-audit/logs/paired.json)

## Mid

[Joining intervals](proof-audit/finish.md?plain=1#L3-L17) · p. 84

Uses [LW20](#lw20), [LW21](#lw21), [LW25](#lw25), [LW26](#lw26), [LW27](#lw27), [AV31](#av31).


## LW28

[Two exchanges](proof-audit/lowerwin.md?plain=1#L190-L195) · p. 84

Uses [LW24](#lw24), [LW27](#lw27).

- [fifteencut.py](proof-audit/fifteencut.py) · [log](proof-audit/logs/fifteencut.json)

## LW29

[Large-clique cuts](proof-audit/lowerwin.md?plain=1#L196-L199) · p. 84

Uses [LW28](#lw28).


## LW30

[Rank fifteen in dimensions 24 and 25](proof-audit/lowerwin.md?plain=1#L200-L204) · p. 84

Uses [LW29](#lw29), [LW26](#lw26), [LW28](#lw28).

- [fifteencut.py](proof-audit/fifteencut.py) · [log](proof-audit/logs/fifteencut.json)

## AV32

[Upper endpoints](proof-audit/means.md?plain=1#L235-L238) · p. 84

Uses [AV31](#av31).

- [du13_32.py](proof-audit/du13_32.py) · [log](proof-audit/logs/du13_32.json)
- [du14_31.py](proof-audit/du14_31.py) · [log](proof-audit/logs/du14_31.json)
- [du15_31.py](proof-audit/du15_31.py) · [log](proof-audit/logs/du15_31.json)

## EF1

[Mean spectral loss](proof-audit/finish.md?plain=1#L18-L27) · p. 84

Uses [AV5](#av5), [WN4](#wn4).

- [balanced.py](proof-audit/balanced.py) · [log](proof-audit/logs/balanced.json)

## EF2

[Matching constants](proof-audit/finish.md?plain=1#L28-L40) · p. 84

Uses [AV12](#av12), [AV11](#av11).

- [balanced.py](proof-audit/balanced.py) · [log](proof-audit/logs/balanced.json)

## EF3

[Facewise rounding](proof-audit/finish.md?plain=1#L41-L46) · p. 84

Uses [AV21](#av21), [AV3](#av3), [AV5](#av5).


## EF4

[Two dimensions per rank](proof-audit/finish.md?plain=1#L47-L50) · p. 84

Uses [AV32](#av32), [EF1](#ef1), [EF2](#ef2), [EF3](#ef3), [LW30](#lw30).

- [rw13_30.py](proof-audit/rw13_30.py) · [log](proof-audit/logs/rw13_30.json)
- [rw13_31.py](proof-audit/rw13_31.py) · [log](proof-audit/logs/rw13_31.json)
- [rw14_29.py](proof-audit/rw14_29.py) · [log](proof-audit/logs/rw14_29.json)
- [rw14_30.py](proof-audit/rw14_30.py) · [log](proof-audit/logs/rw14_30.json)
- [rw15_29.py](proof-audit/rw15_29.py) · [log](proof-audit/logs/rw15_29.json)
- [rw15_30.py](proof-audit/rw15_30.py) · [log](proof-audit/logs/rw15_30.json)

## EF5

[Fixed designation count](proof-audit/finish.md?plain=1#L51-L60) · p. 84

Uses [EF4](#ef4), [AT2](#at2), [UB5](#ub5).


## EF7

[Negative-clique vector](proof-audit/finish.md?plain=1#L71-L89) · p. 84

Uses [EF5](#ef5), [WN4](#wn4).


## EF8

[Two mean bounds](proof-audit/finish.md?plain=1#L90-L102) · p. 85

Uses [EF1](#ef1), [EF7](#ef7).

- [mixture.py](proof-audit/mixture.py) · [log](proof-audit/logs/mixture.json)

## EF6

[Common-face penalty](proof-audit/finish.md?plain=1#L61-L70) · p. 85

Uses [EF5](#ef5), [AV23](#av23).


## EF9

[Negative-clique sizes](proof-audit/finish.md?plain=1#L103-L106) · p. 85

Uses [EF8](#ef8), [EF6](#ef6).


## EF10

[Several isolated ridges](proof-audit/finish.md?plain=1#L107-L116) · p. 85

Uses [EF3](#ef3), [AV26](#av26), [AV14](#av14).


## EF11

[Overlap of loss sets](proof-audit/finish.md?plain=1#L117-L124) · p. 85

Uses [EF10](#ef10).


## EF12

[Cyclic pairing](proof-audit/finish.md?plain=1#L125-L130) · p. 85

Uses [EF11](#ef11), [AV6](#av6).

- [mixture.py](proof-audit/mixture.py) · [log](proof-audit/logs/mixture.json)

## EF13

[Small components](proof-audit/finish.md?plain=1#L131-L136) · p. 85

Uses [EF12](#ef12).


## EF14

[Exhausting the alternatives](proof-audit/finish.md?plain=1#L137-L142) · p. 85

Uses [EF9](#ef9), [EF13](#ef13), [AV17](#av17), [AV28](#av28), [AV31](#av31).


## EF15

[First three pairs](proof-audit/finish.md?plain=1#L143-L146) · p. 85

Uses [EF14](#ef14).

- [mix13_29.py](proof-audit/mix13_29.py) · [log](proof-audit/logs/mix13_29.json)
- [mix14_28.py](proof-audit/mix14_28.py) · [log](proof-audit/logs/mix14_28.json)
- [mix15_28.py](proof-audit/mix15_28.py) · [log](proof-audit/logs/mix15_28.json)

## EF16

[Rank fifteen](proof-audit/finish.md?plain=1#L147-L150) · p. 85

Uses [EF15](#ef15).

- [mix15_26.py](proof-audit/mix15_26.py) · [log](proof-audit/logs/mix15_26.json)
- [mix15_27.py](proof-audit/mix15_27.py) · [log](proof-audit/logs/mix15_27.json)

## EF17

[Rank fourteen](proof-audit/finish.md?plain=1#L151-L154) · p. 85

Uses [EF16](#ef16).

- [mix14_24.py](proof-audit/mix14_24.py) · [log](proof-audit/logs/mix14_24.json)
- [mix14_25.py](proof-audit/mix14_25.py) · [log](proof-audit/logs/mix14_25.json)

## EF18

[Rank thirteen](proof-audit/finish.md?plain=1#L155-L158) · p. 85

Uses [EF17](#ef17).

- [mix13_24.py](proof-audit/mix13_24.py) · [log](proof-audit/logs/mix13_24.json)

## End

[Exhaustion](proof-audit/finish.md?plain=1#L159-L173) · p. 86

Uses [Mid](#mid), [LW30](#lw30), [AV32](#av32), [EF18](#ef18).


## Lew

[Returning to the original spectrum](proof-audit/finish.md?plain=1#L174-L178) · p. 86

Uses [G1](#g1), [G2](#g2), [G3](#g3), [G4](#g4), [P267](#p267), [Graph](#graph), [High](#high), [D23](#d23), [K1](#k1), [K2](#k2), [K3](#k3), [K4](#k4), [K5](#k5), [K6](#k6), [K7](#k7), [K8](#k8), [K9](#k9), [K10](#k10), [K11](#k11), [K12](#k12), [End](#end).

