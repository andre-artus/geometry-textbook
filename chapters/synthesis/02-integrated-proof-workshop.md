# P02 — Integrated proof workshop

[Previous: proof methods](01-further-proof-methods.md) · [Home](../../README.md) · [Solutions](../../solutions/synthesis/02-integrated-proof-workshop.md)

**Place:** Part X. **Prerequisites:** [P01 methods](01-further-proof-methods.md), [K05 general coordinates](../coordinates/05-coordinate-proofs-and-transformation-rules.md), [O06 circle workshop](../circles/06-circle-proof-workshop.md), [T04 triangle rules](../trigonometry/04-general-triangle-rules.md), and [S03 midpoint theorem](../similarity/03-midpoints-medians-and-right-triangles.md#midpoint-theorem).  
**Goals:** choose useful auxiliary objects, connect several proved results, compare methods, and establish existence/uniqueness where a new circle is constructed.

**CAPS reference:** this is a synthesis chapter with unassigned introduction grades for its particular extensions. Existing similarity, circle and triangle-rule treatments are linked in the [reference](../../reference/caps-cross-reference.md).

## Diagnostic

1. What connects the midpoints of two triangle sides? 2. How is perpendicular distance to a side measured? 3. Does the greatest sampled area prove a global maximum?

**Answers:** a parallel half-length segment; by its perpendicular foot on the supporting line; no. Try each worked problem before reading its proof. Use the separate solutions after attempting the exercises.

<a id="midpoint-parallelogram"></a>
## 1. Midpoints reveal a hidden parallelogram

Let ABCD be a convex quadrilateral. Let E, F, G, H be the midpoints of AB, BC, CD, DA, respectively.

### Theorem T-P02-01 — midpoint parallelogram and its area

**EFGH is a parallelogram with area half that of ABCD.** In triangles ABC and CDA the midpoint theorem gives **EF ∥ AC**, **HG ∥ AC**, and both lengths AC/2. Similarly FG and HE are parallel to BD and each has length BD/2. The original diagonals are non-parallel, so this gives a non-degenerate parallelogram.

For area, the four corner triangles AEH, BFE, CGF, DHG have respectively one quarter of the areas of ABD, ABC, BCD, CDA, by the length-factor-squared rule. Those four larger triangle areas sum to **twice** the quadrilateral area K: each diagonal separately partitions it into two triangles. Thus the corner triangles total K/2, leaving **area(EFGH) = K/2**. Convexity ensures this inside partition has no overlaps or missing regions.

![Four side midpoints form a parallelogram whose side directions follow the original diagonals.](../../diagrams/synthesis/02-midpoint-parallelogram.svg)

*Figure 1. The original quadrilateral need not itself be a parallelogram. Schematic.*

This gives useful criteria: equal original diagonals make EFGH a **rhombus**, and perpendicular original diagonals make it a **rectangle**. These follow from its half-diagonal side lengths and parallel directions; a general quadrilateral with equal diagonals need not be a rectangle.

<a id="incentre"></a>
## 2. Construct an incircle, with all three existence tasks

> **Definitions — incentre and incircle.** The incentre is the intersection of a triangle's three internal angle bisectors. Its incircle is the circle inside the triangle tangent to all three side segments. It differs from the circumcentre/circumcircle through the vertices. We now prove that this intersection and circle exist uniquely.

### Lemma L-P02-01 — an internal angle bisector gives equal line distances

Take a point I strictly along the internal bisector of an angle less than 180°. Its perpendicular feet on the two arm lines lie forward from the vertex, because each half-angle is acute. The two right triangles have a common hypotenuse and equal vertex angles; AAS gives congruence and equal perpendicular distances. This uses line distances, not arbitrary slant distances to points on the sides.

### Theorem T-P02-02 — unique incentre and incircle; K = rs

Construct internal bisectors at A and B. Their positive openings A/2 and B/2 total less than 180°, so C04's meeting-ray foundation E-CX3 gives an intersection I. It lies above AB inside both original vertex wedges and hence strictly inside triangle ABC. The lemma gives equal distances from I to AB/AC and to AB/BC, so its perpendicular distances to all three side lines equal one positive value r.

The disk centred at I with radius r cannot cross any side line: a segment from I to a point beyond that line would first meet the line at distance at least r and then continue farther. Hence the disk lies in the intersection of the triangle's three interior half-planes. Its perpendicular contact feet therefore lie on the side segments. A foot cannot be a vertex: that would give the circle two different tangent lines at one point, contrary to O04's unique tangent. Thus all three contacts are interior to the sides and the radius-perpendicular test proves tangency.

At C, the two contact-foot right triangles have common hypotenuse CI and equal radius legs r, so RHS gives equal angles at C. Thus I also lies on C's internal bisector, proving concurrency. Any other circle inside and tangent to all three sides has its centre on the internal bisectors at A and B by the same RHS argument. Their unique intersection is I and their side distance fixes r. This proves uniqueness too.

Join I to the vertices. The three triangle heights are r, so **K = r(a + b + c)/2 = rs**, where the **semiperimeter s** means half the perimeter. This r is the **inradius**, distinct from the circumradius R.

![The internal angle bisectors meet at a point with equal perpendicular distances to all three sides.](../../diagrams/synthesis/02-incircle.svg)

*Figure 2. Perpendicular radii to the three contacts supply the equal heights in K = rs. Schematic.*

For the 6–8–10 triangle, K = 24 and s = 12, giving **r = 2**. Its circumradius is 5, from the right-triangle hypotenuse midpoint. Two circles serve different conditions.

<a id="rectangle-maximum"></a>
## 3. Prove a maximum without calculus

### Theorem T-P02-03 — fixed-perimeter rectangles

For perimeter p > 0, write the rectangle sides as x and p/2 − x, with **0 < x < p/2**. Its area is

$$K=x(p/2-x)=p^2/16-(x-p/4)^2\le p^2/16.$$

A square is non-negative, and equality holds precisely when x = p/4. Therefore **the square is the unique shape up to congruence with maximum area among rectangles of that perimeter**. This says nothing yet about arbitrary curved regions or all polygons.

![Completing the square gives an area maximum at equal rectangle sides.](../../diagrams/synthesis/02-rectangle-maximum.svg)

*Figure 3. The allowed domain excludes zero side lengths. The proof covers every allowed x, not just sampled rectangles.*

With p = 40 m the maximum area is **100 m²**, at a 10 m by 10 m square. A 5 m by 15 m rectangle has the same perimeter but area 75 m².

<a id="common-chord"></a>
## 4. Two circle centres and their common chord

### Theorem T-P02-04 — common-chord perpendicular bisector

If two circles with distinct centres O₁, O₂ meet in two distinct points A and B, then **line O₁O₂ is the perpendicular bisector of AB**. Each centre is equidistant from A and B, so both lie on AB's perpendicular bisector. Distinct centres determine that line, establishing the result.

The two-intersection and distinct-centre conditions matter. A tangency supplies no two-endpoint chord. Coincident centres do not define a centre line; equal-radius concentric circles are the same circle, not a two-point intersection problem.

![Two circle centres lie on the perpendicular bisector of their common chord.](../../diagrams/synthesis/02-common-chord.svg)

*Figure 4. For two radius-5 circles at centre distance 8, the half-chord is 3, giving whole chord 6. Schematic.*

For that numerical example, equal radii and reflection symmetry place the chord midpoint halfway between the centres, at distance 4 from each. Pythagoras gives half-chord √(25 − 16) = 3. For unequal radii, use each circle's right triangle rather than assuming a halfway midpoint.

<a id="regular-polygon-trig"></a>
## 5. A regular polygon connects perimeter, area and trigonometry

For a regular n-gon, n ≥ 3, of circumradius R, join its centre to each vertex. Its n isosceles triangles have central angle **360°/n**. Each area is R²sin(360°/n)/2, so

$$K=\frac n2R^2\sin(360^\circ/n).$$

Bisect one such triangle: side length **a = 2R sin(180°/n)**, apothem **q = R cos(180°/n)**. Then K = naq/2 agrees with the area formula because sin 2θ = 2sin θcos θ. These are formulas for a regular polygon; equal side lengths alone in an arbitrary polygon would not justify the central fan.

![A regular hexagon's central fan and half-triangle connect its circumradius, side, apothem and area.](../../diagrams/synthesis/02-regular-polygon.svg)

*Figure 5. With R = 4, a regular hexagon has side 4, apothem 2√3 and area 24√3. Schematic.*

<a id="cyclic-area"></a>
## 6. Split a cyclic quadrilateral into two triangles

In convex cyclic ABCD, angles B and D are supplementary, so sin D = sin B. Diagonal AC partitions its area into two positive triangle areas. Thus

$$K=\tfrac12(AB\cdot BC+AD\cdot DC)\sin B.$$

For **AB = 5, BC = 8, AD = 3, DC = 5, B = 60°**, cyclicity gives D = 120°. Both cosine-rule calculations agree on AC²: **25 + 64 − 80(1/2) = 49**, and **9 + 25 − 30(−1/2) = 49**. This checks that the data fit the same diagonal. The area is **(40 + 15)sin 60°/2 = 55√3/4 square units**.

![Two triangles on a shared diagonal give the area of a cyclic quadrilateral.](../../diagrams/synthesis/02-cyclic-area.svg)

*Figure 6. B and D are opposite interior angles, so their sines agree. Schematic.*

A related triangle formula follows from K = bc sin A/2 and a = 2R sin A: **R = abc/(4K)**. Its divisions are valid because a non-degenerate triangle has K > 0 and sin A > 0. Along with **r = K/s**, it allows the two circle radii to be compared without confusing their definitions.

## 7. Exercises

State the hypotheses that make each route valid. [Full solutions](../../solutions/synthesis/02-integrated-proof-workshop.md) include the proofs.

1. A rectangle is 8 by 6 units. Find the midpoint parallelogram's area and side lengths; classify it as specifically as the data allow.
2. A convex quadrilateral has area 90 cm². Find its midpoint parallelogram area.
3. Prove equal original diagonals give a rhombus of side midpoints.
4. Prove perpendicular original diagonals give a rectangle of side midpoints.
5. Distinguish incentre/incircle from circumcentre/circumcircle.
6. Explain why two internal angle bisectors establish equal distances to all three side lines; justify the third bisector and contact-segment placement.
7. Find the inradius and circumradius of a 6–8–10 triangle.
8. A 13–14–15 triangle has area 84. Find s, r and R.
9. Find the maximum rectangle area for perimeter 40 m, and prove equality requires a square.
10. A rectangle has perimeter 30 and area 50. Find its sides, then compare its area with the maximum for that perimeter.
11. Equal-radius-5 circles have centres 8 apart. Find their common chord length.
12. Circles of radii 13 and 5 have centre distance 12. Show that the common chord is a diameter of the smaller circle and find its length.
13. Explain why distinct centres and two distinct intersections are required in the common-chord proof.
14. For a regular hexagon of circumradius 4, find side, apothem, perimeter and area exactly.
15. For a square of circumradius 5, find side and area exactly.
16. Reproduce the cyclic area calculation for AB = 5, BC = 8, AD = 3, DC = 5, B = 60°. Check both values of the shared diagonal.
17. Keep those four side lengths but replace B by 120° while still requiring cyclicity. Show that the data are inconsistent, rather than automatically accepting the area substitution.
18. Seek points P with PA = PB and PA = 5 when AB = 6. Select a direct locus route and explain why trigonometry is unnecessary.
19. A proof claims its largest sampled rectangle has globally greatest area. Replace that evidence with the complete square argument and state its domain.
20. **Optional challenge.** Derive R = abc/(4K) and r = K/s, then evaluate both for the 13–14–15 triangle. Explain why there is no contradiction in their different values.

## 8. Recap and exit check

Midpoints, perpendicular bisectors and angle bisectors expose hidden structure. Construction arguments address existence and uniqueness. Area partitioning and trigonometry link different formulas. An optimisation proof covers the full stated family; an attractive sample does not establish a maximum.

E1. What fraction of a convex quadrilateral's area lies in its midpoint parallelogram? E2. State K in terms of inradius and semiperimeter. E3. What rectangle maximises area for fixed perimeter? E4. Is the shared chord halfway between unequal circle centres in general?

[Exit answers](../../solutions/synthesis/02-integrated-proof-workshop.md#exit-check) · **Next planned:** P03, design and modelling; see the [roadmap](../../CURRICULUM.md).
