# O04 — Tangents

[Previous: cyclic quadrilaterals](03-cyclic-quadrilaterals.md) · [Home](../../README.md) · [Theorems](../../reference/theorems.md) · [Solutions](../../solutions/circles/04-tangents.md)

**Place in the book:** Part VIII, circle geometry.  
**Prerequisites:** [O01's centre distances](01-chords-and-the-centre.md#chord-length-distance), [O02's circle angles](02-angles-subtended-by-arcs-and-chords.md), [O03's cyclic results](03-cyclic-quadrilaterals.md), [C02's RHS criterion](../congruence/02-triangle-congruence-criteria.md#rhs), [M02's Pythagoras](../measurement/02-pythagoras-and-its-converse.md), and [C04's circle-intersection foundation](../congruence/04-straightedge-and-compass-constructions.md#construction-foundations).  
**You will learn to:** prove and apply tangent tests, construct the two tangents from an external point, distinguish tangent lengths from radii, and use the tangent–chord theorem and its converse with the intended ray and side.

**CAPS reference:** Grade 11 accepts radius–tangent perpendicularity as a starting fact for circle geometry and specifies proofs of equal tangents and the tangent–chord theorem, with applicable converses used in problems. This book proves perpendicularity too. See the [source notes](../../reference/caps-cross-reference.md#cyclic-figures-and-tangents).

Suggested sessions: Sections 1–2 for tangent tests and construction, Section 3 for lengths and angles, then Sections 4–5 for tangent–chord reasoning. The geometric proof of perpendicularity repeats K04's distance argument so this topic route does not require analytic geometry.

## Diagnostic — choose your route

1. How many circle points does a tangent line have?
2. If a circle has radius 5 cm, what happens to a line at perpendicular centre distance 4 cm?
3. A right triangle has hypotenuse 13 cm and one leg 5 cm. Find the other leg.

**Answers:** exactly one; it is a secant, meeting the circle twice; 12 cm. If secure, read the proof and side conventions, then attempt Exercises 9–22.

<a id="radius-tangent"></a>
## 1. Tangency is an intersection condition

**Recall — [tangent and point of contact](../coordinates/04-circle-equations.md#tangent-secant).** A tangent is a complete line meeting a positive-radius circle in exactly one point, its point of contact. A secant meets it in two distinct points. A short drawn segment that appears to touch the circle does not establish this all-line condition.

### Theorem T-O04-01 — radius–tangent perpendicularity and converse

**A line through a circle point A is tangent there if and only if it is perpendicular to radius OA.** In particular, there is exactly one tangent at each circle point.

Let H be the perpendicular foot from O to a candidate line ℓ and put d = OH. For a point X on ℓ, Pythagoras gives **OX² = d² + HX²**. When X = H or O = H, the same equation holds directly from distances, without calling the degenerate figure a triangle. Thus OX = r precisely when

$$HX^2=r^2-d^2.$$

If d < r there are two positions, one on each side of H; if d = r there is just H; if d > r there is no position. Therefore a tangent has **d = r** and its only contact is H, making OA perpendicular to ℓ. Conversely, if ℓ is perpendicular to OA at A, its foot is A and d = r, so A is its only circle point. The unique perpendicular to OA through A is the unique tangent.

This proves both directions, including the centre-on-line case d = 0, which is a diameter secant rather than a tangent. [K04](../coordinates/04-circle-equations.md#tangent-secant) gave this same geometric classification before deriving tangent equations.

![A radius meets a tangent at a right angle; all other points on the tangent are farther from the centre.](../../diagrams/circles/04-radius-tangent.svg)

*Figure 1. OA = r, but OX > r for every other tangent point X. The line touches only at A. Schematic.*

### Worked example 1 — a sufficient test needs the contact point

OA = 7 cm and A is on the circle. A line through A perpendicular to OA is tangent by the converse. A line perpendicular to OA through its midpoint has centre distance 3.5 cm < 7 cm, so is a secant instead. Merely being perpendicular to a radius somewhere is insufficient: it must be **at the radius's circle endpoint**.

<a id="external-tangent-construction"></a>
## 2. Construct all tangents from an external point

Let P be outside the circle, so OP > r. A tangent contact A must satisfy OA ⟂ PA. Thus ∠OAP = 90°, placing A on the circle with diameter OP by the [semicircle converse](02-angles-subtended-by-arcs-and-chords.md#semicircle-angle). It must also lie on the original circle.

### Theorem T-O04-02 — tangent count and exact construction

**From an external point there are exactly two tangents to a circle.** Construct M, the midpoint of OP, and the auxiliary circle centred at M with radius R = OP/2. Its intersections A and B with the original circle give the two tangent lines PA and PB.

**Existence:** the centres O and M are R apart. Since 0 < r < OP = 2R, the strict inequalities **|R − r| < R < R + r** hold. The accepted [two-circle intersection classification E-CX1](../congruence/04-straightedge-and-compass-constructions.md#construction-foundations) therefore gives exactly two intersections A, B, on opposite sides of OP.

**Correctness:** each intersection lies on the circle with diameter OP, so OAP and OBP have right angles at A and B. T-O04-01 makes PA and PB tangents to the original circle. Their contacts differ, hence their tangent lines differ: one line cannot be tangent at two different points.

**Completeness:** every tangent contact must be on both circles by the right-angle converse. These circles have only the two intersections already found. Thus no tangent has been omitted.

If P is **on** the circle, exactly one tangent passes through it, the perpendicular to OP there. A tangent through P could not touch at a different point without having two circle points. If P is **inside**, no tangent passes through it: a tangent's right triangle would require OP² = r² + PA² ≥ r², contrary to OP < r. The case P = O is also excluded directly, since every line through O is a diameter secant. The auxiliary-circle construction above is for external points; do not apply its two-intersection proof at the boundary.

![The original circle and the circle with diameter OP intersect at the two possible tangent contacts A and B.](../../diagrams/circles/04-construct-tangents.svg)

*Figure 2. The dashed auxiliary circle establishes both contacts and both right angles. The two-circle classification supplies existence. Schematic.*

<a id="equal-tangents"></a>
## 3. Two tangents give congruent right triangles

> **Definition — tangent segment from an external point.** If P is external and A is a contact point, the segment PA joins P to that contact. Its length PA is called a tangent length from P. The whole tangent line is infinite; it has no finite length PA.

### Theorem T-O04-03 — equal tangent lengths and angle bisectors

**Tangents from the same external point have equal tangent lengths.** In right triangles OAP and OBP, OA = OB = r, OP is the common hypotenuse, and right angles occur at the contacts. **RHS** gives OAP ≅ OBP, so **PA = PB**. Corresponding angles also show that ray PO bisects ∠APB and ray OP bisects the non-reflex central angle AOB. The contacts are on opposite sides of OP by the construction, so these are interior bisectors.

Pythagoras supplies a useful length relation:

$$PA=PB=\sqrt{OP^2-r^2}\qquad(OP>r).$$

The two right angles in convex quadrilateral OAPB give **∠APB + ∠AOB = 180°**, where AOB is its non-reflex central reading. Alternatively, O, A, P, B are concyclic by the opposite-right-angle test; their circle has diameter OP. Do not confuse that auxiliary circle with the original one: P is not on the original circle. In Figure 3, **θ (theta)** labels the central-angle measure and **φ (phi)** the tangent-angle measure, both in degrees; thus θ + φ = 180°.

![Two tangent segments from P are equal, OP bisects the angles at P and O, and the tangent angle supplements the smaller central angle.](../../diagrams/circles/04-equal-tangents.svg)

*Figure 3. OA and OB are radii; PA and PB are the equal tangent segments. These are two different equality groups. Schematic.*

### Worked example 2 — keep the hypotenuse in the right place

For r = 5 cm and OP = 13 cm, **PA = PB = √(169 − 25) = 12 cm**. OP is the hypotenuse, not a tangent segment. If another problem gives r = 9 cm and PA = 12 cm, then **OP = √(81 + 144) = 15 cm**.

### Worked example 3 — central and tangent angles

Two contacts A and B have minor central angle ∠AOB = 128°. Their tangents meet at an external point P. Then **∠APB = 180° − 128° = 52°**, and its bisector PO gives ∠APO = **26°**. The base angles of isosceles triangle APB are **64°** each. These are distinct angle relationships in different triangles.

<a id="tangent-chord"></a>
## 4. The tangent–chord theorem: choose the ray

> **Definition — alternate segment for a tangent–chord angle.** For chord AB and a chosen tangent ray AT at A, the alternate segment is the circular segment on the opposite side of line AB from T. Its inscribed-angle vertex C lies on that open arc, excluding A and B.

The line AB divides the plane into two sides. This side test refers to the **chord line**, not the tangent line. Both tangent rays lie on the same tangent line but on opposite sides of AB.

### Theorem T-O04-04 — tangent–chord theorem

**Let A, B, C be distinct points on a circle. If AT is a ray of the tangent at A, with T and C on opposite sides of line AB, then ∠TAB = ∠ACB.** These are ordinary angle readings strictly between 0° and 180°; a selected tangent–chord angle can be obtuse.

**Proof:** draw diameter AD. If B = D, the tangent is perpendicular to AB, and every inscribed angle on diameter AB is right, proving the result directly.

Suppose B ≠ D. By the semicircle theorem ∠ABD = 90°. Write δ = ∠DAB and ε = ∠ADB. The triangle sum gives **δ + ε = 90°**. Radius OA follows ray AD, so the tangent is perpendicular to AD.

Choose tangent ray AU on the opposite side of line AB from D. At A, its angle with AB is the complement of δ, hence **∠UAB = 90° − δ = ε**. If C is on D's side of AB, the same-segment theorem gives ∠ACB = ∠ADB = ε, so AU is the required tangent ray and the angles match.

If C is on the opposite side of AB from D, use the other tangent ray AV. Its angle with AB is **180° − ε** by the linear-pair sum. The opposite-arc result gives **∠ACB = 180° − ∠ADB = 180° − ε**. Again the chosen ray, now AV, gives the required equality. If C = D, the first equality is direct. This covers both vertex sides and the diameter boundary case.

![Two tangent rays at one contact give supplementary tangent-chord angles, each matching an angle in the segment on its opposite side of the chord.](../../diagrams/circles/04-tangent-chord.svg)

*Figure 4. One ray gives 45° and the other 135°. Each matches a different open arc of the same chord. Schematic.*

### Worked example 4 — use the circle point on the specified side

AT is tangent at A, ∠TAB = 37°, and C is a circle point opposite T across AB, in the **[alternate segment](#tangent-chord)**. Then **∠ACB = 37°**. A circle point D on T's side of AB gives **∠ADB = 143°**, since the two intercepted-arc angles are supplementary. Reversing the tangent ray also changes its angle with AB from 37° to 143°.

<a id="tangent-chord-converse"></a>
## 5. An angle test for tangency

### Theorem T-O04-05 — tangent–chord converse

**Let A, B, C be distinct points on a known circle. A line through A contains a ray AT with T and C on opposite sides of line AB. If ∠TAB = ∠ACB, then the line AT is tangent to the circle at A.**

Construct the unique actual tangent at A by T-O04-01. Its ray AU on the side of AB opposite C has **∠UAB = ∠ACB**, by the forward tangent–chord theorem. Thus AT and AU lie in the same specified half-plane and make the same opening with AB. The [unique-ray placement fact](../congruence/01-congruence-and-correspondence.md#placement-facts) makes them the same ray. Their complete lines coincide, proving tangency.

The proof uses an existing tangent and a uniqueness argument. It does not assume that the candidate line is tangent. The side condition distinguishes the candidate ray from a second ray with the same undirected angle reading on the other side of AB.

![A tangent ray and a secant ray can have the same angle with a chord when the side condition is omitted.](../../diagrams/circles/04-converse-side.svg)

*Figure 5. Both ∠UAB and ∠SAB are 45°. The ray AU is opposite C across AB and is tangent; AS lies on C's side and its line is a diameter secant. Schematic.*

### Worked example 5 — prove before applying

A, B, C lie on a circle. Ray AT is opposite C across AB, and ∠TAB = ∠ACB = 48°. The **converse** establishes that AT is tangent at A. If the radius is 6 cm and an external point T on this ray satisfies OT = 10 cm, the radius–tangent right angle then gives **AT = √(100 − 36) = 8 cm**. Equal angles establish the tangent; the right triangle supplies its length.

![An angle equality first establishes a tangent, after which the radius and centre distance determine a tangent length.](../../diagrams/circles/04-proof-sequence.svg)

*Figure 6. A known circle, the stated opposite-side placement and an angle equality are the premises. The right angle and the length calculation follow. Schematic.*

## 6. Exercises

Use full angle names where a tangent, radius and chord meet. Exercises 1–8 practise lengths and angles; 9–21 include proofs, construction and error analysis. Exercise 22 is optional. [Full solutions](../../solutions/circles/04-tangents.md) give all cases.

1. A circle has radius 8 cm. Classify lines at perpendicular centre distances 6, 8 and 10 cm as secant, tangent or disjoint. How many circle points does each have?
2. A is on a radius-7 circle. Why is the line perpendicular to OA at A tangent? What if it is drawn perpendicular through the midpoint of OA instead?
3. P is external, OP = 17 cm and r = 8 cm. Find both tangent lengths from P.
4. A tangent segment PA has length 24 cm and the radius is 7 cm. Find OP.
5. OP = 10 cm and tangent length PA = 6 cm. Find the radius.
6. Two tangent contacts A and B have minor central angle 146°. Their tangents meet at P. Find ∠APB, ∠APO and the two base angles in triangle APB.
7. The angle between two tangent segments PA and PB is 72°. Find the minor central angle AOB and ∠AOP.
8. Ray AT is tangent at A, ∠TAB = 29°, and circle point C is on the opposite side of AB from T. Find ∠ACB. What would a circle point on T's side give?
9. **Explain** why “a tangent is perpendicular to a radius” needs the words “at the point of contact” to be a sufficient tangent test.
10. Give the number of tangents through a point P (a) inside, (b) on, (c) outside a positive-radius circle. Explain all three, including P at the centre.
11. Construct the tangents from an external point P to a circle with centre O. State why every constructed contact is correct and why no contact is missing.
12. **Prove** equal tangent lengths from one external point using RHS. Identify the common hypotenuse and the equal legs.
13. PA and PB are tangents, PA = 3x + 2 cm and PB = 5x − 8 cm. Find x and both lengths. If r = 5 cm, find OP exactly.
14. **Prove** ray PO bisects the angle between PA and PB. Why must the interior placement be checked in addition to equal angle readings?
15. AB is a diameter, and AT is tangent at A. For any other circle point C, find ∠TAB and ∠ACB. How does this fit the tangent–chord theorem?
16. A, B, C lie on a known circle. Ray AT is opposite C across AB and ∠TAB = ∠ACB = 62°. Prove AT tangent. State which converse you use.
17. **Error analysis.** A learner claims that ∠TAB = ∠ACB alone proves tangency. Use the tangent and diameter-secant example of Figure 5 to explain the missing condition.
18. AT is tangent at A, and T and C are opposite across AB. Suppose ∠TAB = (4x + 3)° and ∠ACB = (7x − 18)°. Find x, both angles and the angle for the other tangent ray.
19. From external P, tangents meet at A and B. Prove O, A, P, B are concyclic, and identify the diameter of that auxiliary circle. Is P on the original circle?
20. P lies outside a radius-5 circle with OP = 13 cm. A and B are the contacts. Find the perimeter of quadrilateral OAPB. Distinguish its two equal-side pairs.
21. **Explain** why the two-intersection construction in Section 2 requires OP > r. What happens to its auxiliary-circle intersections when OP = r? What changes when P = O?
22. **Optional challenge — a shared tangent line.** Two circles with distinct centres O₁ and O₂ share the same tangent line at the same point A. Prove O₁, A, O₂ are collinear. If their radii are 3 cm and 7 cm, find the possible centre distances and explain the two configurations.

## 7. Recap and exit check

A tangent is defined by exactly one circle intersection. Centre distance proves its perpendicular-radius test in both directions. An external point gives two contacts, found by a diameter-circle construction, and two equal tangent lengths. The tangent–chord theorem matches the chosen tangent ray with the segment **opposite it across the chord**. Its converse establishes a tangent only after all the circle, angle and side conditions are checked.

E1. Radius 12 cm, OP = 13 cm: find the tangent length.  
E2. Minor central contact angle 104°: find the angle between the two tangent segments.  
E3. A tangent–chord angle is 112°. What is the angle at a circle point in its alternate segment?  
E4. Which extra placement condition accompanies equal angles in the tangent–chord converse?

[Exit answers](../../solutions/circles/04-tangents.md#exit-check).

**Next planned:** O05–O06, chord/secant products, power of a point and a circle proof workshop; see the [roadmap](../../CURRICULUM.md).
