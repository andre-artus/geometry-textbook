# K02 — Distance and midpoint

[Previous: the Cartesian plane](01-the-cartesian-plane.md) · [Home](../../README.md) · [Theorems](../../reference/theorems.md) · [Solutions](../../solutions/coordinates/02-distance-and-midpoint.md)

**Place in the book:** Part VII, coordinates and analytic geometry.  
**Prerequisites:** [K01's signed coordinates and calibrated axes](01-the-cartesian-plane.md), [M02's Pythagoras, converse and roots](../measurement/02-pythagoras-and-its-converse.md), [S03's midpoint theorem](../similarity/03-midpoints-medians-and-right-triangles.md#1-a-line-joining-two-midpoints), and [C03's diagonal tests](../congruence/03-triangle-and-quadrilateral-proofs.md#4-sufficient-tests-for-a-parallelogram).\
**You will learn to:** derive and use the distance and midpoint formulas, recover a missing endpoint, keep all admissible squared-equation solutions, and prove geometric properties from coordinates.

**CAPS reference:** deriving and applying coordinate distance/midpoint formulas is specified in Grade 10 Term 3. See the [source notes](../../reference/caps-cross-reference.md#coordinates-distance-and-midpoint), which keep that treatment separate from earlier plotting activities.

## Diagnostic — choose your route

1. What are 4 − (−2) and (−6)²?
2. Is the distance of a segment allowed to be negative?
3. Does being equally far from A and B force a point to be the midpoint of AB?

**Answers:** 6 and 36; no; no, incidence on the joining segment is also required. If secure, read the derivations and case restrictions, then attempt Exercises 7–20.

<a id="coordinate-differences"></a>
## 1. Differences are signed; lengths are not

Let **A(x₁, y₁)** and **B(x₂, y₂)**. Read x₁ as “x sub one”: the subscript selects the first point's x-coordinate, not a power or multiplier. Define

$$\Delta x=x_2-x_1,\qquad \Delta y=y_2-y_1.$$

The Greek capital Δ, read “delta”, means change. These are signed horizontal and vertical changes from A to B. The associated perpendicular leg lengths are the **[absolute values](01-the-cartesian-plane.md#absolute-value)** **|Δx|** and **|Δy|**. Reversing the endpoints negates both changes but leaves their squared values and absolute values unchanged.

Coordinates here use perpendicular axes and a common length unit, as in K01. Unequal **display** scales must be read through their labels before differences are used; counting differently calibrated screen cells does not give the physical lengths.

<a id="distance-formula"></a>
## 2. Derive distance from Pythagoras

### Theorem T-K02-01 — the distance formula

If both differences are non-zero, insert **H(x₂, y₁)**. AH is horizontal and HB vertical, so AHB is a right triangle with legs |x₂ − x₁| and |y₂ − y₁|. By the already-proved Pythagorean theorem,

$$AB^2=(x_2-x_1)^2+(y_2-y_1)^2.$$

Distance is non-negative, so

$$\boxed{AB=\sqrt{(x_2-x_1)^2+(y_2-y_1)^2}}.$$

If y₁ = y₂, the result reduces to |x₂ − x₁|, the horizontal ruler formula. If x₁ = x₂, it reduces to |y₂ − y₁|. If both coordinates agree, A = B and the formula gives **0**. These cases do not form a non-degenerate right triangle; their separate ruler justification makes the one formula valid for all point pairs.

![An auxiliary right triangle connects A at minus two comma minus one and B at four comma three using H at four comma minus one; its legs are six and four.](../../diagrams/coordinates/02-distance-triangle.svg)

*Figure 1. Perpendicular coordinate directions justify the right angle at H. The leg lengths come from coordinate differences, not from measuring the image. Equal display scales; schematic.*

### Worked example 1 — signs, exact value and rounding

For A(−2, −1), B(4, 3), the changes are Δx = 4 − (−2) = 6 and Δy = 3 − (−1) = 4. Hence

$$AB=\sqrt{6^2+4^2}=\sqrt{52}=2\sqrt{13}\approx7.211\text{ units}.$$

The exact simplification is justified because 2√13 is positive and its square is 52. The approximation is to three decimal places. The distance is **not ±2√13**; the square-root symbol selects the non-negative root. It is also not 6 + 4 = 10: that sum is the bent route AH + HB.

For a separate pair A(−3, 2), B(3, −6), the changes are 6 and −8, so AB = √(36 + 64) = **10 units**. The negative vertical change must be squared as **(−8)² = 64**.

<a id="midpoint-formula"></a>
## 3. Derive the midpoint coordinates

First recall the one-dimensional average. Positions u and v have midpoint position **(u + v)/2**: its signed offsets from the two endpoints are equal and opposite, and for u ≠ v it lies between them. This follows from length addition and the signed-ruler rule, not from a statistical assumption.

### Theorem T-K02-02 — the midpoint formula

For distinct A(x₁, y₁), B(x₂, y₂), their geometric **[midpoint](../congruence/01-congruence-and-correspondence.md#midpoint)** is

$$\boxed{M\left(\frac{x_1+x_2}{2},\frac{y_1+y_2}{2}\right)}.$$

When both coordinate differences are non-zero, take H(x₂, y₁) as before and let M be the existing geometric midpoint of AB. Through M draw the vertical parallel to HB, meeting AH at D. The [midpoint theorem's parallel converse](../similarity/03-midpoints-medians-and-right-triangles.md#1-a-line-joining-two-midpoints) makes D the midpoint of AH. Its x-coordinate is (x₁ + x₂)/2 by the ruler average, and the vertical line gives M the same x-coordinate. Similarly, the horizontal line through M meets HB at its midpoint E; M shares E's y-coordinate (y₁ + y₂)/2. The two coordinates therefore locate the actual geometric midpoint.

For a horizontal or vertical segment, average its changing coordinate and retain its constant coordinate; the one-dimensional argument proves these cases. If A = B, the same arithmetic returns their common point; there is no non-zero segment to bisect. The theorem's non-degenerate segment statement assumes distinct endpoints.

![In triangle AHB the midpoint M of AB projects vertically to midpoint D of AH and horizontally to midpoint E of HB, justifying both coordinate averages.](../../diagrams/coordinates/02-midpoint-proof.svg)

*Figure 2. For A(−3, −2), B(5, 4), the two averages give M(1, 1). Matching tick sets record the separate equal halves on AH and HB. Schematic.*

### Worked example 2 — average complete sums

For A(−3, −2), B(5, 4),

$$M=\left(\frac{-3+5}{2},\frac{-2+4}{2}\right)=\boxed{(1,1)}.$$

The x-coordinate is **(−3 + 5)/2**, not −3 + 5/2. Parentheses or a fraction bar make the whole sum the numerator. For A(−1.5, 0.5), B(2.5, 3.5), the same formula gives **M(0.5, 2)**; midpoint coordinates need not be integers.

<a id="missing-endpoint"></a>
## 4. Recover an endpoint from a midpoint

If A(x₁, y₁) and midpoint M(m, n) are given, rearrange both averages, using the [equation rules from A01](../angles/01-angles-at-a-point-and-on-a-line.md#2-a-short-equation-refresher):

$$m=\frac{x_1+x_2}{2}\Rightarrow x_2=2m-x_1,
\qquad n=\frac{y_1+y_2}{2}\Rightarrow y_2=2n-y_1.$$

Thus **B(2m − x₁, 2n − y₁)**. This is a derived rearrangement, not another independent formula to memorise.

If A = M, the arithmetic yields B = A too. That is the coincident case, not a segment with distinct endpoints; retain the non-degeneracy requirement when the problem asks for an ordinary segment.

### Worked example 3 — a missing endpoint and a check

With A(−4, 5) and M(1, 2),

$$B=(2(1)-(-4),\,2(2)-5)=\boxed{(6,-1)}.$$

Check the averages: (−4 + 6)/2 = 1 and (5 − 1)/2 = 2. Also the changes from A to M are (5, −3), and from M to B are the same, consistent with the half-turn about M described in X01. The midpoint proof above supplies the geometric incidence; equal distances alone would not do so.

![A at minus four comma five and B at six comma minus one have midpoint M at one comma two, with equal successive horizontal and vertical changes.](../../diagrams/coordinates/02-midpoint-endpoint.svg)

*Figure 3. The displayed frame uses one length unit on both axes. The midpoint is on the joining segment, as well as equally far from both ends. Schematic.*

<a id="distance-equations"></a>
## 5. A distance condition can have two, one or no solutions

To solve a distance condition, first write a non-negative distance, then square the equation when both sides are non-negative. In reverse, check every candidate in the original condition. For a basic equation **z² = a**: if a > 0 there are two real possibilities z = √a and z = −√a; if a = 0 only z = 0; if a < 0 there are no real solutions. This does not change the meaning of the principal square root √a itself.

### Worked example 4 — find all admissible points

Find all P with x = 3 and OP = 5 units. Write P(3, y). The distance formula gives √(9 + y²) = 5. Both sides are non-negative, so

$$9+y^2=25,\quad y^2=16,\quad y=4\text{ or }y=-4.$$

Both **P(3, 4)** and **Q(3, −4)** check: their distances are √25 = 5. Keeping only the positive y would lose a valid point. If x = 5 instead, y² = 0 gives just **(5, 0)**. If x = 6, y² = −11 has no real solution. The x = 6 line is already more than 5 units from O.

![The vertical condition x equals three meets the two five-unit distance locations at three comma four and three comma minus four; both right triangles have legs three and four.](../../diagrams/coordinates/02-multiple-solutions.svg)

*Figure 4. The picture illustrates the two checked solutions. No circle equation is needed yet; K04 will generalise this type of locus. Schematic.*

<a id="coordinate-proof-method"></a>
## 6. Coordinate proofs still need geometric reasons

### Worked example 5 — prove a parallelogram using midpoints

Let **ABCD be a simple quadrilateral in the stated boundary order**, with A(−3, −1), B(1, −1), C(3, 3), D(−1, 3). The midpoint of AC is (0, 1), and the midpoint of BD is also (0, 1). Hence the diagonals bisect one another. By [C03's parallelogram test](../congruence/03-triangle-and-quadrilateral-proofs.md#4-sufficient-tests-for-a-parallelogram), **ABCD is a parallelogram**.

The shared midpoint does not establish that it is a rectangle. In fact AC² = 6² + 4² = 52, while BD² = (−2)² + 4² = 20. The diagonals are unequal, so [C03's rectangle-diagonal criterion](../congruence/03-triangle-and-quadrilateral-proofs.md#6-rectangle-diagonals-property-and-converse) excludes the rectangle case. The coordinates provide equalities; the geometric theorem explains their consequence.

![The diagonals of a stated simple quadrilateral share midpoint zero comma one, proving a parallelogram by the diagonal-bisection test.](../../diagrams/coordinates/02-coordinate-proof.svg)

*Figure 5. The four listed points are connected in the given boundary order. Different diagonals have the same midpoint, without having equal lengths. Schematic.*

The simplicity hypothesis matters in applying the test; four arbitrary labels in a crossed boundary order are not automatically the same quadrilateral. This example proves a fact about these coordinates. A proof for every member of a shape family would need arbitrary coordinates chosen without assuming the result.

### Worked example 6 — restore physical units

If A(0.5, −1), B(2.5, 0.5) use kilometres, differences 2 and 1.5 give AB = √(4 + 2.25) = **2.5 km = 2500 m**. If a display instead uses 2 m per horizontal cell and 1 m per vertical cell, a two-cell by three-cell displacement has physical differences 4 m and 3 m, hence distance **5 m**. Its apparent cell-diagonal length √13 is not the physical distance in metres.

## 7. Exercises

Give exact answers before any requested rounding. State the relevant geometric theorem in proofs. [Full solutions](../../solutions/coordinates/02-distance-and-midpoint.md) retain signs and all admissible candidates.

1. For A(−2, −1), B(4, 3), find Δx and Δy from A to B, and the two perpendicular leg lengths.
2. Find AB in Exercise 1 exactly and to three decimal places.
3. Reverse the endpoints in Exercise 1. Find both signed changes and explain why distance is unchanged.
4. Find the distance from (−3, 2) to (3, −6).
5. A(−4, 2), B(3, 2), C(−4, −3). Find AB, AC and the distance from A to itself, explaining the degenerate right-triangle cases.
6. A learner writes √(36 + 16) = 6 + 4 = 10. Correct the calculation and explain which geometric route the sum 10 measures.
7. Find the midpoint of A(−3, −2), B(5, 4).
8. Find the midpoints of (2, −3), (2, 5) and, in a separate problem, (0, 4), (6, 4). Explain the vertical/horizontal cases.
9. Find the midpoint of (−1.5, 0.5) and (2.5, 3.5).
10. A(−4, 5) and midpoint M(1, 2) are given. Find B and verify the result by averaging.
11. A(3, −2) and midpoint M(−1, 4) are given. Find B and check it.
12. Find all points with x = 3 and distance 5 from O.
13. Repeat Exercise 12 first with x = 5, then with x = 6. Explain why the numbers of real solutions differ.
14. For P(−3, 4), find its distances from both axes and from O. Keep those three questions distinct.
15. Coordinates A(0.5, −1), B(2.5, 0.5) use kilometres. Find AB in kilometres and metres.
16. A diagram has 2 m per horizontal cell and 1 m per vertical cell. Find the physical distance for a two-cell by three-cell displacement. Explain why √13 m is an incorrect square-counting answer.
17. For the stated simple quadrilateral of Worked example 5, compute both diagonal midpoints and prove it is a parallelogram. Use squared diagonal lengths to decide whether it is a rectangle.
18. A(0, 0), B(3, 4), C(−4, 3). Find the three squared side lengths. Classify the triangle using M02's converse, and find its area.
19. A(−2, 0), B(2, 0), P(0, 3). Show PA = PB, then explain why P is not the midpoint of AB. Find the actual midpoint.
20. **Optional challenge.** Three consecutive vertices of a non-degenerate parallelogram are A(a, b), B(c, d), C(e, f). Derive D(a + e − c, b + f − d) from diagonal bisection, without slopes. If a quadrilateral is not already given as a parallelogram, what must be checked before using the diagonal-bisection converse?

## 8. Recap and exit check

Pythagoras gives distance from squared signed differences; the non-negative root is a length. Midpoint coordinates follow from the geometric midpoint and parallel-cut theorem, with separate one-dimensional cases. Rearranging averages recovers endpoints. Distance equations need all real candidates, and coordinate equalities need a justified geometric criterion.

E1. Find the distance from (0, 0) to (5, 12).  
E2. Find the midpoint of (−2, 5) and (4, −1).  
E3. A(1, 3), M(−2, 4) is the midpoint of AB. Find B.  
E4. List all real solutions of y² = 9, and distinguish them from the value √9.

[Exit answers](../../solutions/coordinates/02-distance-and-midpoint.md#exit-check).

[Next: slope, straight lines and intersections](03-slope-lines-and-intersections.md).
