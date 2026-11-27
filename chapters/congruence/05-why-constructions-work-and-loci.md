# C05 — Why constructions work; loci

[Previous: straightedge-and-compass constructions](04-straightedge-and-compass-constructions.md) · [Home](../../README.md) · [Theorems](../../reference/theorems.md) · [Solutions](../../solutions/congruence/05-why-constructions-work-and-loci.md)

**Place in the book:** Part III, congruence, constructions and geometric proof.  
**Prerequisites:** [C04's procedures and existence foundations](04-straightedge-and-compass-constructions.md#2-state-the-existence-facts-we-use), [C02's congruence criteria](02-triangle-congruence-criteria.md), [C03's geometric proofs](03-triangle-and-quadrilateral-proofs.md), and [F04's two-way reasoning](../foundations/04-mathematical-statements-and-reasoning.md#if-and-only-if).\
**You will learn to:** prove construction claims, describe complete sets of points satisfying a condition, combine conditions, and distinguish existence from uniqueness of position or congruence class.

**CAPS reference:** the construction investigations linked in C04 provide context. The locus language and connected proof sequence here have **no verified single CAPS first-introduction grade**; see the [scoped notes](../../reference/caps-cross-reference.md#construction-procedures-and-their-justification).

## Diagnostic — choose your route

1. If PA = PB, must P lie at the midpoint of AB?
2. Does proving that every point you drew satisfies a condition show you drew all possible solutions?
3. Can two different points both solve one geometric specification?

**Answers:** no—P can lie anywhere on the perpendicular bisector; no, the reverse inclusion also needs proof; yes, for example the two off-base circle intersections in C04's SSS construction. If these are familiar, read the two-way arguments and attempt Exercises 10–20.

## 1. The three questions behind a construction proof

**Existence:** do the specified intersections actually occur?  
**Correctness:** does the resulting object have every required property?  
**Uniqueness:** is there one position, several positions, or one class up to congruence?

These questions are related but different. [E-CX1–E-CX3](04-straightedge-and-compass-constructions.md#2-state-the-existence-facts-we-use) explicitly accept particular Euclidean intersection facts. Congruence can then establish a construction's correctness or uniqueness without pretending to prove those starting existence facts.

<a id="equidistant-locus"></a>
## 2. Equal distances from two points

### Theorem T-C05-01 — PA = PB if and only if P lies on the perpendicular bisector of AB

Let A/B be distinct and M their midpoint.

**From the line to equal distances.** For P on the perpendicular bisector with P ≠ M, triangles PMA and PMB have AM = BM, shared PM and equal included right angles. **SAS** gives PA = PB. For P = M the equality is the midpoint definition.

**From equal distances to the line.** First handle a point P on line AB. If P lies between A/B, PA = PB makes P the midpoint M. If P is outside the segment, the distance to the farther endpoint is the distance to the nearer plus positive AB, so the distances cannot agree. At A or B one distance is zero and the other is positive.

Thus a point with PA = PB and P ≠ M is off line AB. **SSS** on PMA/PMB, using PA = PB, AM = BM and shared PM, gives equal angles PMA/PMB. They form a linear pair, so both are 90°. Hence P lies on the perpendicular bisector. Both directions, including the midpoint case, are proved.

![Every point P on the perpendicular bisector of AB is equidistant from A and B, with midpoint M and the two comparison triangles shown.](../../diagrams/congruence/05-equidistant-locus.svg)

*Figure 1. AM = BM and the perpendicular line determine the forward comparison. In the reverse proof, PA = PB instead supplies the given side equality. The direction of the proof determines which marks are premises. Schematic.*

**Why C04's construction works.** Its two circle intersections X/Y have XA = XB and YA = YB, so both lie on the perpendicular bisector. Distinct points determine one line; their join is exactly that line. E-CX1 supplied the two intersections because the common radius exceeded half AB. This separates existence from correctness.

<a id="copy-angle-proof"></a>
## 3. Prove the copied angle and angle bisector

### Theorem T-C05-02 — C04's angle-copying construction preserves the intended opening

In C04's notation, **VA = OD, VB = OE and AB = DE**. These come from retained compass openings. **SSS gives VAB ≅ ODE**, hence angle AVB equals DOE. Selecting E in the required half-plane chooses the intended side. A supplied angle strictly between 0°/180° makes these triangles non-degenerate; the source circle arrangement and E-CX1 justify the target intersection.

<a id="angle-bisector-proof"></a>
### Theorem T-C05-03 — C04's ray VX is the internal angle bisector

The common radius supplies VA = VB = AX = BX. Thus V and X are both equidistant from A/B. T-C05-01 places them on AB's perpendicular bisector. E-CX1 places the two circle intersections V/X on opposite sides of line AB, so their joining segment crosses AB at its midpoint M. In triangle VAB, ray VM lies inside angle AVB; ray VX is that same ray. This establishes the intended interior placement, not just equality of two unoriented angles.

Now **SSS gives VAX ≅ VBX** from VA = VB, AX = BX and shared VX. Corresponding parts give equal angles AVX/XVB. Since those two sectors partition the original angle, VX bisects it. The procedure does not simply bisect whatever angle happens to look smaller in an arbitrary diagram.

<a id="perpendicular-proof"></a>
## 4. Prove the perpendicular procedures and uniqueness of a foot

### Theorem T-C05-04 — C04's perpendiculars work, and an external point has one perpendicular foot

**At a point P on the line:** the initial circle gives A–P–B and PA = PB. Thus P is the midpoint, so the constructed perpendicular bisector goes through P.

**From P off the line:** the initial circle gives PA = PB. The circles centred at A/B with radius AP contain P and a second intersection Q on the other side of AB. Both satisfy the equal-distance condition, so PQ is the perpendicular bisector by T-C05-01. It meets the given line at a right angle at H. The radius condition for the second circles is valid: P is already an off-line intersection of circles with those centres and radii, so E-CX1 requires two intersections, not a tangent boundary case.

**Uniqueness:** suppose distinct H/K on the line were both feet from external P. Triangle PHK would have right angles at H and K, contradicting [T-A03-03](../angles/03-triangle-angle-theorems.md#4-consequences-of-positivity). Thus the foot is unique. At a point on a line, the specified 90° ray in each half-plane is unique by C01's ray-placement fact; the two opposite rays form one perpendicular line.

The double-perpendicular parallel construction follows directly from [T-A02-05](../angles/02-parallel-lines-and-transversals.md#corollary-t-a02-05--two-distinct-coplanar-lines-perpendicular-to-the-same-transversal-are-parallel). Existence and uniqueness of the parallel through an external point are already part of the accepted Euclidean foundation E-P1.

<a id="triangle-existence"></a>
## 5. Existence and uniqueness for triangle constructions

### Theorem T-C05-05 — the strict side inequalities characterise non-degenerate SSS inputs

Let positive lengths be AB = c, AC = b, BC = a. A third vertex C must be a common point of circles centred at A/B with radii b/a. **E-CX1** gives an off-line intersection precisely when

$$\text{difference of }a,b<c<a+b.$$

The left inequality says both a < b + c and b < a + c; the right says c < a + b. These are exactly the three strict triangle inequalities. Conversely, those three inequalities meet E-CX1's two-intersection condition, giving a non-degenerate triangle on each side of AB. **This existence result is derived from our accepted circle-intersection foundation; it is not claimed as an independent proof of that foundation.**

If the largest side equals the sum of the others, the circles have one on-line intersection and the figure is flat. If it is greater, the required circles do not meet. Once a non-degenerate triangle exists, **SSS** proves that every triangle with those matched side lengths is congruent to it. Fixing AB and one half-plane gives one third-vertex position; releasing that half-plane gives two reflected positions.

**SAS:** positive sides and an included opening strictly between 0°/180° place the third vertex on a unique chosen ray at the specified positive distance. SAS gives one congruence class.  
**ASA:** positive base angles with sum less than 180° meet by E-CX3; their common vertex is unique because two distinct lines meet at most once. ASA gives one congruence class. A zero or non-positive remaining angle is inadmissible.

**RHS and its existence condition.** Write the positive leg as b and proposed hypotenuse as h. Construct a base AA′ of length 2b with midpoint B. If **h > b**, E-CX1 gives an isosceles triangle ACA′ with sides h/h; its median CB is perpendicular to the base by T-C03-02. Thus ABC is the required right triangle, with AB = b and AC = h. The original circle-on-perpendicular procedure has the same intersection positions.

Conversely, if such a right triangle exists, reflect A in line BC to A′. Then A–B–A′, AA′ = 2b and CA′ = CA = h by the reflection facts. The existing non-degenerate isosceles triangle ACA′ must satisfy 2b < 2h, so b < h. Equality is flat and h < b is impossible. RHS establishes uniqueness up to congruence once existence is secure. No Pythagorean calculation was used.

<a id="rectangle-proof"></a>
## 6. Prove the rectangle procedure

### Theorem T-C05-06 — C04 constructs a rectangle with the prescribed positive adjacent sides

The perpendiculars at A/B are parallel by the common-perpendicular theorem. The perpendicular at D to AD is parallel to AB. It meets B's perpendicular because those lines are not parallel; they have the same right-angle relationship as AB and BC. Choose D in the intended half-plane, so the boundary is the simple rectangle A–B–C–D.

Angles A, B and D are right by construction; the quadrilateral sum gives C = 90°. The four-right-angle test [T-C03-06](03-triangle-and-quadrilateral-proofs.md#5-justify-the-common-alternative-definitions) establishes rectangle membership. [T-C03-03](03-triangle-and-quadrilateral-proofs.md#theorem-t-c03-03--parallelogram-opposite-sides-and-angles-are-equal-adjacent-angles-are-supplementary) now gives **CD = AB and BC = AD**. The construction did not assume those opposite lengths by reading the picture.

<a id="locus"></a>
## 7. A locus is the complete set of solutions

> **Definition — locus; loci.** A locus is the set of all points satisfying a stated condition. The plural is loci, pronounced “low-sigh”. A valid description includes every allowed point and excludes every disallowed point.

To prove “the locus is this line”, show both that **every point on the line satisfies the condition** and that **every point satisfying the condition lies on the line**. T-C05-01 has exactly this two-way form. A finite sample of points does not prove a full line locus.

| Condition | Complete locus |
| --- | --- |
| PA = r, with fixed A and r > 0 | The [circle](../foundations/03-figures-and-classification.md#6-circles-and-their-parts) of centre A and radius r, by definition. |
| PA = PB, with distinct fixed A/B | The complete perpendicular bisector of AB, including its midpoint, by T-C05-01. |
| PA < r | The interior of the circle; its boundary is excluded. |
| PA ≤ r | The disk including its boundary. The symbol ≤ means “less than or equal to”. |

The equality PA = r specifies the circle boundary, not the whole filled disk. Its circumference is the length of that boundary. For the limiting case r = 0 the equal-distance set is the single point A; negative distance gives no points. We continue to use *circle* for a positive-radius object.

![Two circles centred at fixed A and B meet at two points satisfying both specified distance equalities.](../../diagrams/congruence/05-circle-intersections.svg)

*Figure 2. PA = 5 units and PB = 5 units specify two circle loci. Both intersections solve the simultaneous conditions. Equal radii also put them on AB's perpendicular bisector. Supplied lengths; schematic.*

<a id="distance-to-line"></a>
## 8. Distance from a point to a line

> **Definition — distance from a point to a line.** If H is the perpendicular foot from P to line ℓ, the distance from P to ℓ is PH. A point on ℓ has distance zero. The foot is unique by T-C05-04.

This definition uses the entire line. H may lie outside a particular segment shown on it. At this point we have not yet proved that the perpendicular is the shortest joining segment; [M02 supplies that comparison from Pythagoras](../measurement/02-pythagoras-and-its-converse.md#theorem-t-m02-03--the-perpendicular-gives-the-shortest-distance-to-a-line). Do not substitute an arbitrary slant distance for PH.

### Theorem T-C05-07 — the points at fixed positive distance d from a line form two parallel lines

Choose O on the given line. On its perpendicular, place A/B at distance d on opposite sides. Draw the parallels to the original line through A/B.

For a point P on either new line, draw its perpendicular foot H to the original. If P = A or B the distance is d by construction. Otherwise the two parallel lines and the perpendiculars at O/H form a rectangle. Its opposite perpendicular sides have equal lengths, so PH = d.

Conversely, take any P at distance d, with foot H. If H = O, ray-distance uniqueness makes P one of A/B. Otherwise the parallel through P meets the perpendicular at O, forming the same rectangle. Its side from O has length PH = d and is on P's side of the original line, so its endpoint is A or B. Thus P lies on one of the two constructed parallels. Both inclusions are established. For d = 0 the locus is the original line alone.

![A line ell has two parallels at equal perpendicular distance 3 units, one on each side, with perpendicular feet shown.](../../diagrams/congruence/05-parallel-loci.svg)

*Figure 3. Both sides of the original line are needed unless the problem restricts a half-plane. The stated 3 units are perpendicular distances, not distances along a sloping transversal. Schematic.*

<a id="combined-loci"></a>
## 9. Combine conditions by intersecting loci

### Worked example — equal distances plus a prescribed distance

Fixed points A/B are 6 units apart. Find all points P with **PA = PB** and **PA = 5 units**.

The first condition gives AB's perpendicular bisector. The second gives the circle centred at A of radius 5. Equivalently, intersect circles of radius 5 centred at A/B: the equality then holds automatically. Since **0 < 6 < 10**, E-CX1 gives **two points**, one on each side of AB. If the problem specifies one half-plane, retain just its point.

![The perpendicular bisector of AB meets a circle centred at A at two points; both satisfy PA equals PB and PA equals 5.](../../diagrams/congruence/05-combined-loci.svg)

*Figure 4. A/B are 6 units apart; the circle radius is 5. Both P and Q solve the unrestricted problem. The arc below AB must not be discarded merely because the first point was drawn above it. Schematic.*

If the prescribed distance were **3**, the only solution would be the midpoint M. If it were **2**, there would be no solution. These are the equal-circle boundary and non-intersection cases. The phrase “equidistant from A/B” does not itself prescribe how large that equal distance is.

<a id="circumcentre"></a>
## 10. Equal distances from three non-collinear points

> **Definitions — circumcentre and circumcircle.** The circumcentre of a triangle is the point equidistant from its three vertices. The circle with that centre passing through the vertices is its circumcircle; the triangle is inscribed in the circle.

### Theorem T-C05-08 — a non-degenerate triangle has exactly one circumcentre

Construct the perpendicular bisectors of AB and AC. These are distinct and not parallel: if they coincided or were parallel, lines AB and AC, each perpendicular to the corresponding bisector, would have the same direction by the parallel/perpendicular angle rules. Since they share A they would coincide, contradicting non-collinearity. Thus the two bisectors meet at one point O.

By T-C05-01, **OA = OB** and **OA = OC**, so OB = OC. Hence O also lies on BC's perpendicular bisector. Their three equal lengths are positive; a zero value would put distinct triangle vertices at the same point. The circle centred at O with radius OA therefore passes through all three vertices.

Any other equidistant point would have to lie on the first two bisectors too. Two distinct intersecting lines have one intersection, so that point must be O. Existence and uniqueness are both justified. The proof does not assume that the circumcentre is inside the triangle.

![Two side perpendicular bisectors of triangle ABC meet at O, and a circle centred at O passes through A, B and C.](../../diagrams/congruence/05-circumcentre.svg)

*Figure 5. This example has an internal circumcentre. Its location in other triangles must follow from the conditions, not this example's appearance. Only two bisectors are needed to locate O; the third passes through O by equality transitivity. Schematic.*

## 11. Exercises

For a locus, give both directions or cite an established two-way theorem. When counting solutions, state any domain or half-plane restriction. [Full solutions](../../solutions/congruence/05-why-constructions-work-and-loci.md) include boundary cases and proof dependencies.

1. Prove the forward direction of T-C05-01 using SAS. Include P = M.
2. Prove its reverse direction using SSS. Explain separately why an on-line equal-distance point must be M.
3. Justify the perpendicular-bisector construction from its circle-radius equalities. Which fact supplies the existence of two intersections?
4. Prove the angle-copying result by SSS, naming all three equal side pairs and the intended angle correspondence.
5. Prove the angle-bisector construction. Why does the equal-angle conclusion alone not explain the choice of the internal ray?
6. Prove that a point off a line has at most one perpendicular foot, without Pythagoras.
7. Explain the difference between existence of an SSS triangle and uniqueness up to congruence. Which foundation or theorem serves each purpose?
8. Check side lists 4, 5, 8; 4, 5, 9; and 4, 5, 10. State whether the required circles meet twice, once on the base line, or not at all.
9. Use the doubled-base isosceles construction to justify existence of a right triangle with hypotenuse 7 and leg 4. Explain why hypotenuse 4 and leg 7 is impossible without invoking Pythagoras.
10. Prove that C04's rectangle has the required opposite lengths. Identify which equalities are inputs and which are consequences.
11. Describe the locus PA = 4 and distinguish it from PA < 4 and PA ≤ 4. Include or exclude the boundary explicitly.
12. Describe PA = PB for distinct A/B. A learner draws six equal-distance points and claims the job is complete. What is missing?
13. A/B are 6 units apart. Find the number and location type of points with PA = PB = r for (a) r = 5, (b) r = 3, (c) r = 2. Which solution counts change if only one **open** half-plane bounded by AB is allowed?
14. Describe the points at perpendicular distance 3 units from a given line. How does the answer change if one side is specified, or if the required distance is zero?
15. Prove both directions of the two-parallel-line locus using rectangles. Why must the distance in the hypothesis be perpendicular?
16. A point must be 3 units from each of two given parallel lines. Determine the locus if the line separation is (a) 6 units, (b) 4 units. Explain using their offset lines rather than an assumed middle answer.
17. Given a non-degenerate triangle ABC, construct its circumcentre with two perpendicular bisectors. Prove it lies on the third.
18. Why does the circumcentre proof require non-collinearity? For three distinct collinear points in order A–B–C, show that no point is equidistant from all three.
19. **Error analysis.** A proposed solution says, “The two circles meet above AB, so P is the unique solution.” Identify two different issues that should be checked before accepting that claim.
20. **Optional challenge.** Suppose A/B are distinct but no half-plane is specified. Design one equal-distance construction problem with no solutions, one with one solution and one with two solutions. Justify each count from explicit numerical data; do not use a sketch alone.

## 12. Recap and exit check

Construction proofs extract exact equalities from compass settings and then use congruence or previously proved tests. A locus is complete only after both inclusions are justified. Intersections combine conditions, so all branches and boundary cases matter. Circle/ray existence foundations and congruence uniqueness have distinct roles.

E1. What is the complete locus PA = PB for distinct A/B?  
E2. Does PA = 5 include points closer than 5 to A?  
E3. How many points are 2 units from a line, with no side restriction? Describe the set.  
E4. Why do two side perpendicular bisectors suffice to locate a triangle's circumcentre?

[Check the exit answers](../../solutions/congruence/05-why-constructions-work-and-loci.md#exit-check).

[Next: area by rearrangement](../measurement/01-area-by-rearrangement.md). This begins Part IV. See the [roadmap](../../CURRICULUM.md).
