# M02 — Pythagoras and its converse

[Previous: area by rearrangement](01-area-by-rearrangement.md) · [Home](../../README.md) · [Solutions](../../solutions/measurement/02-pythagoras-and-its-converse.md)

**Place in the book:** Part IV, measurement in the plane and in space.  
**Prerequisites:** [M01's area formulas](01-area-by-rearrangement.md), [right-triangle angle complements](../angles/03-triangle-angle-theorems.md#4-consequences-of-positivity), [triangle congruence](../congruence/02-triangle-congruence-criteria.md), and [perpendicular constructions](../congruence/04-straightedge-and-compass-constructions.md#5-perpendiculars-and-a-parallel-through-a-point). The squares-and-roots refresher is supplied below.\
**You will learn to:** prove the right-triangle side relationship, select addition or subtraction, distinguish exact roots from rounded lengths, and prove the converse without assuming the desired right angle.

**CAPS reference:** Pythagoras is introduced and applied in Grade 8; the official Grade 9 notes explicitly identify that earlier introduction. See the [source notes](../../reference/caps-cross-reference.md#plane-formulas-pythagoras-and-circles). The dissection proof and dependency order are this book's presentation.

## Diagnostic — choose your route

1. What does 5² mean, and what is √25?
2. Which side is the hypotenuse of a right triangle?
3. May you apply a right-triangle theorem merely because a drawing looks nearly right?

**Answers:** 5 × 5 = 25; √25 = 5; the side opposite the right angle; no. If these are familiar, review the proof and converse, then attempt Exercises 9–20.

<a id="squares-roots"></a>
## 1. Refresher: squares, roots and exact lengths

> **Definitions — square and principal square root.** The square x² is x × x. For a non-negative number u, its principal square root √u is the unique non-negative number whose square is u. Thus √25 = 5, not −5. The radical sign √ marks the square-root operation.

Both 5 and −5 solve the equation x² = 25, but a positive segment length takes the positive value. We use the usual real-number fact that every non-negative number has such a root. Squaring preserves strict order among non-negative numbers: if v > u ≥ 0, then v² − u² = (v − u)(v + u) > 0.

Examples: **7² = 49**, **1.2² = 1.44**, **√0.81 = 0.9**. If 4 < u < 9, then 2 < √u < 3. To approximate a root, bracket it with nearby squares or use a calculator, retaining extra digits until the final rounding.

An expression such as **√2 cm** is an exact length. Writing **1.41 cm** is a rounded approximation, so use **≈** rather than =. It is possible for an exact geometric length not to have a terminating decimal representation.

> **Definitions — rational and irrational numbers.** A rational number can be written as a fraction of integers with non-zero denominator. An irrational real number cannot. For example, √2 is irrational; the optional final exercise proves this numerical fact rather than inferring it from a calculator display.

For a simple exact-root simplification, **√52 = 2√13**, because the non-negative number 2√13 squares to 4 × 13 = 52. Similarly √50 = 5√2. In general, extracting a positive square factor k² gives √(k²m) = k√m for k ≥ 0 and m ≥ 0. This does not permit splitting addition: **√(9 + 16) = 5**, while **√9 + √16 = 7**.

<a id="pythagorean-theorem"></a>
## 2. The right-triangle relationship

### Theorem T-M02-01 — Pythagoras

For a non-degenerate right triangle with **[legs](../congruence/02-triangle-congruence-criteria.md#6-rhs-a-right-angle-condition-removes-a-particular-ssa-ambiguity)** a/b and hypotenuse c,

$$a^2+b^2=c^2.$$

All three lengths must use the same unit. The equation adds square areas, not lengths: a²/b²/c² are the numerical areas of squares on the corresponding sides in that common square unit.

![Squares built on the sides of a 3–4–5 right triangle have areas 9, 16 and 25 square units.](../../diagrams/measurement/02-three-squares.svg)

*Figure 1. The two leg-square areas add to the hypotenuse-square area. This numerical example illustrates the statement; the general proof follows. The right angle is supplied, not inferred from the picture.*

### Proof by a finite dissection

Arrange four congruent copies of the given right triangle around the corners of a square of side a + b, with legs along its boundary as in Figure 2. At each outer corner one leg length is a and the other is b, so consecutive lengths along each whole side total a + b.

Their four hypotenuses bound the central quadrilateral. Each has length c by congruence. At an inner vertex, the central angle is a straight turn minus the two adjacent acute triangle angles. Those acute angles total 90° by the right-triangle complement theorem, so the central angle is **90°**. The central region is therefore a square of side c, not merely a four-equal-sided figure.

![Four congruent right triangles occupy the corners of a square of side a + b, leaving a central square whose sides are their hypotenuses c.](../../diagrams/measurement/02-pythagoras-dissection.svg)

*Figure 2. The four corner pieces have legs a/b and equal right angles, hence are congruent by SAS. The inner right angles are justified by complementary acute angles. The drawing uses unequal positive a/b for visibility; the argument also works when a = b.*

The finite pieces have disjoint interiors and fill the outer square. By area additivity and M01,

$$ (a+b)^2=4\left(\frac12 ab\right)+c^2=2ab+c^2.$$

The distributive law expands the left side:

$$ (a+b)(a+b)=a^2+ab+ba+b^2=a^2+2ab+b^2.$$

Subtract 2ab from the equal totals to obtain **a² + b² = c²**. Every step uses earlier area, angle or congruence facts. We have not used Pythagoras to assert that the central figure is square.

**Consequence:** c is longer than either leg, since c² = a² + b² is greater than either positive leg square. The non-negative squaring-order fact then gives c > a and c > b.

<a id="using-pythagoras"></a>
## 3. Find the missing length

### Worked example 1 — find the hypotenuse

Given perpendicular legs 6 cm and 8 cm,

$$c^2=6^2+8^2=36+64=100,\qquad c=10\text{ cm}.$$

The positive root is appropriate. Check that 10 exceeds both legs. Adding 6 + 8 = 14 instead would give the sum of two sides, not the third side.

### Worked example 2 — find a leg

A right triangle has hypotenuse 13 m and one leg 5 m. For the other leg x,

$$x^2+5^2=13^2,\qquad x^2=169-25=144,\qquad x=12\text{ m}.$$

Subtract the known leg square from the hypotenuse square. The hypotenuse is identified by the right-angle position, not by where a letter sits on the page.

### Worked example 3 — retain an exact answer

A rectangle has adjacent sides 4 cm and 6 cm. A diagonal divides it into right triangles, so its length is **√(4² + 6²) = √52 = 2√13 cm ≈ 7.21 cm**. The exact expression and the rounded decimal have different roles. The diagonal should exceed 6 cm and be less than the 10 cm sum of the two sides, which it does.

<a id="pythagorean-converse"></a>
## 4. Prove and use the converse

### Theorem T-M02-02 — the Pythagorean equality forces a right angle

Let an existing non-degenerate triangle have positive side lengths a, b and c, with **a² + b² = c²**. Construct a separate right triangle with perpendicular legs a/b using C04. Call its hypotenuse d.

The **forward theorem applies to the constructed right triangle**, so d² = a² + b² = c². Since c/d are positive, d = c. SSS now makes the original triangle congruent to that constructed right triangle. Hence the original angle opposite c is 90°.

![An original triangle with sides a, b and c is compared by SSS with a separately constructed right triangle having legs a, b and hypotenuse d.](../../diagrams/measurement/02-converse.svg)

*Figure 3. Only the comparison triangle starts with a known right angle. Equality of the side squares gives d = c; SSS transfers the right-angle conclusion. Schematic.*

**Dependency audit:** applying the forward theorem directly to the original triangle would assume the right angle we are trying to prove. The separate construction avoids that circular step.

### Worked example 4 — test the largest side

For existing side lengths 5, 12, 13, the largest is 13. Since **5² + 12² = 25 + 144 = 169 = 13²**, the converse proves that the angle opposite 13 is right.

For lengths 5, 6, 8, **25 + 36 = 61 ≠ 64**. This triangle is not right: a right triangle would have its largest side as hypotenuse and satisfy the forward theorem. We have not yet established a general rule for classifying the remaining triangles as acute or obtuse from that square comparison alone.

<a id="pythagorean-applications"></a>
## 5. Choose the right triangle in an application

**Ladder:** a straight 5 m ladder rests against a vertical wall, its foot 1.4 m from the wall on horizontal ground. Wall and ground are perpendicular, so the height reached is **√(5² − 1.4²) = √23.04 = 4.8 m**. The model assumes straight surfaces and the stated right angle; a picture alone would not supply those conditions.

**Isosceles area:** a triangle has sides 13 cm, 13 cm and base 10 cm. Its apex-to-midpoint segment is perpendicular to the base by [T-C03-02](../congruence/03-triangle-and-quadrilateral-proofs.md#median-of-a-triangle), so each half-base is 5 cm. The height is **√(13² − 5²) = 12 cm**, giving area **10 × 12 / 2 = 60 cm²**. The midpoint and perpendicular steps need that isosceles hypothesis.

<a id="shortest-distance"></a>
### Theorem T-M02-03 — the perpendicular gives the shortest distance to a line

Let P be off line ℓ and H its unique perpendicular foot. For any other Q on ℓ, triangle PHQ is right at H, with HQ > 0. Therefore **PQ² = PH² + HQ² > PH²**, so PQ > PH. Thus H uniquely minimises the joining distance. If P is already on ℓ, the zero-length distance at P is smaller than every other joining length.

![A point P has perpendicular foot H on line ell and a slant segment to another point Q; the slant is longer.](../../diagrams/measurement/02-shortest-distance.svg)

*Figure 4. The right-angle condition identifies PH as the perpendicular distance. The general proof applies to every Q ≠ H, rather than just the one drawn example. Schematic.*

This supplies the comparison deliberately deferred when [C05 defined point-to-line distance](../congruence/05-why-constructions-work-and-loci.md#8-distance-from-a-point-to-a-line).

## 6. Exercises

Identify the right angle or state that the converse is being used. Keep exact roots until a decimal is requested. [Full solutions](../../solutions/measurement/02-pythagoras-and-its-converse.md) include checks and reasons.

1. Calculate (a) 7², (b) 1.2², (c) 0.5². Explain why squaring is not doubling.
2. Find (a) √81, (b) √0.81, (c) √50 as a simplified exact root.
3. Explain why √(9 + 16) differs from √9 + √16.
4. Find the hypotenuse for legs 6 cm and 8 cm. State the positive-root and size checks.
5. Find a missing leg with hypotenuse 13 m and known leg 5 m.
6. A rectangle has sides 4 cm and 6 cm. Find its diagonal exactly and to two decimal places.
7. A right triangle has hypotenuse 10 cm and one leg 6 cm. Find its other leg. Explain why adding 10² + 6² would answer the wrong equation.
8. Find a right triangle's hypotenuse when its legs are 1.5 m and 2 m. Include an estimate check.
9. Test whether existing triangles with side lists (a) 5, 12, 13, (b) 6, 8, 10, (c) 5, 6, 8 are right. Always test the largest side as the possible hypotenuse.
10. Why is it insufficient to declare “not right” for 3, 4, 8 without first checking that a triangle with those sides exists?
11. Reproduce the dissection proof. Give a reason why the inner quadrilateral has four right angles rather than merely four equal sides.
12. Prove the converse using a separately constructed right triangle. Identify the step at which SSS becomes available.
13. A 5 m ladder has its foot 1.4 m from a vertical wall on horizontal ground. Find the height reached.
14. A triangle has equal sides 13 cm and base 10 cm. Find its height and area, justifying the half-base step.
15. An isosceles right triangle has legs 1 cm. Find the hypotenuse exactly and to three decimal places.
16. A point P is 4 units perpendicularly from line ℓ at H. Q is on ℓ with HQ = 3 units. Find PQ and compare it with PH.
17. Explain why the perpendicular is shorter than every other joining segment from an external point to the line, using an arbitrary Q rather than one numerical example.
18. **Error analysis.** A proof of the converse begins, “The original triangle has sides a, b, c, so Pythagoras gives a² + b² = c².” Identify the unjustified premise, even if that equality was supplied in the problem.
19. Simplify √72 exactly, then give a decimal to two places. Explain why the displayed decimal should use ≈ rather than =.
20. **Optional challenge — a number proof.** Prove √2 is irrational. Suppose it were m/n in lowest terms, with m and n positive whole numbers. Use m² = 2n² and the fact that a whole number has an even square exactly when it is even. Explain the contradiction; this proof method is developed more systematically in P01.

## 7. Recap and exit check

Pythagoras follows from a finite area dissection with justified inner right angles. The converse uses a new right triangle and SSS. The hypotenuse square is the sum of the leg squares; solving for a leg requires subtraction. Positive roots give geometric lengths, and a rounded decimal does not replace an exact root.

E1. Find the hypotenuse for legs 9 cm and 12 cm.  
E2. Find a leg with hypotenuse 10 cm and other leg 8 cm.  
E3. Does 7² + 24² = 25² establish a right angle in an existing triangle with sides 7, 24, 25? Name the result.  
E4. Is √2 exactly 1.414?

[Check the exit answers](../../solutions/measurement/02-pythagoras-and-its-converse.md#exit-check).

[Next: measuring circles](03-measuring-circles.md) · [Notation guide](../../reference/notation.md)
