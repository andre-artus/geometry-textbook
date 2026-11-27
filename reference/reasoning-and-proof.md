# Reasoning and proof

[Home](../README.md) · [Definitions](definitions.md) · [First lesson](../chapters/foundations/01-points-lines-segments-rays.md)

Geometry asks you to explain why an answer follows. This reference starts with the objects in F01. [F04: mathematical statements and reasoning](../chapters/foundations/04-mathematical-statements-and-reasoning.md) develops definitions, axioms, implications, converses and direct proof. [P01](../chapters/synthesis/01-further-proof-methods.md) develops contrapositive, contradiction, cases and existence/uniqueness audits.

<a id="claim"></a>
## Claims and their conditions

> **Definition — claim.** A claim is a statement that can be judged true or false once its meaning and conditions are clear.

“A segment has two endpoints” is a claim that follows directly from our [definition of a segment](../chapters/foundations/01-points-lines-segments-rays.md#line-segment). “This picture is attractive” is a personal judgement rather than the kind of mathematical claim we will prove here.

Read conditions carefully. “For every pair of distinct points” excludes choosing the same point twice. “There is at least one” asks for an example, whereas “every” asks about all the allowed cases.

## What can support a claim?

- **A definition** tells us how a word is being used. A segment has two endpoints because that is part of its definition.
- **Given information** supplies facts for a particular problem. If a question states that AB is 4 cm, use that value even when the displayed picture is smaller.
- **An accepted foundation** is a starting rule for the geometry. In F01 we accept that two distinct points determine exactly one straight line.
- **An established result** is a statement already justified using the foundations and earlier results. We will link to such results as they are proved.

Looking at a picture can help you find an idea. Its appearance alone cannot establish an unmarked equality or an exact angle. A drawing on paper is a representation of the mathematical objects, not the objects themselves.

<a id="counterexample"></a>
## Counterexamples

> **Definition — counterexample.** A counterexample is an allowed case in which a claim about every allowed case fails.

Consider: “Every straight geometric object has two endpoints.” A [ray](../chapters/foundations/01-points-lines-segments-rays.md#ray) has one endpoint, so a ray is a counterexample. The original claim is false. A segment that does have two endpoints cannot rescue the universal claim.

One counterexample disproves an “every” claim. Many successful examples do not by themselves prove such a claim if unexamined cases remain.

<a id="proof"></a>
## Proofs

> **Definition — proof.** A proof is a logical argument that establishes a claim for all cases covered by its stated conditions, using definitions, given information, accepted foundations and results already established.

A proof may be a short paragraph, a carefully explained diagram or a sequence of statements with reasons. Its job is to make the reasoning checkable.

### A first proof by listing all possibilities

**Claim.** Exactly three different segments have both endpoints chosen from three distinct points A, B and C, with no segment using the same point twice.

**Argument.** The pairs containing A are A with B and A with C. The only pair not containing A is B with C. This lists every possible pair once. Each pair determines a segment, so the segments are $\overline{AB}$, $\overline{AC}$ and $\overline{BC}$: exactly three. Reversing a pair does not give a new segment.

This argument uses the accepted fact that two distinct points determine a unique line, and the definition of a segment as the part between the endpoints. The count still works if the three points lie on one line: the segments may overlap, but their endpoint pairs are different.

### Why examples can be enough in this particular argument

The argument does more than show three examples. It explains why no other allowed endpoint pair exists. A complete finite list can prove a finite claim. A list that omits possible cases cannot.

## A habit to practise

Before accepting your answer, ask:

1. What am I trying to establish?
2. What information and definitions may I use?
3. Why does each step follow?
4. Have I covered every case the question allows?
5. Am I using the picture to understand the question, or treating its appearance as an unstated fact?

## Continue with the reasoning chapter

- [Definitions, axioms, conjectures and theorems](../chapters/foundations/04-mathematical-statements-and-reasoning.md#2-definitions-foundations-and-results): distinguish a starting rule from a result that needs proof.
- [Implication and converse](../chapters/foundations/04-mathematical-statements-and-reasoning.md#3-if-then-and-the-converse): identify the justified direction of an argument.
- [Necessary and sufficient conditions](../chapters/foundations/04-mathematical-statements-and-reasoning.md#4-necessary-sufficient-and-if-and-only-if): distinguish a requirement from a guarantee.
- [Direct proof](../chapters/foundations/04-mathematical-statements-and-reasoning.md#6-write-a-direct-proof): follow a complete argument that every square is a rhombus.
- [Theorem register](theorems.md): locate statements, proofs and their dependencies as the book grows.

## Reasoning about measurement

[F05's perimeter derivation](../chapters/foundations/05-length-and-perimeter.md#result-t-f05-01--perimeter-of-a-rectangle) states the geometric fact it accepts before doing the arithmetic. [F06's area proof](../chapters/foundations/06-area-and-square-units.md#result-t-f06-01--rectangle-area-from-a-finite-grid) explains exactly which lengths its finite grid covers, and identifies the accepted extension beyond that argument. A clear derivation distinguishes its starting model from what the argument establishes.

The [whole-number rectangle investigation](../solutions/foundations/06-area-and-square-units.md) gives another example of a complete finite list. Its maximum-area conclusion is proved for the stated whole-number domain; the finite list alone does not establish a claim about every possible real side length.

## Forward rules and converse tests

[A01](../chapters/angles/01-angles-at-a-point-and-on-a-line.md#theorem-t-a01-03--vertically-opposite-angles-have-equal-measures) derives vertical-angle equality from two straight-line sums. [A02](../chapters/angles/02-parallel-lines-and-transversals.md#5-prove-parallelism-using-converses) distinguishes using parallelism to deduce angle relationships from using suitable angle data to establish parallelism. Its converse proofs begin with local crossing facts and the explicitly accepted corresponding-angle criterion; they do not assume the parallelism being established.

## Auxiliary constructions and the scope of a proof

[A03's triangle-sum proof](../chapters/angles/03-triangle-angle-theorems.md#2-prove-the-triangle-angle-sum) adds a parallel through a vertex, justifies its existence with E-P1, and then uses the established angle rules. An added line must have a reason to exist and a reason for any claimed property.

[A04](../chapters/angles/04-quadrilateral-and-polygon-angles.md#a-supporting-geometric-fact-stated-separately) separates a direct convex fan proof from the general concave extension. It accepts triangulation existence as a supporting geometric fact while proving the count and angle-sum consequence. Knowing the count for a partition is a different task from proving that such a partition always exists.

## Congruence, proof order and circularity

[C01](../chapters/congruence/01-congruence-and-correspondence.md#the-corresponding-parts-principle) introduces a crucial order: establish congruence under a specified correspondence, then infer equality of corresponding parts. Using the desired equality as an unsupported premise in the congruence argument would be circular.

[C02](../chapters/congruence/02-triangle-congruence-criteria.md#2-sas-is-our-accepted-congruence-foundation) explicitly accepts SAS and proves an isosceles supporting lemma from it **before** using that lemma to prove SSS. ASA uses the stated placement facts; AAS follows from the third-angle theorem; RHS uses the lemma and AAS. The SSS argument also separates inside, outside and endpoint cases, so a degenerate auxiliary triangle is never used as an ordinary triangle.

[C03](../chapters/congruence/03-triangle-and-quadrilateral-proofs.md#theorem-t-c03-03--parallelogram-opposite-sides-and-angles-are-equal-adjacent-angles-are-supplementary) now supplies the rectangle opposite-side proof deferred in F05, using parallel lines and ASA rather than assuming that side equality. It also proves the common alternative rectangle and rhombus descriptions, including why a simple four-equal-sided quadrilateral is a parallelogram.

## Properties, tests and counterexamples

A property follows from family membership. A test gives sufficient conditions for that membership. Each converse needs proof and retains all its stated hypotheses. For example, [equal diagonals characterise rectangles **within parallelograms**](../chapters/congruence/03-triangle-and-quadrilateral-proofs.md#6-rectangle-diagonals-property-and-converse). The [kite counterexample](../chapters/congruence/03-triangle-and-quadrilateral-proofs.md#8-a-kite-has-a-different-bisection-pattern) has equal, perpendicular diagonals yet fails to be a square because one diagonal is not bisected.

Likewise [C02's SSA example](../chapters/congruence/02-triangle-congruence-criteria.md#7-why-aaa-and-general-ssa-fail) disproves general SSA sufficiency with exact angle data. One valid counterexample defeats a universal claim; it does not say every SSA data set has two solutions. The [further proof methods in P01](../chapters/synthesis/01-further-proof-methods.md) extend the same habit: identify what is known, check every hypothesis and explain each implication.

## Construction proofs and complete loci

[C04](../chapters/congruence/04-straightedge-and-compass-constructions.md#2-state-the-existence-facts-we-use) states the tool model and the circle/ray intersection facts it accepts. [C05](../chapters/congruence/05-why-constructions-work-and-loci.md#5-existence-and-uniqueness-for-triangle-constructions) separates **existence**, **correctness** and **uniqueness**. SSS proves that matching existing triangles are congruent; the accepted circle-intersection classification supplies existence for admissible lengths. The doubled-base construction supplies the RHS existence test without using the later Pythagorean theorem.

A [locus proof](../chapters/congruence/05-why-constructions-work-and-loci.md#2-equal-distances-from-two-points) needs both inclusions: every proposed point satisfies the condition, and every point satisfying the condition has been included. The midpoint case must be handled without using a collapsed triangle. Intersecting loci combines conditions; two reflected points can both be solutions, while a tangent or disjoint arrangement changes the count. An open half-plane excludes the boundary line as well as the opposite side.

The [circumcentre proof](../chapters/congruence/05-why-constructions-work-and-loci.md#10-equal-distances-from-three-non-collinear-points) illustrates existence and uniqueness together. Non-collinearity ensures two side bisectors meet; equalities give the third vertex distance; any alternative centre must be that same intersection. The diagram's internal-centre example is not used as a premise about every triangle.

## Finite area proofs and a converse without circularity

[M01](../chapters/measurement/01-area-by-rearrangement.md#3-every-triangle-has-area-bh2) proves the triangle formula in three altitude-foot positions. The exterior case needs subtraction rather than silently reusing an inside-only picture. Splitting into triangles then supplies parallelogram and trapezium formulas, with the parallel bases and common height identified.

[M02's dissection](../chapters/measurement/02-pythagoras-and-its-converse.md#2-the-right-triangle-relationship) uses finitely many congruent pieces. It proves the central right angles before calling the remaining region a square. Its [converse](../chapters/measurement/02-pythagoras-and-its-converse.md#4-prove-and-use-the-converse) applies Pythagoras to a separately constructed right triangle, then uses SSS to transfer the conclusion to the original. Applying the forward theorem to the unproved original would be circular.

The optional [√2 argument](../solutions/measurement/02-pythagoras-and-its-converse.md) introduces proof by contradiction with its parity facts explained. It is not a required prerequisite for later geometry; P01 will develop that proof method systematically.

## Approximations and accepted limiting steps

[M03's finite polygon identity](../chapters/measurement/03-measuring-circles.md#3-disk-area-a-polygon-explanation-with-explicit-limiting-facts), area = perimeter × apothem / 2, is a proved area sum. Its passage to the disk uses explicitly accepted limiting facts. Increasingly convincing drawings alone do not prove convergence or permit replacing a finite polygon by a circle without explanation.

Exact answers such as 2√13 or 14π and rounded decimals have different meanings. Bounds and squared-value checks can reveal errors, but practical approximation is not a substitute for a general proof. Domain endpoints matter too: at a full turn the radii cease to be exposed boundary, so the ordinary-sector perimeter formula needs its stated restriction.

## Spatial models, views and exposed boundaries

[M04](../chapters/measurement/04-solids-nets-and-prisms.md#accepted-elementary-spatial-facts-e-s1) explicitly accepts the spatial perpendicular/plane facts it needs. Perspective screen angles are not premises about spatial angles. Likewise a connected set of six squares is not necessarily a cube net; its folding adjacency must close correctly. The [stack-view counterexample](../chapters/measurement/04-solids-nets-and-prisms.md#5-plan-front-and-side-views) shows that even three unlabelled silhouettes can leave different internal cube counts possible.

The [right-prism volume argument](../chapters/measurement/04-solids-nets-and-prisms.md#7-right-prism-surface-area-and-volume) extends a finite base partition through a common height. [M05](../chapters/measurement/05-cylinders-pyramids-cones-and-spheres.md#1-state-the-additional-measurement-facts) then distinguishes accepted Cavalieri comparison, accepted pyramid/cone volume factors and accepted curved-surface facts. Equal base areas at one level are not the all-level hypothesis of Cavalieri's principle. A proof of surface area is not a proof of a volume formula.

For [composite solids](../chapters/measurement/05-cylinders-pyramids-cones-and-spheres.md#6-composite-solids-volume-and-exposed-surfaces), add occupied volumes while omitting zero-volume interfaces. Surface area instead follows the exposed boundary: a shared disk is internal, while an open pipe has two annular ends and an inner curved wall. Checking the units and naming the pieces makes these different operations visible.

## Building similarity without assuming its own foundation

[S01's supporting lemma](../chapters/similarity/01-similarity-and-enlargement.md#2-a-supporting-parallel-cut-lemma-proved-before-similarity) proves parallel-cut ratios from triangle areas. Its two area comparisons are separate valid partitions; the two equal comparison triangles must not be added as though they were disjoint pieces of the whole triangle. A parallelogram and the already proved two-ray equality supply the third ratio.

That lemma proves [dilation distance and angle effects](../chapters/similarity/01-similarity-and-enlargement.md#theorem-t-s01-01--a-positive-dilation-scales-every-distance-by-k-and-preserves-angles). [AA](../chapters/similarity/01-similarity-and-enlargement.md#5-why-aa-is-sufficient-for-triangles) then scales a side before using ASA congruence. [S02](../chapters/similarity/02-similarity-criteria-and-parallel-division.md#1-scale-then-apply-an-existing-congruence-criterion) similarly derives SAS/SSS similarity by scaling and applying the existing congruence criteria. Using a later similarity-based parallel-division proof inside the original lemma would reverse this dependency and create a circle.

The [division converse](../chapters/similarity/02-similarity-criteria-and-parallel-division.md#3-the-converse-needs-the-matching-ratio) requires consistent ratios and strict point order. A mixed equality such as AD/AB = AE/EC is not its hypothesis. [Crossed triangles](../chapters/similarity/02-similarity-criteria-and-parallel-division.md#6-indirect-lengths-and-crossed-triangles) keep the same rule: trace the equal angles first, then write matched vertices before calculating. Numerical side/angle examples must also be geometrically admissible; separate worked examples can share a correspondence without sharing every datum.

## Concurrency, alternative proofs and deferred formulas

The [centroid argument](../chapters/similarity/03-midpoints-medians-and-right-triangles.md#2-why-the-medians-meet) first defines G using two medians. It then proves that the third meets one of them at the same unique two-thirds point. Merely drawing all three through a labelled point would assume the desired concurrency. The resulting [six equal areas](../chapters/similarity/03-midpoints-medians-and-right-triangles.md#3-six-equal-areas-without-congruence) do not imply six congruent triangles.

The [right-altitude proof](../chapters/similarity/03-midpoints-medians-and-right-triangles.md#4-the-altitude-to-a-right-triangles-hypotenuse) supplies a second proof of Pythagoras through AA. Its chain is area comparisons → dilation → AA → leg products → Pythagoras. None of those earlier similarity proofs used Pythagoras, so the new route is independent of M02's dissection proof.

[S04](../chapters/similarity/04-length-area-and-volume-scale.md#theorem-t-s04-04--pyramid-and-cone-volume-bh3) discharges the earlier accepted pyramid/cone formula E-V3. Plane area scaling and spatial height scaling give section profiles, then accepted Cavalieri and a three-tetrahedron prism partition give Bh/3. Only afterward is the general elementary-solid volume factor k³ derived. Using that volume law to justify the one-third proof, while using Bh/3 to justify the law, would be circular. [Ball volume](../chapters/similarity/04-length-area-and-volume-scale.md#6-proving-ball-volume-by-matching-every-section) is subsequently proved by another all-level Cavalieri comparison. Sphere surface area remains accepted: a volume proof does not settle a surface-area question.

## Whole rules, intermediate points and geometric invariants

[X01](../chapters/transformations/01-isometries.md#isometry) retains C01's accepted movement foundation E-R1. It proves betweenness and line mapping from distance preservation, strict triangle inequality and the inverse; midpoint and parallel-line invariance then follow. Constructing one image triangle is not a derivation of all distance preservation.

In [X02](../chapters/transformations/02-composing-transformations.md#1-one-output-becomes-the-next-input), f followed by g is written g ∘ f. Tracking P → f(P) → g(f(P)) prevents a notation reversal. One point with different final images disproves equality of two rules; one point with equal images does not prove equality. Undoing a sequence also reverses its order.

The [parallel-mirror proof](../chapters/transformations/02-composing-transformations.md#4-two-parallel-mirrors-produce-a-translation) uses an arbitrary signed ruler position, covering points on and beyond either mirror. The [intersecting-mirror proof](../chapters/transformations/02-composing-transformations.md#5-two-intersecting-mirrors-produce-a-rotation) uses arbitrary ray bearings and the preserved radius. Thus each identifies the whole composition, rather than inferring it from one plotted point. Whole-turn equivalence and perpendicular-mirror exceptions are stated explicitly.

An [invariant set](../chapters/transformations/02-composing-transformations.md#6-a-fixed-point-is-different-from-an-invariant-set) may have no fixed points within the drawn part: square vertices can cycle under a quarter-turn. The [three-point theorem](../chapters/transformations/02-composing-transformations.md#8-when-three-point-pairs-determine-the-whole-isometry) compares two **known** isometries on three **non-collinear** anchors. Its perpendicular-bisector contradiction explains both restrictions; it is not a three-sample test for arbitrary point rules.

## Centres, exact symmetry and local versus global checks

[X03](../chapters/transformations/03-similarity-transformations.md#4-reciprocal-factors-at-different-centres) shows that reciprocal dilation factors at different centres can produce a non-zero translation. Multiplying factors is enough to determine measurement changes, but not the point rule. The [centre-change theorem](../chapters/transformations/03-similarity-transformations.md#5-changing-order-moves-the-centre) is proved at arbitrary P, including the centre case. It explains precisely when reordering keeps the same centre.

[X04's regular-polygon argument](../chapters/transformations/04-symmetry-patterns-and-tessellations.md#3-why-a-regular-n-gon-has-n-axes-and-order-n) begins with the existing equal-side/equal-angle definition, constructs the interior centre and proves equal central spacing by SAS. It then derives the symmetry counts; equal circle spacing is not silently added to the definition. An isometry preserving the complete marked figure may have fewer symmetries than the underlying unmarked outline.

The [regular-tessellation calculation](../chapters/transformations/04-symmetry-patterns-and-tessellations.md#theorem-t-x04-04--the-three-regular-tessellations) gives necessary integer angle conditions. Repeating grid constructions separately prove that its three candidates exist. The [mixed square–octagon construction](../chapters/transformations/04-symmetry-patterns-and-tessellations.md#construction--squares-and-regular-octagons) starts from an exact square-grid cover and partitions every cell; this proves a global cover as well as the local angle sum. Testing one vertex or one finite patch alone cannot establish an arbitrary whole-plane tiling.

## Coordinates are a description with a geometric model

[K01](../chapters/coordinates/01-the-cartesian-plane.md#2-two-calibrated-perpendicular-rulers) calibrates two perpendicular rulers in a common unit. Unique perpendicular feet and intersecting parallel directions prove the existence/uniqueness correspondence between points and real ordered pairs. Integer grid ticks do not restrict which points exist. Unequal display scales can distort apparent geometric angles even when the labelled coordinates are correct.

[K02's distance derivation](../chapters/coordinates/02-distance-and-midpoint.md#2-derive-distance-from-pythagoras) uses absolute coordinate changes as right-triangle legs and Pythagoras; horizontal, vertical and coincident cases are separately justified on rulers. The [midpoint derivation](../chapters/coordinates/02-distance-and-midpoint.md#3-derive-the-midpoint-coordinates) starts with the existing geometric midpoint, then uses S03's parallel-cut theorem to identify both coordinate averages. Equal distances to two endpoints alone would give an entire perpendicular bisector, not necessarily the midpoint.

In a [distance equation](../chapters/coordinates/02-distance-and-midpoint.md#5-a-distance-condition-can-have-two-one-or-no-solutions), distinguish non-negative segment length from a signed unknown coordinate. Squaring a non-negative equality and checking candidates keeps both y signs when valid, one zero solution when appropriate, or no real solution. For [coordinate proofs](../chapters/coordinates/02-distance-and-midpoint.md#6-coordinate-proofs-still-need-geometric-reasons), translate calculations back into a named geometric criterion and verify its hypotheses. A numerical example proves a fact about its supplied points; it is not automatically a proof for every quadrilateral.

## Derive analytic tests before using them

[K03's constant-slope proof](../chapters/coordinates/03-slope-lines-and-intersections.md#1-slope-is-a-ratio-of-signed-changes) uses proved dilation and half-turn effects on both signed coordinate projections. Point-slope form is then proved in both directions as a whole-line locus. Equal slopes establish distinct parallel lines only after different intercepts or another distinctness argument; duplicate equations can represent one line.

The [perpendicular slope test](../chapters/coordinates/03-slope-lines-and-intersections.md#5-prove-the-perpendicular-slope-test-without-trigonometry) follows from Pythagoras and its converse on U(1, m₁), V(1, m₂) relative to the intersection. No trigonometric identity or unintroduced scalar-product rule is assumed. Undefined vertical slopes are handled geometrically with horizontal lines.

[K04's completing-square classification](../chapters/coordinates/04-circle-equations.md#2-completing-squares-reveals-the-geometry) keeps circle, singleton and empty cases distinct. Its [quadratic formula derivation](../chapters/coordinates/04-circle-equations.md#3-quadratics-factor-complete-a-square-or-use-the-formula) uses (2au + b)² = b² − 4ac with a ≠ 0, covering negative leading coefficients too. Line substitution yields paired coordinate solutions; independently mixing two coordinate lists invents points that may satisfy neither original equation.

The [tangent-radius equivalence](../chapters/coordinates/04-circle-equations.md#5-tangency-is-one-point-contact-with-a-proved-radius-test) is proved for all points on a line from CP² = CH² + HP², including the degenerate P = H and C = H cases by direct distances. It therefore needs no later circle-angle theorem or accepted tangent axiom. The [tangent equation](../chapters/coordinates/04-circle-equations.md#6-derive-a-tangent-equation-at-a-given-circle-point) checks circle membership first and includes axis-parallel radii. Finally, subtracting two circle equations leaves a necessary line condition; substitution into an original circle completes the common-point problem.

## General coordinate proofs and independent derivations

[K05's free parameters](../chapters/coordinates/05-coordinate-proofs-and-transformation-rules.md#1-choose-a-frame-not-extra-geometry) describe an arbitrary triangle after a legitimate frame choice. Placing the apex over the base midpoint would instead assume equal sides. Retain every permitted parameter value: a slope division by u − b requires a separate u = b vertical case, and b > 0 must be stated before deducing u = 0 from 16bu = 0.

[L-K05-01](../chapters/coordinates/05-coordinate-proofs-and-transformation-rules.md#lemma-l-k05-01--another-justification-for-midpoint-coordinates) derives midpoint averages from a half-turn whose coordinate rule was established by axis projections. This matters because K02's first midpoint derivation used S03's midpoint theorem. Merely citing that earlier derivation to prove the same theorem would not supply an independent proof. The new bridge makes [K05's analytic midpoint-segment argument](../chapters/coordinates/05-coordinate-proofs-and-transformation-rules.md#5-a-general-proof-must-retain-all-its-parameter-cases) independent of the earlier midpoint theorem. Its [centroid proof](../chapters/coordinates/05-coordinate-proofs-and-transformation-rules.md#theorem-t-k05-04--centroid-coordinates-and-median-concurrency) similarly establishes concurrency by locating the same interior fraction point on each median, rather than assuming concurrency to obtain the averages.

For an [image locus](../chapters/coordinates/05-coordinate-proofs-and-transformation-rules.md#7-find-an-image-equation-using-the-inverse-rule), inverse substitution gives necessity and sufficiency because every proposed image pair has one preimage. A few correctly transformed sample points provide a useful check, but cannot establish equality of two complete loci.

## Circle proofs: degeneracies, positions and converses

[O01's perpendicular-to-chord proof](../chapters/circles/01-chords-and-the-centre.md#theorem-t-o01-01--a-perpendicular-from-the-centre-bisects-the-chord) first establishes that its right triangles are non-degenerate. A diameter is handled directly: its midpoint is O, so “line OM” is undefined when M = O. A chord's perpendicular bisector still exists and contains O. Equal-chord/equal-distance statements require one circle or equal-radius circles; a numerical counterexample shows why that condition is necessary.

[O02's centre–circumference proof](../chapters/circles/02-angles-subtended-by-arcs-and-chords.md#2-why-the-angle-at-the-circumference-is-half-the-intercepted-arc) draws a diameter through the angle vertex. Endpoints on opposite sides of that diameter require addition; endpoints on the same side require subtraction; a diameter arm is a boundary case. The intercepted arc must exclude the vertex. Keeping that route explicit covers obtuse inscribed angles and reflex central readings without changing the theorem.

The [semicircle converse](../chapters/circles/02-angles-subtended-by-arcs-and-chords.md#5-a-diameter-gives-a-right-angle--and-conversely) uses S03's rectangle-based hypotenuse-midpoint theorem, which does not depend on circle-angle geometry. This establishes both inclusions of the right-angle locus, excluding endpoints where the angle is undefined. Same-segment equality, by contrast, is still a forward theorem about points already on a known circle. Using it to establish that unknown premise would be circular; [O03 now supplies separate converse tests](../chapters/circles/03-cyclic-quadrilaterals.md#3-prove-the-angle-tests-before-using-them).

## Establishing circles and tangents from angle data

[L-O03-01](../chapters/circles/03-cyclic-quadrilaterals.md#3-prove-the-angle-tests-before-using-them) proves that equal or supplementary viewing angles on a fixed chord determine equal circumradii. ASA applies to the radius–radius–chord triangles, with the degenerate 180° central-angle case replaced by the independent diameter-circle result. Their equal-radius centres must coincide or reflect across the chord. The angle-side hypotheses exclude distinct reflected centres, using forward angle results only on a circle whose points are already known. This proves the converse tests rather than assuming the desired four-point circle.

[O04's external-tangent construction](../chapters/circles/04-tangents.md#2-construct-all-tangents-from-an-external-point) separates three tasks: E-CX1 establishes two contacts exist, the diameter-circle theorem and radius-perpendicular converse establish correctness, and the right-angle converse shows every possible contact has been found. On-circle and interior starting points have separate tangent counts. The auxiliary circle has diameter OP; it is not the original circle.

The [tangent–chord proof](../chapters/circles/04-tangents.md#4-the-tangentchord-theorem-choose-the-ray) derives one acute reading with a diameter and its complement, then obtains the other reading from supplementary tangent rays and opposite-arc angles. A diameter chord has its own direct right-angle case. The converse compares a candidate ray with the actual tangent ray in the same prescribed half-plane. Equal angle readings on different sides do not establish a unique ray; a diameter-secant counterexample makes the side condition necessary.

## Products, signs and complete proof routes

[O05's three product proofs](../chapters/circles/05-products-and-power-of-a-point.md#1-two-chords-intersect-inside-a-circle) begin with AA and explicit triangle correspondences. The external factor is the whole far distance, not the interior chord. Diameter calculations then establish line-independence: positive products equal power outside and minus power inside. The centre and boundary positions are handled directly rather than naming a line through coincident points or a zero-length tangent direction.

The [inside product converse](../chapters/circles/05-products-and-power-of-a-point.md#5-what-can-a-product-equality-establish) takes ABC's existing circumcircle, establishes that P is inside, and finds its opposite-ray intersection D′. A proved forward product and cancellation of PC > 0 identify D′ with the supplied D. The tangent–secant converse separately requires its candidate contact on the known circle; a disjoint-line counterexample shows why the numerical equality alone is insufficient.

[O06's dependency map](../chapters/circles/06-circle-proof-workshop.md#1-turn-a-goal-into-a-justified-route) records the route from perpendicular altitudes to a diameter circle, external secant orders and a product. The contact-chord proof similarly establishes a perpendicular bisector and an interior hypotenuse foot before applying AA. The tangential-quadrilateral calculation proves a necessary side-sum condition from a given inscribed circle; no unproved converse is used to manufacture that circle.

## Trigonometric definitions before calculator rules

[T01](../chapters/trigonometry/01-right-triangle-trigonometry.md#1-three-ratios-one-chosen-angle) uses AA to establish size-independent ratios. A fixed-adjacent-leg argument proves acute monotonicity before inverse readings are treated as unique. [T02](../chapters/trigonometry/02-unit-circle-and-directed-angles.md#1-directed-turns-and-a-unit-circle) extends the definitions through signed coordinates while preserving acute values. Axis cases, principal inverse ranges and interval endpoints must be checked separately; a calculator's single output is not automatically the full solution set.

## Identity domains and triangle existence

[T03's chord proof](../chapters/trigonometry/03-exact-values-and-identities.md#4-compound-angles-from-a-preserved-chord-length) establishes cosine difference using a geometric rotation and coordinate distance; the arbitrary-angle coordinate rule is derived afterwards. Cancelling an expression preserves equality only on the original domain. Factoring trigonometric equations keeps zero branches that division might remove. [T04's SSA analysis](../chapters/trigonometry/04-general-triangle-rules.md#5-ssa-can-give-zero-one-or-two-triangles) counts positive-ray intersections, with zero roots and angle-sum failures excluded. A principal inverse sine is a candidate, not a triangle-existence theorem.

## Spatial sections and bounds

[T05](../chapters/trigonometry/05-bearings-heights-and-spatial-geometry.md#3-find-the-appropriate-triangle-in-space) identifies a horizontal projection before forming the vertical right triangle. A perspective picture cannot establish the required lengths or angles. Bounds come from stated input intervals and an all-input extremum argument such as acute tangent monotonicity; finite samples alone are not a guarantee. The model's assumptions determine what the resulting enclosure covers.

## Further methods and integrated arguments

[P01](../chapters/synthesis/01-further-proof-methods.md) formalises methods already used in the book. A contrapositive retains the original implication's truth; a converse needs a separate proof. Negating an inequality retains its boundary, and case partitions must be exhaustive. Ordinary classical two-valued logic underlies the contradiction arguments. [P02's incircle proof](../chapters/synthesis/02-integrated-proof-workshop.md#2-construct-an-incircle-with-all-three-existence-tasks) constructs the bisector intersection, establishes equal side-line distances, shows the disk and contact feet lie inside the triangle, and only then proves concurrency and uniqueness. Its area-maximum argument proves a bound for the entire rectangle family rather than selecting the best sample.

## Model decisions, assessments and onward study

[P03](../chapters/synthesis/03-loci-design-and-modelling.md) checks the whole feasible centre locus, distinguishes capacity from material and footprint from surface, and changes the objective explicitly before choosing a different design. A cost model uses supplied fictional prices, rather than implying current market facts. [P04](../chapters/synthesis/04-cumulative-assessments-and-onward-study.md) supplies forty cumulative tasks and full solutions. Its Euler argument is conditional on separately stated topological facts; its spherical triangle changes the model rather than contradicting Euclidean angle sums.

## Equal profiles and limits

[Cavalieri’s principle in M05](../chapters/measurement/05-cylinders-pyramids-cones-and-spheres.md#cavalieris-principle) requires equality at every corresponding height. Its bulge counterexample shows that matching finitely many cuts is insufficient; reversed stepped solids disprove the converse. Finite slab sums are exact by additivity, while a changing layer generally needs approximation. The optional limiting argument states E-V2L explicitly rather than treating zero-thickness sections as solid layers. [S04](../chapters/similarity/04-length-area-and-volume-scale.md#5-proving-the-pyramid-and-cone-volume-factor) proves an all-height profile by similarity; its illustrative table alone would not establish the hypothesis.

## Circle-angle sums and differences

[O02’s interior crossing proof](../chapters/circles/02-angles-subtended-by-arcs-and-chords.md#6-two-chords-intersect-strictly-inside-the-circle) treats the requested angle as an exterior angle of an auxiliary triangle: two inscribed-angle contributions **add**. [O04’s exterior circle-angle proofs](../chapters/circles/04-tangents.md#theorem-t-o04-07--two-secant-exterior-angle) instead isolate the requested angle by **subtracting** one half-arc contribution from the other. The tangent/secant proof checks the tangent–chord side condition; the two-tangent proof uses right angles and the full 360° arc total. The [toolkit](../chapters/circles/04-tangents.md#9-choose-the-rule-from-the-vertex-and-arms) distinguishes a central arc convention from proved inscribed, interior and exterior formulas. An outside vertex, a polygon exterior angle and a triangle exterior angle are different settings despite their shared word.
