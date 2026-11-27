# O03 — Cyclic quadrilaterals

[Previous: circle angles](02-angles-subtended-by-arcs-and-chords.md) · [Home](../../README.md) · [Theorems](../../reference/theorems.md) · [Solutions](../../solutions/circles/03-cyclic-quadrilaterals.md)

**Place in the book:** Part VIII, circle geometry.  
**Prerequisites:** [O02's intercepted-arc and same-segment results](02-angles-subtended-by-arcs-and-chords.md), [A04's quadrilateral angles](../angles/04-quadrilateral-and-polygon-angles.md), [C02's congruence criteria](../congruence/02-triangle-congruence-criteria.md), [C05's unique circumcircle](../congruence/05-why-constructions-work-and-loci.md#10-equal-distances-from-three-non-collinear-points), and [F04's implication and converse](../foundations/04-mathematical-statements-and-reasoning.md#converse). Reflection preserves distances and angles by [C01's movement foundation](../congruence/01-congruence-and-correspondence.md#accepted-movement-foundation-e-r1).\
**You will learn to:** prove opposite-angle and exterior-angle relationships, establish that points lie on one circle from angle data, and apply each result in the correct direction.

**CAPS reference:** the cyclic opposite-angle theorem has a Grade 11 proof treatment; applicable converses are used in problems. The proof route below is the book's presentation. See the [source notes](../../reference/caps-cross-reference.md#cyclic-figures-and-tangents).

Suggested sessions: Sections 1–2 for forward results, Section 3 for the converse proof, then Sections 4–5 for tests and special quadrilaterals. The longer converse argument is a study in proving a test rather than reversing a theorem without justification.

## Diagnostic — choose your route

1. What do supplementary angles total?
2. Does the same-segment theorem assume that its four points lie on one circle?
3. Does every non-degenerate triangle have exactly one circumcircle?

**Answers:** 180°; yes; yes. If secure, read the converse proof carefully, then attempt Exercises 9–22.

<a id="cyclic"></a>
## 1. One circle through all four vertices

> **Definitions — concyclic points and cyclic quadrilateral.** Distinct points are **concyclic** when one circle passes through all of them. A **cyclic quadrilateral** has four distinct vertices on one circle, joined in their circular boundary order. Its sides form a simple convex quadrilateral. A crossed joining order does not name that quadrilateral.

The circle passes through the vertices, not usually the side midpoints. Its centre can lie inside or outside the quadrilateral. A disk is convex, and no three distinct circle points are collinear; joining four circle points in circular order therefore gives the stated convex boundary.

Write ABCD for the boundary order. Its opposite angle pairs are ∠DAB with ∠BCD, and ∠ABC with ∠CDA. Keep all three letters when there is a diagonal or an exterior ray in the drawing.

![A cyclic quadrilateral has its vertices in circular order, and a diagonal separates the other two vertices.](../../diagrams/circles/03-cyclic-arcs.svg)

*Figure 1. B and D lie on opposite sides of diagonal AC. Their angles intercept the two routes between A and C completing the circle. Schematic.*

<a id="cyclic-angle-theorems"></a>
## 2. Opposite angles and an exterior angle

### Theorem T-O03-01 — cyclic opposite and exterior angles

**Opposite angles of a [cyclic quadrilateral](#1-one-circle-through-all-four-vertices) are supplementary.** In ABCD, ∠ABC intercepts the arc AC through D, while ∠ADC intercepts the arc AC through B. These two arcs complete 360°. By [T-O02-01](02-angles-subtended-by-arcs-and-chords.md#2-why-the-angle-at-the-circumference-is-half-the-intercepted-arc), their half-measures therefore total **180°**. The same reasoning using diagonal BD proves the other opposite pair is supplementary.

**An exterior angle formed by extending a side equals the opposite interior angle.** Extend AB beyond B to E. The [linear-pair sum](../angles/01-angles-at-a-point-and-on-a-line.md#3-straight-line-sums) gives ∠EBC = 180° − ∠ABC. The opposite-angle result gives ∠ADC = 180° − ∠ABC too. Hence **∠EBC = ∠ADC**.

![An extended side of a cyclic quadrilateral gives an exterior angle equal to the opposite interior angle.](../../diagrams/circles/03-exterior-angle.svg)

*Figure 2. A–B–E is a straight order. The marked angle at B is exterior; the matching angle at D is interior. Schematic.*

### Worked example 1 — solve, then check the other pair

ABCD is cyclic. Suppose ∠DAB = (3x + 10)° and ∠BCD = (5x − 6)°. Their sum is 180°, so **8x + 4 = 180**, giving **x = 22**. The two angles are **76° and 104°**. If ∠ABC = 68°, then ∠CDA = **112°**. The four angles total 360°, as they should. Extending AB beyond B gives an exterior angle of **112°** at B.

The whole-quadrilateral sum is a useful check, but it alone does not prove cyclicity: every convex quadrilateral has angle sum 360°.

<a id="concyclicity-tests"></a>
## 3. Prove the angle tests before using them

We want to start with four points and establish a common circle. Their two triangles already have circumcircles by C05. The question is whether those two circles are the same.

### Lemma L-O03-01 — a chord and a viewing angle determine the circumradius

Let APB and AQB be non-degenerate triangles sharing AB. Write β = ∠APB and γ = ∠AQB. **If β = γ or β + γ = 180°, their circumcircles have equal radii.**

If either angle is 90°, the stated condition makes both 90°. [T-O02-03](02-angles-subtended-by-arcs-and-chords.md#5-a-diameter-gives-a-right-angle--and-conversely) places each triangle on the circle with diameter AB, so their circumcircles are already the same.

Otherwise, the minor central angle for chord AB is **2β when β < 90°**, or **360° − 2β when β > 90°**, by the intercepted-arc theorem. Equal or supplementary β and γ give the same minor central reading θ, strictly between 0° and 180°. If the circumcentres are O and N, triangles OAB and NAB are non-degenerate isosceles triangles. Both have base angles **(180° − θ)/2** and the same base AB. **ASA** makes them congruent, giving OA = NA: equal circumradii. This proves the lemma directly in the main route; it does not rely on an optional exercise.

### Theorem T-O03-02 — same-chord tests for concyclicity

Let A, B, P, Q be four distinct points, with P and Q off line AB.

- **Same side:** if P and Q are on the same side of AB and ∠APB = ∠AQB, then the four points are concyclic.
- **Opposite sides:** if P and Q are on opposite sides of AB and ∠APB + ∠AQB = 180°, then the four points are concyclic.

**Proof of both tests.** Take the circumcircles of APB and AQB, with centres O and N. The lemma gives a common radius r. Both centres lie on AB's perpendicular bisector. If M is the midpoint of AB, Pythagoras gives **OM² = NM² = r² − (AB/2)²**, with a centre at M handled directly. Thus the centres either coincide or are reflections of each other across AB: on that bisector, equal distances from M permit only those positions.

If they coincide, the circles have one centre and radius and are the same, proving the claim. Suppose instead that they are distinct reflected centres. Reflection across AB fixes A and B and maps the first circle to the second, since it preserves distances. Let P′ be the reflection of P. It lies on the second circle, on the opposite side of AB from P, and ∠AP′B = β. The prime labels a reflected image point.

**For the same-side test,** Q and P′ lie on opposite sides of AB on the second circle. O02's opposite-arc result gives **∠AQB + ∠AP′B = 180°**. Both angles equal β, so β = 90°.

**For the opposite-side test,** Q and P′ lie on the same side of AB on the second circle. If they are distinct, the same-segment theorem gives ∠AQB = ∠AP′B; if Q = P′, that equality is direct. The hypothesised supplementary angles now give **β + β = 180°**, again β = 90°.

But when β = 90°, the lemma's diameter case already makes both centres the midpoint M. They cannot be distinct. This contradiction rules out the reflected-centre alternative and proves both tests. The forward same-segment theorem was used only on a circle whose points were already known to lie on it.

![Two possible equal-radius centres lie on the perpendicular bisector of AB and reflect across AB; reflecting P identifies the wrong-circle alternative.](../../diagrams/circles/03-converse-centres.svg)

*Figure 3. The two circles illustrate the alternative that the angle conditions rule out. A and B are fixed by reflection; P becomes P′. The proof also checks the 90° boundary case. Schematic.*

### Worked example 2 — use equal angles to establish the circle

P and Q are on the same side of AB, and the measured data are exact: ∠APB = ∠AQB = 54°. The **same-side converse test** establishes a circle through A, B, P, Q. We may now use forward circle theorems on that circle. Equality alone would not select one circle if P and Q were on opposite sides of AB, as Exercise 12 explores.

<a id="cyclic-quadrilateral-tests"></a>
## 4. Tests for a convex quadrilateral

### Theorem T-O03-03 — opposite-angle and exterior-angle converses

**A convex quadrilateral is cyclic if and only if one pair of opposite angles is supplementary.** The forward direction is T-O03-01. Conversely, in convex ABCD, B and D lie on opposite sides of AC. If ∠ABC + ∠ADC = 180°, the opposite-side test T-O03-02 supplies the common circle. The known convex boundary order agrees with its circular order. One opposite pair suffices; the quadrilateral sum then makes the other pair supplementary as well.

**Equivalently, an exterior angle equals its opposite interior angle.** For A–B–E, if ∠EBC = ∠ADC, the linear-pair sum gives ∠ABC + ∠ADC = 180°, so the preceding converse establishes cyclicity. The extension and the opposite vertex must be correctly identified.

![Two right angles at B and D are opposite angles of a convex quadrilateral, proving it cyclic with diameter AC.](../../diagrams/circles/03-two-right-angles.svg)

*Figure 4. ∠ABC = ∠ADC = 90° establishes cyclicity. Independently, each right-angle converse puts its vertex on the diameter-AC circle. The circle is a conclusion. Schematic.*

### Worked example 3 — distinguish a test from a failed test

A convex quadrilateral has boundary angles **72°, 105°, 108°, 75°**. Its opposite pairs are 72° + 108° and 105° + 75°, each 180°, so it is cyclic. Angles **80°, 100°, 110°, 70°** also total 360°, but their opposite sums are 190° and 170°. This quadrilateral is not cyclic, by the forward theorem's necessary condition.

<a id="cyclic-parallelogram"></a>
## 5. Which parallelograms are cyclic?

### Theorem T-O03-04 — a parallelogram is cyclic exactly when it is a rectangle

In a cyclic parallelogram, opposite angles are equal by [C03](../congruence/03-triangle-and-quadrilateral-proofs.md#theorem-t-c03-03--parallelogram-opposite-sides-and-angles-are-equal-adjacent-angles-are-supplementary) and supplementary by T-O03-01. Each is therefore 90°, making a rectangle. Conversely, a rectangle has opposite angles 90° + 90° = 180°, so T-O03-03 makes it cyclic.

A rhombus is a parallelogram too. Consequently **a rhombus is cyclic exactly when it is a square**: a cyclic rhombus must also be a rectangle, and a square is a cyclic rectangle. “All four sides are equal” alone does not establish a circle.

![A rectangle lies on a common circle, while a rhombus with sixty and one hundred twenty degree angles fails the cyclic opposite-angle test.](../../diagrams/circles/03-parallelogram-test.svg)

*Figure 5. A 60°–120° rhombus has opposite sums 120° and 240°, so is not cyclic. Schematic.*

### Worked example 4 — establish the circle before chasing angles

In convex ABCD, ∠ABC = ∠ADC = 90° and ∠BAC = 28°. The opposite right angles establish cyclicity. B and D lie on opposite sides of diagonal AC, so that diagonal does not give same-segment equality. Use chord BC instead: A and D lie on the same side of line BC in this convex cyclic order. Same-segment equality gives **∠BDC = ∠BAC = 28°**. Matching the actual endpoints prevents applying a correct theorem to the wrong chord.

![Two right angles establish a common circle; angles at A and D sharing chord BC then match.](../../diagrams/circles/03-proof-sequence.svg)

*Figure 6. First establish cyclicity using diagonal AC. Then apply same-segment equality using chord BC. Schematic.*

## 6. Exercises

State whether you are using a forward theorem or its converse. Exercises 1–8 practise calculations and tests; 9–21 include explanations and proofs. Exercise 22 is optional. [Full solutions](../../solutions/circles/03-cyclic-quadrilaterals.md) give the reasons.

1. ABCD is cyclic, with ∠DAB = 83° and ∠ABC = 107°. Find the other two interior angles.
2. In cyclic ABCD, opposite angles at A and C are (4x + 7)° and (6x − 17)°. Find x and both angles.
3. In cyclic ABCD, A–B–E is straight and ∠ADC = 118°. Find ∠EBC and ∠ABC.
4. A convex quadrilateral has angles 65°, 115°, 115°, 65° in boundary order. Is it cyclic? Explain using opposite pairs.
5. A convex quadrilateral has angles 80°, 100°, 110°, 70° in boundary order. Is it cyclic? Does the 360° total decide this?
6. In convex ABCD, A–B–E is straight, ∠EBC = 73° and ∠ADC = 73°. Prove cyclicity and find ∠ABC.
7. P and Q are on the same side of AB, off its line, and four points are distinct. If ∠APB = ∠AQB = 47°, what may you conclude? Name the converse used.
8. P and Q are on opposite sides of AB, with ∠APB = 64° and ∠AQB = 116°. Prove the four points are concyclic.
9. Convex ABCD has right angles at B and D. Prove it is cyclic and identify a diameter.
10. **Prove** that one supplementary opposite pair in a convex quadrilateral makes the other pair supplementary, without first using a circle theorem.
11. **Error analysis.** “Every quadrilateral has angle sum 360°, so every quadrilateral is cyclic.” Give a numerical counterexample and identify the missing condition.
12. **Placement matters.** Let AB be a chord of a circle, P a point on its major arc, and Q the reflection of P across AB. Suppose ∠APB = 50°. Prove ∠AQB = 50°, but show that A, B, P, Q do not lie on one circle.
13. Why does the equal-angle converse need the 90° case handled separately when it uses triangles formed by the circumcentre and chord endpoints?
14. **Prove** that a cyclic parallelogram is a rectangle, and prove the converse.
15. Can a non-square rhombus be cyclic? Give a proof rather than relying on appearance.
16. Is every kite cyclic under the book's inclusive kite definition? Use a 60°–120° rhombus to decide. Are some kites cyclic?
17. In cyclic ABCD, ∠BAC = 35°. Find ∠BDC and name the common chord. Explain why A and D satisfy the same-side condition.
18. Convex ABCD has ∠ABC = 90°, ∠ADC = 90° and ∠CAD = 24°. Find ∠CBD after establishing cyclicity.
19. In cyclic ABCD, ∠DAB = (2x + 15)° and ∠BCD = (3x + 5)°. Find x, then find the exterior angle at C obtained by extending BC beyond C.
20. In the proof of T-O03-02, why are two equal-radius circumcentres constrained to be either the same point or reflections across AB? Explain the role of the perpendicular bisector and non-negative distance.
21. Distinct P, Q are on opposite sides of AB and satisfy ∠APB = ∠AQB. Prove the four points are concyclic **if and only if** that common angle is 90°.
22. **Optional challenge — two converse routes.** In a convex quadrilateral ABCD, let ∠BAC = ∠BDC and ∠BCA = ∠BDA. Show that either equality alone establishes cyclicity, with the correct common chord and side condition. Must diagonal AC be a diameter?

## 7. Recap and exit check

Cyclic quadrilaterals have supplementary opposite angles and matching exterior/opposite interior angles. For a convex quadrilateral either condition is also a sufficient test, because its converse has now been proved. Same-side equal-angle and opposite-side supplementary-angle tests establish a common circle. Keep the order **given geometry → converse test → known circle → forward consequences**.

E1. A cyclic quadrilateral has angle A = 119°. Find opposite angle C.  
E2. A convex quadrilateral has an exterior angle of 68° and its opposite interior angle is 68°. Is it cyclic?  
E3. Which parallelograms are cyclic?  
E4. Equal angles viewing AB establish a circle under what vertex-side condition?

[Exit answers](../../solutions/circles/03-cyclic-quadrilaterals.md#exit-check) · [Next: tangents](04-tangents.md)
