# C03 — Triangle and quadrilateral proofs

[Previous: triangle congruence criteria](02-triangle-congruence-criteria.md) · [Home](../../README.md) · [Theorems](../../reference/theorems.md) · [Solutions](../../solutions/congruence/03-triangle-and-quadrilateral-proofs.md)

**Place in the book:** Part III, congruence, constructions and geometric proof.  
**Prerequisites:** [C02's justified criteria](02-triangle-congruence-criteria.md), [parallel-line rules and converses](../angles/02-parallel-lines-and-transversals.md), [quadrilateral angle sums](../angles/04-quadrilateral-and-polygon-angles.md), and [F03's nested definitions](../foundations/03-figures-and-classification.md#4-quadrilateral-families).\
**You will learn to:** build side/angle/diagonal proofs from congruent triangles, distinguish properties from sufficient tests, and recover facts previously accepted or deferred.

**CAPS reference:** these ideas develop across the triangle/quadrilateral investigations and later proof work; see the [scoped reference](../../reference/caps-cross-reference.md#congruence-and-trianglequadrilateral-properties). No single first-introduction grade is assigned to the whole chapter.

## Diagnostic — choose your route

1. Does AB = AC in triangle ABC imply equality of angles B and C? Which earlier lemma now justifies it?
2. Do equal diagonals alone establish that a quadrilateral is a rectangle?
3. Does a kite's symmetry diagonal have to be bisected by the other diagonal?

**Answers:** yes, L-C02-01; no, additional conditions are needed; no, a general kite has only the one-way bisection property proved below. If these are familiar, read the tests and their hypotheses, then attempt Exercises 9, 12–15 and 18–20.

## 1. Proof setting and layout

All quadrilaterals are simple and non-degenerate, with four distinct vertices named in boundary order. Convexity is stated where used. A simple parallelogram is convex: its two pairs of opposite side-lines bound two strips, and their intersection is the parallelogram. A segment between points in that intersection stays in both strips, satisfying the convex definition. Its diagonals therefore run inside and cross internally.

Begin a proof by naming the triangles and matching their vertices. List the equal data independently, state a criterion, then extract the required corresponding part. A shared segment is equal to itself; it is a valid side datum, not a reason that arbitrary triangles are congruent.

<a id="isosceles-equivalence"></a>
## 2. Isosceles results and their converses

Here **[isosceles](../foundations/03-figures-and-classification.md#3-classifying-triangles-in-two-ways)** retains its inclusive meaning: at least two equal side lengths. An equilateral triangle is a special case.

### Theorem T-C03-01 — equal sides and equal opposite angles are equivalent in a triangle

For triangle ABC,

$$AB=AC\quad\Longleftrightarrow\quad m\angle ABC=m\angle ACB.$$

**Forward:** [L-C02-01](02-triangle-congruence-criteria.md#3-a-supporting-lemma-needed-before-sss) already proved this from SAS by comparing ABC with ACB.

**Reverse:** given equal angles B and C, compare ABC with ACB. The equal angle pairs exchange B/C and C/B, and the included side BC equals CB. **ASA** gives the swapped correspondence, hence AB = AC. This is a proof of the converse; it was not obtained merely by reversing the original assertion.

**Equilateral consequence:** three equal sides give three equal angles by applying the forward result to the side pairs; their sum makes each angle 60°. Conversely, three equal angles give three equal side lengths by the reverse result. An equilateral triangle is therefore equiangular and acute.

### Worked example 1 — finish the earlier deferred deduction

If AB = AC and angle A is 40°, T-C03-01 gives B = C. The remaining 140° is shared equally, so **B = C = 70°**. This supplies the missing justification identified in [A03, Exercise 11](../angles/03-triangle-angle-theorems.md).

<a id="isosceles-median"></a>
### Median of a triangle

> **Definition — median of a triangle.** A median is a segment joining a vertex to the [midpoint](01-congruence-and-correspondence.md#midpoint) of the opposite side. Every triangle has three medians. A median need not be an [angle bisector](../angles/01-angles-at-a-point-and-on-a-line.md#angle-bisector) or perpendicular to that side; the next theorem uses an isosceles hypothesis.

### Theorem T-C03-02 — an isosceles apex-to-base-midpoint segment is perpendicular and bisects the apex angle

Assume AB = AC and M is the [midpoint](01-congruence-and-correspondence.md#midpoint) of BC. **SSS** gives ABM ≅ ACM: AB = AC, BM = CM and AM is shared. Corresponding parts give equal angles BAM/MAC and equal angles AMB/AMC. The latter form a linear pair, so each is 90°. Thus **AM bisects angle A and AM is perpendicular to BC**.

![An isosceles triangle has equal sides AB and AC, base midpoint M and the common segment AM used in the SSS proof.](../../diagrams/congruence/03-isosceles-median.svg)

*Figure 1. AB = AC and BM = MC are given; AM is shared. The right angle and apex bisection are conclusions of the proof, not additional premises. Schematic.*

## 3. Derive parallelogram properties

<a id="parallelogram-properties"></a>
### Theorem T-C03-03 — parallelogram opposite sides and angles are equal; adjacent angles are supplementary

Let ABCD be a **[parallelogram](../foundations/03-figures-and-classification.md#parallelogram)**. Its definition supplies AB ∥ CD and BC ∥ AD. Draw AC. Alternate angles give BAC = DCA and BCA = DAC. The included side AC is shared, so **ASA gives ABC ≅ CDA**. Corresponding parts give **AB = CD, BC = DA**, and equality of angles B/D.

Co-interior sums along the parallel side pairs make adjacent interior angles supplementary. In particular A + B = 180° and B + C = 180°, hence A = C as well. The corresponding cyclic statements follow by changing the starting vertex.

Because a rectangle is a parallelogram, this also proves the **equal-opposite-side fact accepted in F05**. The argument used parallels, ASA and shared AC; it did not assume that side equality.

<a id="parallelogram-diagonals"></a>
### Theorem T-C03-04 — parallelogram diagonals bisect one another

Let O be the internal intersection of AC and BD. AB = CD by T-C03-03. Alternate angles give BAO = DCO and ABO = CDO. **ASA gives ABO ≅ CDO**, so **AO = CO and BO = DO**. Each diagonal passes through the other's midpoint.

![A parallelogram ABCD has diagonal AC and crossing diagonal BD at O, allowing a comparison of triangles ABO and CDO.](../../diagrams/congruence/03-parallelogram-diagonals.svg)

*Figure 2. Opposite sides are given parallel. The derived opposite-side equality and alternate angles support ABO ≅ CDO. Bisection is the conclusion; the two diagonals are not asserted equal or perpendicular. Schematic.*

<a id="parallelogram-tests"></a>
## 4. Sufficient tests for a parallelogram

### Theorem T-C03-05 — three useful parallelogram tests

**(a) A convex quadrilateral with both opposite side pairs equal is a parallelogram.** Draw AC. From AB = CD, BC = DA and shared AC, **SSS gives ABC ≅ CDA**. The resulting alternate-angle equalities BAC = DCA and BCA = DAC prove both parallel pairs by [A02's converse tests](../angles/02-parallel-lines-and-transversals.md#5-prove-parallelism-using-converses).

**(b) If the diagonals of a simple quadrilateral bisect one another, it is a parallelogram.** Write their common midpoint as O, with A–O–C and B–O–D in that order. **SAS gives AOB ≅ COD** from AO = CO, BO = DO and vertical equality at O. The corresponding angle equality proves AB ∥ CD. Likewise **SAS gives BOC ≅ DOA**, proving BC ∥ AD. The midpoint/intersection data provide the required ray order directly; no separate prior convexity assumption is needed for this test.

**(c) A convex quadrilateral with one opposite side pair both equal and parallel is a parallelogram.** If AB = CD and AB ∥ CD, shared AC and alternate-angle equality BAC = DCA give **SAS: ABC ≅ CDA**. Then BCA = DAC proves BC ∥ AD. Both parallel pairs are now justified.

**Keep the hypotheses together:** in (c), the same opposite pair must be both equal and parallel. A trapezium with unequal parallel bases and equal non-parallel legs does not satisfy that test. One parallel pair alone is not a parallelogram test either.

<a id="standard-definitions"></a>
## 5. Justify the common alternative definitions

### Theorem T-C03-06 — standard rectangle, rhombus and square descriptions agree with F03

**Four right angles imply rectangle.** In a simple quadrilateral with four right angles, AB and CD are perpendicular to BC, so they are parallel by [T-A02-05](../angles/02-parallel-lines-and-transversals.md#corollary-t-a02-05--two-distinct-coplanar-lines-perpendicular-to-the-same-transversal-are-parallel). Similarly AD and BC are perpendicular to AB and hence parallel. The figure is a parallelogram with four right angles: a rectangle. The reverse follows immediately from F03's definition.

**Four equal sides imply rhombus, including the convexity issue.** Let all four sides be equal and let M be the midpoint of AC. Triangles ABC and ADC are isosceles at B and D, respectively. T-C03-02 gives BM ⟂ AC and DM ⟂ AC, so B, M, D lie on the same perpendicular line. Right triangles ABM and ADM have equal hypotenuses AB/AD and common leg AM; **RHS** gives BM = DM. Since B and D are distinct, C01's ray-placement facts put them on opposite sides of M. Thus M is also the midpoint of BD. Test (b) gives a parallelogram; with four equal sides it is a rhombus. This proof did not begin by assuming that an arbitrary four-equal-sided simple quadrilateral was convex. The reverse is part of the rhombus definition.

**Four equal sides and four right angles imply square.** The right-angle argument gives a rectangle, and its equal sides give a square by definition. The reverse follows from the square and rectangle definitions.

These equivalences allow the familiar shorter descriptions after their justification, while the original nested definitions remain consistent.

<a id="rectangle-diagonals"></a>
## 6. Rectangle diagonals: property and converse

### Theorem T-C03-07 — a parallelogram is a rectangle if and only if its diagonals are equal

**Forward:** a rectangle has AB = DC by T-C03-03. Triangles ABC and DCB have those equal sides, common BC and equal included right angles at B/C. **SAS** gives AC = DB. Its diagonals also bisect one another because it is a parallelogram.

**Reverse:** assume a parallelogram has AC = BD. Triangles ABC and BAD have common AB, BC = AD by T-C03-03 and equal third sides AC/BD. **SSS** gives equality of adjacent angles ABC and BAD. They are supplementary, so both are 90°. Opposite angles agree, making all four right. The figure is a rectangle.

The converse needs the **parallelogram** condition. Equal diagonals alone in a general quadrilateral do not give the missing hypotheses.

<a id="rhombus-diagonals"></a>
## 7. Rhombus diagonals: perpendicularity and angle bisection

### Theorem T-C03-08 — rhombus diagonal properties and a parallelogram test

In a rhombus ABCD, O is the midpoint of each diagonal by T-C03-04. Triangle BAD is isosceles at A, with O the midpoint of its base BD. T-C03-02 therefore makes AO perpendicular to BD and a bisector of angle A. Apply the same result at C using triangle BCD, and at B/D using triangles ABC/ADC. Thus **the diagonals are perpendicular and each bisects the two vertex angles it joins**.

**Converse test:** suppose a parallelogram has perpendicular diagonals. Its diagonals already bisect each other. In triangles AOB and COB, AO = CO, BO is shared and the included angles at O are right. **SAS** gives AB = CB. Together with opposite-side equality, all four sides are equal, so the parallelogram is a rhombus.

Perpendicular diagonals without the parallelogram condition are not sufficient; the kite below supplies a counterexample.

![A rectangle has equal bisected diagonals; a rhombus has perpendicular bisected diagonals; a square has both sets of properties.](../../diagrams/congruence/03-diagonal-properties.svg)

*Figure 3. The named families are given. This diagram summarises proved consequences, not additional general quadrilateral tests. The non-square rectangle and non-square rhombus illustrate which extra properties are absent. Schematic.*

<a id="kite-diagonals"></a>
## 8. A kite has a different bisection pattern

### Theorem T-C03-09 — a convex kite's symmetry diagonal perpendicularly bisects the other

Let convex kite ABCD satisfy AB = AD and BC = CD. Shared AC gives **SSS: ABC ≅ ADC**. Hence AC bisects angles A and C, and angles B and D agree.

Let O be the internal diagonal intersection. In triangles ABO and ADO, AB = AD, AO is shared and the included angles BAO/DAO agree. **SAS** gives BO = DO and equal angles AOB/AOD. Those form a linear pair, so both are right. Therefore **line AC perpendicularly bisects BD**.

This is the [perpendicular-bisector relationship defined in C01](01-congruence-and-correspondence.md#bisecting-a-segment-and-its-perpendicular-bisector). It does **not** establish AO = CO. The theorem is stated for a convex kite so the indicated internal rays and intersections have the stated roles. Concave kites require their interior-angle conventions to be handled separately. Rhombi and squares remain included as special kites under our definition.

![A convex kite has perpendicular diagonals. AO is 3 units, OC is 5, and BO and OD are each 4, showing that only BD is bisected.](../../diagrams/congruence/03-kite-axis.svg)

*Figure 4. The equal adjacent-side pairs are marked. AC = 3 + 5 = 8 units and BD = 4 + 4 = 8 units, but AO differs from OC. Even equal and perpendicular diagonals together do not force a general quadrilateral to be a square. Exact supplied lengths; schematic.*

<a id="square-diagonal-test"></a>
### Corollary T-C03-10 — a parallelogram is a square if and only if its diagonals are equal and perpendicular

For a parallelogram, equal diagonals give a rectangle by T-C03-07; perpendicular diagonals give a rhombus by T-C03-08. Being both a rectangle and a rhombus makes it a square. Conversely a square is in both families and has both diagonal properties. Figure 4 explains why the parallelogram hypothesis cannot be omitted.

## 9. Worked applications

**Example 2 — use the right diagonal theorem.** If a parallelogram's diagonals bisect at O and AO = 7 cm, then AC = 14 cm. You cannot conclude BD = 14 cm unless an equal-diagonal fact is also available, for example rectangle membership.

**Example 3 — right angles lead to an angle calculation.** In a rhombus with angle A = 68°, the adjacent angles B/D are 112°. Diagonal AC halves angle A into 34° pieces; BD halves angle B into 56° pieces. Their intersection angles are 90°. Each value has a separate reason: parallel sides, vertex-angle bisection or perpendicularity.

**Example 4 — separate a test from a partial clue.** If a convex quadrilateral has AB = CD and BC = AD, test (a) establishes a parallelogram. If it merely has AB ∥ CD and BC = AD, the equal pair is different from the parallel pair; test (c) does not apply. A non-parallelogram trapezium with equal legs meets the latter data.

## 10. Exercises

State the hypothesis, triangle correspondence and criterion when using congruence. [Full solutions](../../solutions/congruence/03-triangle-and-quadrilateral-proofs.md) give the proof chains.

1. In triangle ABC, AB = AC and angle A = 40°. Find B and C, identifying the theorem now available.
2. In a triangle, angles B and C are each 48°. Which side equality follows, and what is angle A?
3. Explain why an equilateral triangle has three 60° angles and why an equiangular triangle is equilateral.
4. In an isosceles triangle AB = AC, M is the midpoint of BC. Prove that AM is perpendicular to BC and bisects angle A using one congruence.
5. Prove opposite-side equality in a parallelogram using diagonal AC. Which earlier accepted measurement fact does this settle for rectangles?
6. A parallelogram ABCD has AB = 8 cm and BC = 5 cm. Find CD and DA. If angle A = 67°, find B, C and D.
7. In a parallelogram, O is the diagonal intersection, AO = 6 cm and BO = 4 cm. Find AC, BD, CO and DO. Must the diagonals be equal?
8. Prove parallelogram diagonal bisection using ABO and CDO, naming the two angle pairs and included side.
9. A convex quadrilateral has AB = CD and BC = DA. Prove that it is a parallelogram by SSS and two angle converses.
10. A simple quadrilateral has A–O–C and B–O–D with AO = CO and BO = DO. Prove both opposite parallel pairs. Why is proving only one pair insufficient?
11. A convex quadrilateral has AB = CD and AB ∥ CD. Prove the second parallel pair using diagonal AC and SAS.
12. A convex trapezium has unequal parallel bases AB/CD and equal non-parallel legs BC/AD. Why does this not meet test (c)? Use opposite-side equality to explain why the unequal bases rule out a parallelogram.
13. Explain why a simple quadrilateral with four right angles is a rectangle without assuming parallelism first.
14. Explain the role of RHS and the common midpoint M in proving that a four-equal-sided simple quadrilateral is a rhombus. Why must B and D lie on opposite sides of M?
15. A parallelogram has equal diagonals. Prove it is a rectangle using triangles ABC and BAD. What additional hypothesis is missing if only “a quadrilateral has equal diagonals” is given?
16. A rhombus has angle A = 68°. Find B, C, D and the halves of angles A and B made by their diagonals. Give the diagonal intersection angles.
17. A parallelogram has perpendicular diagonals. Prove it is a rhombus using AOB and COB. Does perpendicularity alone suffice in every quadrilateral?
18. In Figure 4, find AC and BD. Which diagonal is bisected, and which is not? Explain why this kite is not a parallelogram even though its diagonals are equal and perpendicular.
19. Prove the convex-kite diagonal result. State exactly which equality your proof does not establish, and why the convexity condition was stated.
20. **Optional challenge — audit a proposed square test.** A proposed rule says, “Equal perpendicular diagonals imply a square.” Use Figure 4 to disprove it. Repair the rule by adding a sufficient hypothesis, and justify the repaired statement in both directions.

## 11. Recap and exit check

Congruence turns independently known equal parts into new equalities. Properties and converse tests have different hypotheses. Parallelograms have bisected diagonals; rectangles add equality, rhombi add perpendicularity and vertex-angle bisection, and squares have both. A general kite has the one-way bisection pattern specified above.

E1. An isosceles triangle has apex angle 32°. Find each base angle.  
E2. A parallelogram diagonal has AO = 5 cm at its midpoint intersection. Find its full length AC.  
E3. A parallelogram has equal and perpendicular diagonals. Classify it.  
E4. A convex kite has AB = AD and BC = CD. Which diagonal perpendicularly bisects which?

[Check the exit answers](../../solutions/congruence/03-triangle-and-quadrilateral-proofs.md#exit-check).

[Next: straightedge-and-compass constructions](04-straightedge-and-compass-constructions.md) · [Topic roadmap](../../CURRICULUM.md)
