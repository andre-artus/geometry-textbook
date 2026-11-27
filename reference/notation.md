# Notation guide

[Home](../README.md) · [Definitions](definitions.md) · [Greek letters](greek-letters.md)

Notation is a compact way to write an idea. First learn what the idea means; then learn how to read its symbol. This guide follows notation introduced across all ten parts, from point labels to trigonometry, proof methods and the optional extensions. Symbols can have different local meanings; check the chapter’s stated convention.

## Point labels

A capital letter such as $A$ names a **[point](../chapters/foundations/01-points-lines-segments-rays.md#point)**. The letter is a label, not a distance or a size. Two different labels in our introductory diagrams name different points unless the text explicitly says they coincide.

<a id="line-objects"></a>
## Lines, segments and rays

In the following notation, $A$ and $B$ are distinct points.

| Symbol | Read it as | Meaning |
| --- | --- | --- |
| $\overline{AB}$ | “segment A B” | The [segment](../chapters/foundations/01-points-lines-segments-rays.md#line-segment) with endpoints A and B. |
| $\overleftrightarrow{AB}$ | “line A B” | The [line](../chapters/foundations/01-points-lines-segments-rays.md#line) through A and B, continuing both ways. |
| $\overrightarrow{AB}$ | “ray A B” | The [ray](../chapters/foundations/01-points-lines-segments-rays.md#ray) starting at A and passing through B. The first letter gives the endpoint. |
| $AB$ | “the length of A B” | The distance between A and B, written with a unit when measured. |
| $=$ | “equals” | The quantities have the same value, or the objects are the same object, depending on what is being compared. |

For example, $AB = 4\text{ cm}$ says that the segment's length is 4 centimetres. It does not say that a line has a finite length.

The two names $\overline{AB}$ and $\overline{BA}$ describe the same segment. The two names $\overleftrightarrow{AB}$ and $\overleftrightarrow{BA}$ describe the same line. The rays $\overrightarrow{AB}$ and $\overrightarrow{BA}$ are different because their endpoints differ.

Some textbooks use $AB$ for the segment as well as its length. This book uses the bar when the distinction matters. Arrowheads drawn on a line or ray mean that it continues; they do not mark extra endpoints.

<a id="units"></a>
## Length units

The abbreviations **mm**, **cm**, **m** and **km** mean millimetres, centimetres, metres and kilometres. [F05](../chapters/foundations/05-length-and-perimeter.md#2-metric-length-units) explains the conversions, ruler readings and numerical precision. Its practical exercise asks for an actual paper measurement; other examples supply data or an internally labelled scale.

Do not measure a screen picture unless the activity supplies a usable scale. Resizing an image changes its displayed length without changing the numerical length stated in the problem.

<a id="optional-algebra"></a>
## Algebra in the optional generalisation

In [F01, Exercise 12](../chapters/foundations/01-points-lines-segments-rays.md), $n$ stands for the number of distinct points, with $n$ at least 2. A letter used this way represents a number; it is not a point label.

The expression $n(n-1)/2$ means “multiply $n$ by one less than $n$, then divide by 2.” Adjacent factors indicate multiplication; the symbol $\times$ also means multiplication. This algebra is needed only for the optional generalisation, whose solution explains the counting argument.

<a id="angles"></a>
## Angles and measures

| Symbol | Read it as | Meaning |
| --- | --- | --- |
| $\angle ABC$ | “angle A B C” | An angle with vertex B and arms along BA and BC. |
| $m\angle ABC$ | “the measure of angle A B C” | The size of the intended turn. |
| $70^\circ$ | “seventy degrees” | A turn measured in degrees, with 360° in a full turn. |
| $a<b$; $a>b$ | “a is less than b”; “a is greater than b” | Strict inequalities: equality is excluded. |
| $0^\circ<a<90^\circ$ | “a is between zero and ninety degrees, excluding the endpoints” | Both inequalities hold; this is the acute-angle range. |

See [F02's naming explanation](../chapters/foundations/02-angles-and-directions.md#naming-an-angle) and its [smaller-turn convention](../chapters/foundations/02-angles-and-directions.md#2-our-convention-for-an-unmarked-angle). Reflex, interior and directed turns need their intended meaning made clear. A school text may abbreviate an angle-measure equation as $\angle ABC=70^\circ$; this book normally keeps the $m$.

<a id="angle-label-convention"></a>
### Angle labels and degree symbols

The [Greek-letter table](greek-letters.md#the-alphabet) gives upper/lower-case forms, Latin correspondences, names and English pronunciation. Its [variant and lookalike notes](greek-letters.md#common-variants-and-lookalikes) help distinguish symbols when reading different fonts.

Our default geometric convention is **upper-case Latin letters for points** and **Greek letters for symbolic angle measures**, such as $\alpha$ (alpha), $\beta$ (beta), $\gamma$ (gamma) and $\delta$ (delta). A sector labelled $\alpha$ can have measure $\alpha=60^\circ$. Because $\alpha$ already denotes an angle quantity, its label carries no additional degree symbol. Thus a triangle's symbolic sum is

$$\alpha+\beta+\gamma=180^\circ.$$

A **numerical parameter** is different. If $x$ is a number, $x^\circ$ and $(2x+10)^\circ$ are angle measures; $x=25$ makes the latter 60°. Latin letters explicitly defined as numerical degree readings elsewhere in the book retain that interpretation. State the meaning before using the symbol, and keep it consistent within the argument.

[A03's triangle-angle diagrams](../chapters/angles/03-triangle-angle-theorems.md#2-prove-the-triangle-angle-sum) use this convention: bare Greek sector labels, degree symbols on explicit numerical measures, and $\delta$ for the exterior-angle measure. Labels are local to each figure unless the text connects them. The [connected-triangle example](../chapters/angles/03-triangle-angle-theorems.md#5-link-facts-through-an-intersection) therefore writes $\alpha=64^\circ$, not a unitless equality between an angle and 64.

<a id="line-relations"></a>
## Relations between lines

$\ell\parallel k$ means “line ell is parallel to line k”; $p\perp q$ means “line p is perpendicular to line q”. Lower-case letters here label lines. The letter $\ell$ is a written form of lower-case L. Follow the links to the [parallel](../chapters/foundations/02-angles-and-directions.md#parallel-lines) and [perpendicular](../chapters/foundations/02-angles-and-directions.md#perpendicular-lines) definitions.

<a id="figures"></a>
## Figures and length variables

$\triangle ABC$ means “triangle A B C”. Polygon names list their vertices in boundary order; for quadrilateral ABCD, AC and BD are diagonal lengths when written without bars. A bar, as in $\overline{AC}$, identifies the diagonal segment itself.

In the [circle vocabulary](../chapters/foundations/03-figures-and-classification.md#parts-of-a-circle), $r$ represents a radius length and $d$ a diameter length. Thus $d=2r$ says the diameter length is twice the radius length. The same letter may serve different purposes in different contexts, so check its stated meaning.

Matching side ticks state equal lengths; matching angle arcs state equal measures; matching interior arrow marks state parallelism. Different tick patterns do not assert that groups have unequal lengths. A right-angle square states 90°. See [F03's marking conventions](../chapters/foundations/03-figures-and-classification.md).

<a id="logic"></a>
## Implication and equivalence

| Symbol | Read it as | Meaning |
| --- | --- | --- |
| $P\Rightarrow Q$ | “P implies Q” | Whenever statement P holds, statement Q holds, in the stated domain. |
| $P\Leftrightarrow Q$ | “P if and only if Q” | Both implications hold: P implies Q and Q implies P. |

Here P and Q stand for statements, not point labels. A [converse](../chapters/foundations/04-mathematical-statements-and-reasoning.md#converse) reverses the implication and needs its own justification. [F04](../chapters/foundations/04-mathematical-statements-and-reasoning.md#4-necessary-sufficient-and-if-and-only-if) explains necessary and sufficient conditions.

<a id="measurement-formulas"></a>
## Measurement formulas and approximations

| Notation | Read it as | Meaning in its stated context |
| --- | --- | --- |
| $\approx$ | “approximately equals” | A measurement or rounded approximation rather than an asserted exact equality. |
| $P$ | “perimeter” | Boundary length in F05–F06; in F04 the same letter can stand for a statement instead. |
| $A$ | “area” | Covered area in F06; elsewhere A may label a point. |
| $l,w,s$ | “length, width, side” | Positive lengths, with lower-case L used for $l$. |
| $P=2(l+w)$ | “perimeter equals twice length plus width, grouped” | Add the adjacent lengths first, then multiply by 2. Equivalently $P=2l+2w$. |
| $A=lw$ | “area equals length times width” | Adjacent factors mean multiplication; both lengths must use compatible units. |
| $s^2$ | “s squared” | $s\times s$, not $2s$. |
| $\text{cm}^2$ | “square centimetres” | The area unit from $\text{cm}\times\text{cm}$, not a length unit. |

The [perimeter derivation](../chapters/foundations/05-length-and-perimeter.md#result-t-f05-01--perimeter-of-a-rectangle) and [area grid proof](../chapters/foundations/06-area-and-square-units.md#result-t-f06-01--rectangle-area-from-a-finite-grid) state their dependencies and scope. Units are part of a quantity: $1\text{ m}=100\text{ cm}$, while $1\text{ m}^2=10\,000\text{ cm}^2$.

The decimal comma 1,25 and decimal point 1.25 can represent the same value in different conventions. This book uses the point and separates large-number groups with spaces. See the [decimal refresher](../chapters/foundations/05-length-and-perimeter.md#decimal-refresher).

<a id="angle-equations"></a>
## Numbered angles and equation variables

$\angle1$ means the angle labelled 1 in the stated diagram; $m\angle1$ is its measure. The label 1 is not a point name or a claim that the angle measures 1°. Numbering belongs to the individual diagram: follow the chapter's caption and ray positions.

In [A01's equation refresher](../chapters/angles/01-angles-at-a-point-and-on-a-line.md#2-a-short-equation-refresher), $x$ is a numerical parameter and $(2x+15)^\circ$ is an angle measure. If $x=25$, that label gives 65°, not 25°. The parameter need not equal the whole measure; check the complete expression and the positivity of the actual sectors.

The readings $a,b,c,d$ in A01's crossing diagram are numerical values in degrees, so $a+b=180$ represents a 180° linear-pair sum. In a full quantity equation, write $m\angle1+m\angle2=180^\circ$.

The letters $\ell,k,t$ label lines in A02; P and Q label their intersection points. **E-P1** and **E-P2** identify accepted [Euclidean starting rules](../chapters/angles/02-parallel-lines-and-transversals.md#2-state-the-euclidean-starting-rules). Identifiers such as **T-A01-03** locate proved results in the [theorem register](theorems.md); a label is a reference aid rather than a new operation.

<a id="triangle-polygon-symbols"></a>
## Triangle and polygon angle symbols

| Symbol | Read it as | Meaning in the stated chapter |
| --- | --- | --- |
| $\alpha,\beta,\gamma,\delta$ | “alpha, beta, gamma, delta” | Greek labels for angle measures in A03; degree symbols accompany numerical values, not these labels. |
| $\delta$ in A03 Figure 2 | “delta” | The exterior-angle measure, with $\delta=\alpha+\beta$ and $\delta+\gamma=180^\circ$. |
| $n$ | “number of sides” | A whole number at least 3 in A04. |
| $S_n$ | “S sub n” | The total interior-angle measure of an n-sided polygon. The subscript labels the side count. |
| $I_n,E_n$ | “I sub n; E sub n” | One interior angle and one chosen exterior turn in a convex equiangular n-gon. |
| $t,d$ | “number of triangles; number of diagonals” | Whole-number counts in the vertex-triangulation proof, with $t=d+1$ and $3t=n+2d$. These meanings differ from line t or diameter length d elsewhere. |

In [A03](../chapters/angles/03-triangle-angle-theorems.md#2-prove-the-triangle-angle-sum), $\alpha+\beta+\gamma=180^\circ$ is an equation between angle quantities, following the [angle-label convention](#angle-labels-and-degree-symbols). In [A04](../chapters/angles/04-quadrilateral-and-polygon-angles.md#theorem-t-a04-01--a-convex-n-gons-interior-angle-sum-is-n--2--180), $S_n=(n-2)\times180^\circ$ already represents an angle quantity.

Dividing an interior sum equally, or using $E_n=360^\circ/n$ for an individual turn, requires the equal-angle condition. A general polygon's sum does not make all of its angles equal. **E-TR1** identifies the explicitly [accepted triangulation-existence fact](../chapters/angles/04-quadrilateral-and-polygon-angles.md#a-supporting-geometric-fact-stated-separately) used for the general concave extension.

<a id="congruence-symbols"></a>
## Congruence and correspondence

| Notation | Read it as | Meaning |
| --- | --- | --- |
| $F\cong G$ | “F is congruent to G” | An exact whole-figure match under the allowed [rigid motions](../chapters/congruence/01-congruence-and-correspondence.md#2-congruence-concerns-the-entire-figure). |
| $\triangle ABC\cong\triangle PQR$ | “triangle A B C is congruent to triangle P Q R” | A matches P, B matches Q, C matches R. Order records the correspondence. |
| $A\leftrightarrow P$ | “A corresponds to P” | A matching pair of points in C01–C03. The logical symbol $\Leftrightarrow$ instead joins statements and means “if and only if”. |
| $P'$ or P′ | “P prime” | The image of point P under the specified movement. |

After the triangle congruence is justified, matching parts give $AB=PQ$ for lengths and $m\angle ABC=m\angle PQR$ for angle measures. Congruence of figures, equality of lengths and equality of angle measures are different statements. [C01](../chapters/congruence/01-congruence-and-correspondence.md#4-the-order-of-the-vertices-is-mathematical-information) works through unfamiliar vertex orders.

| Criterion name | Information required under one consistent correspondence |
| --- | --- |
| SAS | Two side pairs and the [included angle](../chapters/congruence/02-triangle-congruence-criteria.md#1-correspondence-comes-before-the-criterion); accepted foundation E-C1. |
| SSS | Three corresponding side pairs; [T-C02-01](../chapters/congruence/02-triangle-congruence-criteria.md#4-sss-three-corresponding-side-pairs). |
| ASA | Two angle pairs and their included side; [T-C02-02](../chapters/congruence/02-triangle-congruence-criteria.md#5-asa-and-aas). |
| AAS, also SAA | Two angle pairs and a corresponding non-included side; [T-C02-03](../chapters/congruence/02-triangle-congruence-criteria.md#theorem-t-c02-03--aas-establishes-triangle-congruence). |
| RHS, also HL | Both triangles right, equal hypotenuses and one equal corresponding leg; [T-C02-04](../chapters/congruence/02-triangle-congruence-criteria.md#6-rhs-a-right-angle-condition-removes-a-particular-ssa-ambiguity). |

These criteria concern existing non-degenerate triangles. **AAA and general SSA are insufficient**; [C02's counterexamples](../chapters/congruence/02-triangle-congruence-criteria.md#7-why-aaa-and-general-ssa-fail) explain why. AAS and SSA encode different data, despite using the same letters.

**E-R1** identifies C01's [accepted movement facts](../chapters/congruence/01-congruence-and-correspondence.md#accepted-movement-foundation-e-r1); its [placement facts](../chapters/congruence/01-congruence-and-correspondence.md#elementary-placement-facts-used-in-congruence-proofs) are also explicitly accepted. **L-C02-01** names a supporting lemma proved from SAS before SSS, not another accepted axiom. In C03, “diagonals bisect one another” means both midpoint equalities, AO = CO and BO = DO; it does not mean the complete diagonals have equal lengths.

<a id="construction-locus-symbols"></a>
## Construction and locus notation

In SVG diagrams line labels use a mathematical typeface: looped **ℓ** and mathematical italic **𝑘, 𝑡, 𝑝, 𝑞**. They name the same objects as $\ell,k,t,p,q$ in the mathematical text. Their spoken names remain “ell”, “k”, “t”, “p” and “q”. Explanatory sentences and numerical measurements use ordinary lettering.

| Notation | Read it as | Meaning |
| --- | --- | --- |
| PA = r | “the distance from P to A equals r” | A fixed-distance equality; for r > 0 its [locus](../chapters/congruence/05-why-constructions-work-and-loci.md#7-a-locus-is-the-complete-set-of-solutions) is a circle boundary. |
| PA < r | “PA is less than r” | Strictly inside the positive-radius circle; boundary excluded. |
| PA ≤ r | “PA is less than or equal to r” | Inside or on the boundary; the complete disk. |

C04's **E-CX1**, **E-CX2** and **E-CX3** identify [accepted existence facts](../chapters/congruence/04-straightedge-and-compass-constructions.md#2-state-the-existence-facts-we-use) for circle intersections, circles cutting lines and forward angle rays. They have a different role from the proved congruence criteria. In that chapter r/s are positive radii, d is a positive centre separation and α/β are positive base-angle readings. The radius difference means the larger minus the smaller; it is not a signed distance.

The [strict triangle inequalities](../chapters/congruence/05-why-constructions-work-and-loci.md#5-existence-and-uniqueness-for-triangle-constructions) require **each** side to be shorter than the sum of the other two. Equality is the flat boundary case. A perpendicular-distance statement about a line uses the [foot](../chapters/congruence/04-straightedge-and-compass-constructions.md#perpendicular-foot), not an arbitrary endpoint or sloping segment.

<a id="plane-measurement-symbols"></a>
## Plane measurement, roots and circle formulas

| Notation | Read it as | Meaning and conditions |
| --- | --- | --- |
| b, h | “base; height” | A chosen base length and its corresponding [perpendicular height](../chapters/measurement/01-area-by-rearrangement.md#1-choose-a-base-then-find-its-perpendicular-height). |
| A_triangle; $A_{\triangle}$ | “area of the triangle” | A subscript identifies the region; it does not multiply the area. |
| $\sqrt{u}$; √u | “the square root of u” | The [principal non-negative root](../chapters/measurement/02-pythagoras-and-its-converse.md#1-refresher-squares-roots-and-exact-lengths), for u ≥ 0. |
| a² + b² = c² | “a squared plus b squared equals c squared” | [Pythagoras](../chapters/measurement/02-pythagoras-and-its-converse.md#2-the-right-triangle-relationship), with a/b the perpendicular legs and c the hypotenuse. The converse requires its own proof. |
| π | “pi”, pronounced “pie” | The accepted universal circumference-to-diameter ratio, approximately 3.14159265. |
| r, d, C | “radius; diameter; circumference” | Length quantities in M03, with d = 2r and C = 2πr. Here C is not a vertex label. |
| θ | “theta” | The **numerical degree reading** of the intended central angle in M03. The angle measure is θ°. |
| θ/360 | “theta divided by three hundred sixty” | A dimensionless fraction of a full turn when θ is that degree reading. |
| L | “arc length” | The length of the specified arc, distinct from the complete sector perimeter. |
| R > r > 0 | “R greater than r greater than zero” | Outer and inner radii in an annulus; both positive and unequal. |

In [M02](../chapters/measurement/02-pythagoras-and-its-converse.md#1-refresher-squares-roots-and-exact-lengths), **√52 = 2√13 ≈ 7.21** separates an exact expression from a rounded decimal. Both signs solve x² = 52 as an algebraic equation, but a positive length uses its positive root. The root does not distribute over a sum.

In [M03](../chapters/measurement/03-measuring-circles.md#4-arcs-and-sectors), **L = (θ/360)2πr** is a length, while **A = (θ/360)πr²** is an area. For 0 < θ < 360 the sector perimeter is L + 2r; at a full turn the radii are internal, so the disk boundary is C alone. This chapter's θ/360 formulas use degrees; no radian convention is implicit.

**E-MC1–E-MC3** identify the accepted [universal circle ratio](../chapters/measurement/03-measuring-circles.md#2-circumference-and-π), [polygon limiting facts](../chapters/measurement/03-measuring-circles.md#3-disk-area-a-polygon-explanation-with-explicit-limiting-facts), and [arc-length/angle-continuity facts](../chapters/measurement/03-measuring-circles.md#4-arcs-and-sectors). The limit discussion motivates and derives the formulas under those stated facts; a finite approximation is not an exact disk.

<a id="solid-symbols"></a>
## Solid measurement and cubic units

| Notation | Read it as | Meaning and conditions |
| --- | --- | --- |
| V | “volume” | Occupied three-dimensional space in M04–M05; in other contexts V may label an apex or count vertices, so read the stated meaning. |
| S | “surface area” | The area of the exposed boundary specified by the problem. |
| B, p, h | “base area; base perimeter; height” | In right-prism formulas B has square units, p/h have length units, and h is the perpendicular base-plane separation. |
| V = Bh | “volume equals base area times height” | Proved for right prisms in [M04](../chapters/measurement/04-solids-nets-and-prisms.md#7-right-prism-surface-area-and-volume). |
| S = 2B + ph | “surface area equals twice base area plus perimeter times height” | Closed right prism. Omit only those bases actually absent from the exposed surface. |
| s³ | “s cubed” | s × s × s; cube volume when s is the edge length. |
| cm³, m³ | “cubic centimetres; cubic metres” | Volume units, not length or area units. The length conversion factor is cubed. |
| L, mL | “litres; millilitres” | Capacity units: 1 L = 1 dm³; 1 mL = 1 cm³. Upper-case L in M03 instead denoted arc length. |
| l | “ell”, meaning lower-case L | Slant height in M05. This is a length variable, distinct from the looped line label ℓ. For a pyramid it is a face altitude; for a right cone it is apex-to-rim length. |
| θ = 360r/l | “theta equals three hundred sixty times radius divided by slant height” | The numerical degree reading of a right cone's development sector. Its sector radius is l, not r. |

Dimensions check the formulas: Bh is volume, while ph and πrl are areas. **1 m = 100 cm**, **1 m² = 10 000 cm²** and **1 m³ = 1 000 000 cm³** use different powers of the length factor. A [capacity](../chapters/measurement/04-solids-nets-and-prisms.md#8-capacity-measures-the-usable-interior) calculation uses the usable interior, not automatically the outside bounding dimensions.

**E-S1** records accepted [spatial perpendicular/parallel facts](../chapters/measurement/04-solids-nets-and-prisms.md#accepted-elementary-spatial-facts-e-s1). **E-V1** is the accepted real-length extension of the cuboid grid formula. **E-V2** is Cavalieri's cross-section comparison and **E-V3** the accepted pyramid/cone volume factor; **E-SM1** records surface developments and **E-SM2** the accepted sphere formulas. [M05](../chapters/measurement/05-cylinders-pyramids-cones-and-spheres.md#1-state-the-additional-measurement-facts) keeps these roles explicit.

<a id="similarity-symbols"></a>
## Similarity, scale and proportional division

| Notation | Read it as | Meaning and conditions |
| --- | --- | --- |
| F ∼ G | “F is similar to G” | An exact whole-figure match by the [allowed similarity operations](../chapters/similarity/01-similarity-and-enlargement.md#4-similarity-is-a-whole-figure-relationship); not approximate equality ≈ or congruence ≅. |
| ABC ∼ QRP | “triangle ABC is similar to triangle QRP” | A ↔ Q, B ↔ R, C ↔ P; vertex order fixes corresponding angles and side ratios. |
| k > 0 | “positive scale factor k” | Image/original length ratio in the declared direction. Its reverse is 1/k. The letter k here is a number, not a line label. |
| OP′ = kOP | “O P prime equals k times O P” | The centre-to-point condition for a positive dilation, with P′ on the same ray from O. |
| a : b | “a to b” | A ratio; after common-unit conversion it has quotient a/b. A division m : n has total m + n ratio parts. |
| [XYZ] | “area of triangle XYZ” | Local area notation in [L-S01-01](../chapters/similarity/01-similarity-and-enlargement.md#2-a-supporting-parallel-cut-lemma-proved-before-similarity), not a segment or a length. |
| t; t/(1 − t) | “whole-side fraction; first-part-to-remainder ratio” | For 0 < t < 1, an interior parallel cut has AD/AB = t but AD/DB = t/(1 − t). |
| q/(1 + q) | “q divided by one plus q” | Converts AD/DB = q > 0 into the whole fraction AD/AB. |
| Aᵢ, Bᵢ, Xᵢ | “A sub i; B sub i; X sub i” | A subscript selects an indexed point. In S02 i selects one of the numbered cuts or auxiliary steps; it is not a multiplication. |

**AA** means angle–angle: two matching triangle angle pairs suffice. **SAS similarity** means two proportional side pairs with their included angle equal; **SSS similarity** means three proportional side pairs. Each is proved, rather than borrowed from its congruence counterpart without scaling. [S02's right-triangle test](../chapters/similarity/02-similarity-criteria-and-parallel-division.md#theorem-t-s02-03--proportional-hypotenuse-and-leg-suffice-for-right-triangles) uses proportional hypotenuse/leg data plus the known right angles, then rescales to apply RHS congruence.

In a [parallel ray fan](../chapters/similarity/02-similarity-criteria-and-parallel-division.md#4-three-parallels-across-a-ray-fan), q = OB₃/OA₃ is a constant comparison between the two rays. In the converse section q instead names AD/DB. These are local uses with stated meanings, not a requirement that one q value govern unrelated problems. A [1 : 50 drawing scale](../chapters/similarity/01-similarity-and-enlargement.md#6-reverse-and-combine-similarities) compares drawing/actual lengths in matching units.

The proof order is **area lemma → dilation properties → AA → further criteria and division theorems**. No new similarity axiom is accepted in S01–S02. The [theorem register](theorems.md) records the earlier Euclidean, area and congruence facts used in that derivation.

## Midpoints, medians and measure factors

| Notation | Meaning and conditions |
| --- | --- |
| D, E, F; G in S03 | In the centroid sections D, E, F are the midpoints opposite A, B, C; G is the centroid. These labels are reset after the first section's midpoint configuration. |
| GDE ∼ GAB | Ordered crossed-triangle match G ↔ G, D ↔ A, E ↔ B in the [centroid proof](../chapters/similarity/03-midpoints-medians-and-right-triangles.md#2-why-the-medians-meet). |
| a, b, c; p, q, h | In the [right-altitude section](../chapters/similarity/03-midpoints-medians-and-right-triangles.md#4-the-altitude-to-a-right-triangles-hypotenuse), a = BC, b = CA, c = AB, p = AH, q = HB, h = CH; C is right and c = p + q. |
| k²; k³ | The square and cube of the positive length factor k; corresponding area and volume factors in [S04](../chapters/similarity/04-length-area-and-volume-scale.md#7-surface-area-and-volume-factors). |
| ∛u; $\sqrt[3]{u}$ | The [positive cube root](../chapters/similarity/04-length-area-and-volume-scale.md#positive-cube-root) for u > 0; unlike √u, it undoes cubing. |
| t²B | A pyramid/cone section area at apex-to-section fraction t of the full height; B is base area. Here 0 ≤ t ≤ 1. |
| z; x in the hemisphere proof | z is height **above the base plane**, x the section radius; x² + z² = r². This height convention differs from t measured from a pyramid's apex. |
| T₁, T₂, T₃; A₁, B₁, C₁ | Subscripts identify the three tetrahedra and upper prism vertices in [the volume proof](../chapters/similarity/04-length-area-and-volume-scale.md#theorem-t-s04-04--pyramid-and-cone-volume-bh3). They are labels, not multiplication. |
| 1 : n | [Drawing/model length to actual corresponding length](../chapters/similarity/04-length-area-and-volume-scale.md#8-scale-drawings-models-and-units), using the same unit. Actual/model area and volume ratios are n² and n³ when similarity holds. |

The four-vertex notation [A,B,C,A₁] in S04 names a tetrahedral solid. The three-vertex notation [XYZ] in S01–S03 denotes a triangle's area. The local explanation determines which is intended; neither notation asserts that a drawing is to scale.

## Transformation rules and composition

| Notation | Read it as | Meaning and conditions |
| --- | --- | --- |
| f(P) = P′ | “f of P equals P prime” | P′ is the image point assigned by transformation f. f is a rule, not a multiplier. |
| A ↦ B | “A maps to B” | A prescribed point-image pair; unlike the ray notation $\overrightarrow{AB}$, it describes a mapping. |
| I; I(P) = P | “identity; identity fixes P” | The transformation fixing every point. |
| Sℓ; $S_\ell$; Sₘ; $S_m$ | “reflection in ell; reflection in m” | The line subscript identifies the mirror. SVG line labels use ℓ and mathematical italic 𝑚, with actual Unicode glyphs. |
| R(O, 60° CCW) | “rotation about O by sixty degrees counterclockwise” | Centre, turn size and sense together specify the motion. CW means clockwise. |
| g ∘ f | “g composed with f” | f acts first: (g ∘ f)(P) = g(f(P)). The symbol ∘ is composition, not multiplication. |
| f⁻¹ | “inverse f” | The rule undoing bijection f. It is not 1/f or a negative distance. |
| f² | “f composed with itself” | Two successive applications, not squaring a point or a length. |
| P₁, P₂ | “P sub one, P sub two” | Intermediate and final images in the declared sequence. Their meanings are local to that sequence. |
| f(S) = S | “the image of set S is S” | S is invariant as a set; its individual points need not be fixed. |
| s; −s; s + 2d | Signed ruler positions | In the [parallel-mirror proof](../chapters/transformations/02-composing-transformations.md#4-two-parallel-mirrors-produce-a-translation), zero is on the first mirror and positive direction is toward the second. d > 0 is their perpendicular separation. |
| α; θ; 2θ − α | Turn bearings in degrees | In the [intersecting-mirror proof](../chapters/transformations/02-composing-transformations.md#5-two-intersecting-mirrors-produce-a-rotation), CCW is positive, CW negative; bearings differing by 360° name the same ray. Ordinary smaller angle sizes remain non-negative. |

Equality of transformations means equality of their image rules **at every point**. [Three non-collinear agreements](../chapters/transformations/02-composing-transformations.md#8-when-three-point-pairs-determine-the-whole-isometry) determine a rule only when the compared transformations are already known isometries. A fixed point condition f(P) = P is different from an invariant length, invariant area or invariant set.

## Similarity compositions, symmetry and tiling

| Notation | Meaning and conditions |
| --- | --- |
| D(O, k); $D_{O,k}$ | Positive dilation about O with k > 0. O is part of the rule, not recoverable from the factor alone. |
| F(O) | The image of a dilation centre under isometry F. In F ∘ D(O, k) = D(F(O), k) ∘ F, the centre moves when the order changes. |
| H = f ∘ D(O, 1/k) | The isometry obtained by first removing f's length factor; f = H ∘ D(O, k). The chosen O need not be fixed by f. |
| n; θ in symmetry counts | n is a regular polygon's number of sides; θ = 360°/n is its least positive symmetry turn. Rotational order counts identity once. |
| α; n; q in regular tilings | α = (n − 2)180°/n is a regular n-gon's corner angle, and q is the integer number of whole corners at a vertex. The condition is qα = 360°. |
| L; x in corner cutting | Original square-grid side L and positive cut leg x, chosen with L = (2 + √2)x. Each new square/octagon edge has length √2x. |

In [X04](../chapters/transformations/04-symmetry-patterns-and-tessellations.md#1-symmetry-is-equality-of-the-complete-figure-and-its-image), f(S) = S includes any markings explicitly belonging to the figure. Reference letters on a diagram do not constrain its symmetry unless declared permanent labels. A finite cropped image and its stated infinite continuation are different objects; the continuation rule supplies the pattern beyond the crop.

## Coordinates, signed changes, distance and midpoint

| Notation | Read it as | Meaning and conditions |
| --- | --- | --- |
| P(x, y); P(x; y) | “P with coordinates x, y” | First horizontal, then vertical signed position. The book uses a comma separator and decimal points; the semicolon is a common alternative. Coordinates are numerical values in a declared common length unit. |
| O(0, 0) | “origin O at zero, zero” | O is the point name; 0 is a number. The origin lies on both axes and in no quadrant. |
| x₁, y₁; x₂, y₂ | “x sub one, y sub one; x sub two, y sub two” | Coordinate entries of the first and second points, not products or powers. |
| Δx = x₂ − x₁; Δy = y₂ − y₁ | “delta x; delta y” | Signed changes from the first point to the second. Reverse endpoint order negates both. Δ is a capital Greek delta. |
| $\lvert s\rvert$ | “absolute value of s” | The non-negative distance of signed position s from zero. See [the definition](../chapters/coordinates/01-the-cartesian-plane.md#absolute-value). |
| (−3)²; −3² | “the square of negative three; negative the square of three” | Parentheses give 9 in the first case; the second gives −9 under the ordinary order of operations. |
| AB² = (Δx)² + (Δy)² | “squared distance equals the sum of squared changes” | Follows from Pythagoras with perpendicular axes and calibrated common units. AB is the non-negative square root, including zero for coincident points. |
| M((x₁ + x₂)/2, (y₁ + y₂)/2) | “midpoint M at the coordinate averages” | Each complete coordinate sum is divided by 2. The geometric theorem assumes distinct endpoints; coincident entries return their common point. |
| B(2m − x₁, 2n − y₁) | “the recovered other endpoint” | For A(x₁, y₁) and supplied midpoint M(m, n), obtained by rearranging the two averages. |
| y² = 9; √9 | “y squared equals nine; square root of nine” | The equation has y = 3 and y = −3; the principal root √9 is 3. A negative coordinate does not imply a negative distance. |

Absolute-value bars differ from the parallel symbol ∥. SVG axes use mathematical italic 𝑥 and 𝑦; labels x₁ and x₂ in equations index coordinates. A grid may use unequal display spacings while its labelled coordinates still measure the same physical length unit. Restore physical differences before applying the [distance formula](../chapters/coordinates/02-distance-and-midpoint.md#2-derive-distance-from-pythagoras).

## Lines, quadratics and circle equations

| Notation | Meaning and conditions |
| --- | --- |
| m = Δy/Δx | Slope/gradient with Δx ≠ 0. Vertical lines have undefined slope; coincident points do not determine a unique line. m is a ratio, not a degree measure. |
| y − b = m(x − a) | Point-slope form through the supplied point (a, b). |
| y = mx + c | Slope-intercept form: c is the y-intercept value. Other texts may use b for that intercept. |
| ax + by = d | General line form with a and b not both zero; these letters now name coefficients. Vertical lines have b = 0. |
| ⇔ | Equivalent conditions: every solution of either side satisfies the other. Non-zero divisions and substitutions must retain the stated domains. |
| au² + bu + c = 0 | Quadratic in u when a ≠ 0. Here a, b, c are coefficients, unrelated to the point coordinates used in point-slope form. |
| Δ = b² − 4ac | The quadratic discriminant, one scalar. This Δ has a different role from coordinate differences Δx and Δy. Positive/zero/negative values give two/one/no distinct real roots. |
| ± | Both sign choices, calculated separately. A coordinate may have either sign while a distance remains non-negative. |
| C(h, k); r > 0 | Circle centre and positive radius. The equation is (x − h)² + (y − k)² = r². In this role k is a coordinate, not a dilation factor. |
| x² + y² + Dx + Ey + F = 0 | Expanded circle-candidate equation. D, E, F are coefficients; completing squares gives centre (−D/2, −E/2) and right side s = D²/4 + E²/4 − F. Positive s gives radius √s; zero/negative cases are not positive-radius circles. |
| d = CH | Perpendicular centre-to-line distance in the contact-count proof. The foot H may coincide with C; d is then zero. |
| T(p, q) | A stated circle point at which a tangent is sought. Membership is required before applying the tangent equation. |
| (p − h)(x − p) + (q − k)(y − q) = 0 | Tangent equation derived from the perpendicular radius, with vertical/horizontal cases included. For an origin circle it is px + qy = r². |

Two linear equations may be different strings but have the same graph. Likewise subtracting two circle equations supplies a line condition while retaining an original circle equation. A cancellation to 0 = 0 does not remove that remaining geometric condition. The named [secant/tangent definitions](../chapters/coordinates/04-circle-equations.md#5-tangency-is-one-point-contact-with-a-proved-radius-test) concern a complete infinite line, not just a drawn segment.

## Coordinate motion and proof conventions

| Notation | Meaning and conditions |
| --- | --- |
| P(x, y) → P′(x′, y′) | Original and image point/coordinates; a prime marks an image here, not a derivative. |
| $x_A$, $y_A$; $x_H$, $y_H$ | Horizontal/vertical coordinates of the named point. The subscript is a point name, not a multiplication. |
| Translation by (a, b) | Signed changes: x′ = x + a, y′ = y + b. The pair describes displacement, not an absolute point position. |
| H(h, k); λ > 0 | Chosen centre and positive scale factor “lambda”; k is a coordinate in this context. D(H, λ) sends (x, y) to (h + λ(x − h), k + λ(y − k)). |
| b > 0, v > 0, u any real | General triangle/parallelogram frame in [K05](../chapters/coordinates/05-coordinate-proofs-and-transformation-rules.md#1-choose-a-frame-not-extra-geometry). The apex/offset need not project inside the base. |
| t; AP : PB | A fraction 0 ≤ t ≤ 1 from A to B gives $P((1-t)x_A+tx_B,\,(1-t)y_A+ty_B)$. For interior P the part ratio is t : (1 − t), not simply t. |
| x, y written in terms of x′, y′ | Express the old coordinates using an invertible rule's inverse; for translation (a, b), x = x′ − a and y = y′ − b. Substitute these into the original locus equation to find its image. |

[K05's derivations](../chapters/coordinates/05-coordinate-proofs-and-transformation-rules.md#2-derive-rigid-motion-rules-from-their-point-definitions) explain the signs and centres. Its centroid calculation uses ordinary arithmetic separately on coordinate numbers; no vector arithmetic is assumed. [T03 derives arbitrary-angle rotations](../chapters/trigonometry/03-exact-values-and-identities.md#5-double-angles-and-equations) after proving compound identities independently.

## Chords and circle-angle readings

| Notation or phrase | Meaning and conditions |
| --- | --- |
| r, c, h = c/2, d | In [O01](../chapters/circles/01-chords-and-the-centre.md#3-a-single-relation-connects-radius-chord-and-distance), radius, whole chord, half-chord and perpendicular centre-to-chord distance; r > 0, 0 < c ≤ 2r, 0 ≤ d < r. Elsewhere d can mean diameter; name its role locally. |
| $\widehat{AXB}$ | Arc from A through X to B; the intermediate circle point selects the route. Degree measure and length are different quantities. |
| α, β | “Alpha” and “beta”; in [O02](../chapters/circles/02-angles-subtended-by-arcs-and-chords.md#1-name-the-endpoints-vertex-and-arc), intercepted-arc degree measure and inscribed-angle measure, with α = 2β. |
| ∠APB | Interior angle at P, with 0° < its measure < 180° for three distinct circle points. It intercepts the arc AB not containing P. |
| Reflex central angle AOB | The >180° reading along a major arc; use it when that is the intercepted arc. Plain ∠AOB normally selects the non-reflex reading. |
| c₁, c₂; d₁, d₂ | Subscripts identify two chord lengths/distances, rather than powers. Equality/order comparisons require a common radius. |

“Angles in the same segment” requires a common known circle and common chord endpoints, with angle vertices on the same open arc. It does not mean any two angles appearing inside a curved region. [O02](../chapters/circles/02-angles-subtended-by-arcs-and-chords.md#4-angles-in-the-same-segment) distinguishes a circular segment from a straight line segment.

## Cyclic order and tangent rays

| Notation or phrase | Meaning and conditions |
| --- | --- |
| Cyclic ABCD | Four distinct circle vertices in circular boundary order; the quadrilateral is simple and convex. A crossed reordering has different angles. |
| A–B–E | Collinear order, with E beyond B on the extension of AB; ∠EBC is then exterior to convex ABCD. |
| P′ in O03 | Reflection of P across AB. The prime names an image point; the reflected-circle proof distinguishes it from a fourth arbitrary point Q. |
| PA = PB | In the external-tangent setting, equality of finite tangent lengths from the **same** P, not lengths of infinite lines or equality with the radius. |
| θ, φ | “Theta” and “phi”; in O04 Figure 3, non-reflex central contact-angle measure and tangent-angle measure, with θ + φ = 180°. |
| AT as a ray; line AT | A and T specify the chosen ray for an angle, or its complete supporting line when testing tangency. ∠TAB uses the ray AT, so reversing it changes the reading to its supplement. |
| Opposite sides of AB | A half-plane condition relative to the complete **chord line** AB. In the [tangent–chord theorem/converse](../chapters/circles/04-tangents.md#4-the-tangentchord-theorem-choose-the-ray), the tangent-ray point T and inscribed-angle vertex C must lie on opposite sides. |

[O03](../chapters/circles/03-cyclic-quadrilaterals.md#3-prove-the-angle-tests-before-using-them) uses same-side **equal** viewing angles or opposite-side **supplementary** viewing angles to establish a common circle. [O04](../chapters/circles/04-tangents.md#5-an-angle-test-for-tangency) distinguishes testing a candidate line from using a tangent already given.

## Circle products and signed power

| Notation | Meaning and conditions |
| --- | --- |
| $PA\cdot PB$ | Multiplication of lengths, with squared-length units. Inside P it uses two chord portions; with P–A–B outside it uses near and whole far distances. |
| P–A–B; PB = PA + AB | External secant order. AB is the interior chord, while PB starts at P and ends at the far point B. |
| $\operatorname{Pow}_{\Gamma}(P)$ | “Power of P relative to gamma”; Γ names the circle. Defined as OP² − r², so negative inside, zero on the circle and positive outside. Ordinary inside products equal **minus power**. |
| D′ in the product converse | The constructed other intersection of a line with a known circumcircle; equality of positive distances on the same ray proves D′ = D. |
| OM · OP = r² | Contact-chord formula for external P, with M the midpoint of its two-contact chord and O–M–P. It implies 0 < OM < r. |
| x, y, z, w in a tangential quadrilateral | Four positive vertex-based tangent lengths, each paired only with the other tangent from the same vertex. They need not all be equal. |

The [power convention](../chapters/circles/05-products-and-power-of-a-point.md#4-one-signed-quantity-unifies-the-products) is signed without assigning negative values to ordinary segment lengths. At a point on the circle, power zero is a separate boundary case, not a licence to use external formulas with undefined tangent directions.

## Trigonometric input and inverse notation

sin θ, cos θ and tan θ are function values, with tan θ = sin θ/cos θ only when cos θ ≠ 0. The point on the unit circle is (cos θ, sin θ). [T01](../chapters/trigonometry/01-right-triangle-trigonometry.md#3-recover-an-acute-angle) distinguishes sin⁻¹ from 1/sin; [T02](../chapters/trigonometry/02-unit-circle-and-directed-angles.md#4-an-inverse-reading-is-one-answer-not-all-answers) gives principal inverse ranges and interval-solution rules. DEG and RAD select different angle units. In θ + 360°n or θ + 180°n, n is any integer. Square brackets include interval endpoints; a parenthesis excludes that endpoint. Radians, in the optional bridge, use θ_rad = πθ_deg/180.

## Exact identities and general triangles

sin²θ means (sin θ)². Sec, csc and cot are reciprocal functions with stated domains, not inverse angle readings. [T03](../chapters/trigonometry/03-exact-values-and-identities.md#4-compound-angles-from-a-preserved-chord-length) uses α and β as real angle inputs. For [T04](../chapters/trigonometry/04-general-triangle-rules.md#1-fix-the-correspondence), a, b, c are opposite A, B, C, K is triangle area and R circumradius. SSA branch subscripts keep each complete angle/side tuple together; values from different branches cannot be mixed.

## Bearings and bounded models

A bearing β is clockwise from north in [000°, 360°), while a standard angle is counterclockwise from east. Horizontal components are E = d sin β and N = d cos β; signs select the quadrant before using an inverse tangent. Elevation/depression use the observer's horizontal in a vertical plane. [T05](../chapters/trigonometry/05-bearings-heights-and-spatial-geometry.md#4-measurement-bounds-are-model-assumptions) uses inequalities as guaranteed model enclosures, with lower bounds rounded down and upper bounds up.

## Logical and synthesis notation

∀ means for every; ∃ means there exists; ¬ means not; ⇒ denotes implication. [P01](../chapters/synthesis/01-further-proof-methods.md#2-direct-proof-and-contrapositive) treats P/Q as statements when using logical formulas, rather than point names. In [P02](../chapters/synthesis/02-integrated-proof-workshop.md#2-construct-an-incircle-with-all-three-existence-tasks), r is inradius, R circumradius, s semiperimeter and K area: K = rs and R = abc/(4K). A logical inverse, an inverse function and an inverse transformation are different uses of the word inverse.

## Modelling and optional extensions

[P03](../chapters/synthesis/03-loci-design-and-modelling.md#1-state-the-model-and-the-decision) distinguishes a feasible candidate from an optimal one for a specified objective. Physical drawing scale does not automatically survive screen resizing. [P04](../chapters/synthesis/04-cumulative-assessments-and-onward-study.md#6-optional-onward-study--vectors) optionally uses bold vector letters, components (u₁,u₂), magnitude |u| and scalar dot product u · v. In the Euler extension, V, E, F count graph/polyhedron vertices, edges and faces, with the planar outer face included. These uses are local and distinct from vertex labels or triangle-area symbols.

## Section-area profiles and thin-layer sums

[M05](../chapters/measurement/05-cylinders-pyramids-cones-and-spheres.md#section-area-profile) introduces $A(z)$, read “area at height z”, and $A_1(z),A_2(z)$ to distinguish solids. Its [optional slicing argument](../chapters/measurement/05-cylinders-pyramids-cones-and-spheres.md#cavalieris-principle) explains interval thickness $\Delta z=h/n$, sample-height index $i$, summation $\sum_{i=1}^{n}$ and an approximation sequence $S_n$. A slice has area; a layer has thickness and volume. S04 uses apex fraction $t=1-z/h$, so the same pyramid profile can be written $t^2B$ or $B(1-z/h)^2$.

## Arc measures in the circle-angle toolkit

[O02](../chapters/circles/02-angles-subtended-by-arcs-and-chords.md#central-inscribed-and-inside-distinguish-the-vertex) reads $m\angle APB$ as an angle measure and $m\widehat{AB}$ as the degree measure of a **specified** arc. $\widehat{ACB}$ names the arc from A to B through C. Distinguish degrees from arc length. At an [inside chord crossing](../chapters/circles/02-angles-subtended-by-arcs-and-chords.md#6-two-chords-intersect-strictly-inside-the-circle), use the sum of the two opposite intercepted arc measures. For [outside secant/tangent angles](../chapters/circles/04-tangents.md#9-choose-the-rule-from-the-vertex-and-arms), use far minus near, with ray and point orders stated. A major arc must not be silently replaced by its minor counterpart.
