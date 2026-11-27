# S03 — Midpoints, medians and right triangles

[Previous: similarity criteria and parallel division](02-similarity-criteria-and-parallel-division.md) · [Home](../../README.md) · [Theorems](../../reference/theorems.md) · [Solutions](../../solutions/similarity/03-midpoints-medians-and-right-triangles.md)

**Place in the book:** Part V, similarity and proportional geometry.  
**Prerequisites:** [S02's proportional division and similarity](02-similarity-criteria-and-parallel-division.md), [C03's isosceles and parallelogram results](../congruence/03-triangle-and-quadrilateral-proofs.md), [M01's area comparisons](../measurement/01-area-by-rearrangement.md), and [square roots](../measurement/02-pythagoras-and-its-converse.md#1-refresher-squares-roots-and-exact-lengths).\
**You will learn to:** prove the midpoint theorem, locate the common point of the medians, compare six triangle areas, and derive right-triangle length products from AA.

**CAPS reference:** the midpoint theorem as a special case of proportional division, and Pythagoras by similar triangles, occur in the Grade 12 formal-proof list. This does not date every informal use. Centroid and geometric-mean extensions have no assigned first-introduction grade here. See the [scoped source notes](../../reference/caps-cross-reference.md#midpoints-medians-right-triangle-relationships-and-scale).

## Diagnostic — choose your route

1. If AD : DB = 1 : 1, what is AD/AB when A–D–B?
2. Do triangles with a common base and equal perpendicular heights have equal areas?
3. In ABC ∼ ACH, which side corresponds to BC?

**Answers:** 1/2; yes, by bh/2; CH. If these are secure, work through the proofs and then try Exercises 5–20. Keep the correspondence in Question 3 visible: a useful proportion can fail if its letters are reordered.

<a id="midpoint-theorem"></a>
## 1. A line joining two midpoints

Recall the **[midpoint](../congruence/01-congruence-and-correspondence.md#midpoint)**: a point on a segment dividing it into two equal lengths. In a non-degenerate triangle ABC, let D be the midpoint of AB and E the midpoint of AC.

### Theorem T-S03-01 — midpoint theorem and its parallel converse

**DE ∥ BC and DE = BC/2.** Indeed, AD/DB = AE/EC = 1, so the [proportional-division converse](02-similarity-criteria-and-parallel-division.md#3-the-converse-needs-the-matching-ratio) gives DE ∥ BC. AA then gives ADE ∼ ABC, with inner/whole factor 1/2. Hence DE/BC = 1/2.

**Conversely**, the line through the midpoint D of AB parallel to BC meets AC at its midpoint E. The [parallel-division theorem](02-similarity-criteria-and-parallel-division.md#2-parallel-cuts-whole-side-and-divided-side-ratios) gives AE/AC = AD/AB = 1/2. Thus AE = EC. Existence of the interior intersection follows from the same triangle-parallel configuration used in S02.

![Triangle ABC with D and E at the midpoints of AB and AC; DE and BC are marked parallel.](../../diagrams/similarity/03-midpoint-theorem.svg)

*Figure 1. The marked hypotheses give DE = 6 units when BC = 12 units. The picture is schematic; equal-part and parallel marks express the geometry.*

### Worked example 1 — use the converse with its hypothesis

AB = 18 cm and AC = 26 cm. D is the midpoint of AB, and DE ∥ BC with E on AC. Then AD = 9 cm and AE = EC = 13 cm. Knowing only that D is a midpoint would not determine E: the parallel hypothesis does work.

<a id="centroid"></a>
## 2. Why the medians meet

We now reset the labels: **D, E, F are the midpoints of BC, CA, AB**, respectively. A **[median](../congruence/03-triangle-and-quadrilateral-proofs.md#median-of-a-triangle)** joins a vertex to the midpoint of the opposite side. Every triangle has three medians; they need not be perpendicular or angle bisectors.

### Concurrent lines

> **Definition — [concurrent lines](#concurrent-lines).** Three or more lines are concurrent if one point lies on all of them.

### Theorem T-S03-02 — centroid and the 2 : 1 division

**The three medians of any non-degenerate triangle meet at one interior point G, and each is divided in the ratio 2 : 1, measured from its vertex.**

First let G be the intersection of AD and BE. It exists inside the triangle: AD divides ABC into triangles ABD and ACD, placing B and the interior point E of AC on opposite sides of AD. The segment BE crosses AD internally.

By the midpoint theorem, DE ∥ AB and DE = AB/2. In the crossed configuration at G, vertically opposite angles and alternate angles give

$$GDE\sim GAB,\qquad \frac{GD}{GA}=\frac{GE}{GB}=\frac{DE}{AB}=\frac12.$$

Thus AG : GD = BG : GE = 2 : 1. To show the third median passes through **this same point**, let H = AD ∩ CF. Apply the identical argument using the midpoint segment DF ∥ AC. It gives AH : HD = 2 : 1. There is only one point at two-thirds of the way from A to D, so H = G. Consequently CG : GF = 2 : 1 as well. This proves concurrency, rather than assuming it from the diagram.

> **Definition — [centroid](#2-why-the-medians-meet).** The common point of a triangle's three medians is its centroid. The theorem establishes its existence, uniqueness and interior position.

![Three medians AD, BE and CF meet at G; auxiliary midpoint segment DE is parallel to AB.](../../diagrams/similarity/03-centroid.svg)

*Figure 2. The shorter pieces are GD, GE and GF, each adjoining a side midpoint. In GDE ∼ GAB, D matches A and E matches B. Schematic.*

### Worked example 2 — whole median versus shorter part

If AD = 15 cm and BE = 21 cm, then AG = (2/3)15 = 10 cm, GD = 5 cm, BG = 14 cm and GE = 7 cm. If instead AG = 12 cm is supplied, GD = 6 cm and AD = 18 cm. Multiplying AG by 2/3 would mistakenly treat a part as the whole.

<a id="six-median-areas"></a>
## 3. Six equal areas, without congruence

### Theorem T-S03-03 — median area partition

**The three medians divide ABC into six triangles of equal area.** Use the labels from Section 2 and let [XYZ] denote the area of triangle XYZ.

Because BD = DC and the heights from G to BC agree, [GBD] = [GCD] = u. Triangles ABG and DBG have bases AG and DG on AD and the same height from B; therefore [ABG] = 2u. F bisects AB, so [GAF] = [GBF] = u. Likewise [ACG] = 2u, and E bisects AC, giving [GAE] = [GCE] = u. The six pieces exhaust ABC, so each has area [ABC]/6.

![The medians partition a triangle of area 60 square units into six regions, each labelled 10.](../../diagrams/similarity/03-centroid-areas.svg)

*Figure 3. Equal areas follow from equal bases/heights and the proved 2 : 1 ratio. The six triangles generally have different shapes. Schematic.*

### Worked example 3 — combine pieces

If [ABC] = 60 cm², each small triangle has area 10 cm². GBC contains GBD and GCD, so [GBC] = 20 cm². ABD contains GAF, GBF and GBD, so [ABD] = 30 cm². These are area conclusions; they do not assert equal perimeters or congruence.

<a id="right-altitude-relations"></a>
## 4. The altitude to a right triangle's hypotenuse

Let ABC be right-angled at C. Let H be the perpendicular foot from C to the hypotenuse AB. H lies **strictly inside AB**: an exterior foot would make an angle in a right subtriangle supplementary to the acute angle A or B, hence obtuse, contradicting its angle sum. An endpoint foot would give ABC two right angles.

Use this notation throughout this section:

| Symbol | Length |
| --- | --- |
| a, b, c | BC, CA, AB, respectively; c is the hypotenuse. |
| p, q | AH, HB, respectively; c = p + q. |
| h | CH, the altitude to AB. |

### Theorem T-S03-04 — right-altitude products

The original and both smaller triangles have the same three angles. With **ordered** vertices,

$$ABC\sim ACH\sim CBH.$$

ABC ∼ ACH gives b/c = p/b, hence **b² = cp**. ABC ∼ CBH gives a/c = q/a, hence **a² = cq**. Finally ACH ∼ CBH gives p/h = h/q, hence **h² = pq**. All lengths are positive, so taking positive roots is legitimate.

### Geometric mean

> **Definition — [geometric mean](#geometric-mean).** For positive numbers u and v, their geometric mean is $\sqrt{uv}$. Thus the altitude h is the geometric mean of the two hypotenuse pieces p and q. This differs from the arithmetic mean (u + v)/2.

![Right triangle with a six-unit leg, an eight-unit leg and a ten-unit hypotenuse; the altitude divides the hypotenuse into 6.4 and 3.6 units.](../../diagrams/similarity/03-right-triangle-altitude.svg)

*Figure 4. C is the right vertex; H is the foot on AB. Letter choices identify lengths, not merely nearby edges. Coordinates use one common scale; the schematic is not a measuring instrument.*

### Worked example 4 — all products in one consistent triangle

For a = 6 cm, b = 8 cm, c = 10 cm:

$$p=\frac{b^2}{c}=6.4\text{ cm},\quad q=\frac{a^2}{c}=3.6\text{ cm},\quad h=\sqrt{pq}=4.8\text{ cm}.$$

An independent check uses two area expressions: ab/2 = ch/2, so **h = ab/c = 4.8 cm**. The equation h² = cp would be wrong: cp is b², not h².

### Worked example 5 — start with the two hypotenuse pieces

For p = 4 cm and q = 9 cm in this right-triangle configuration, c = 13 cm, h = 6 cm, b = √52 = 2√13 cm and a = √117 = 3√13 cm. The area is ch/2 = 39 cm². The area is not pq/2: p and q lie on one line and are not perpendicular triangle dimensions.

### An alternative proof of Pythagoras

Add the two leg identities:

$$a^2+b^2=cp+cq=c(p+q)=c^2.$$

This is a second proof of [Pythagoras](../measurement/02-pythagoras-and-its-converse.md#2-the-right-triangle-relationship). It does **not** use M02's theorem: AA here rests on S01's area-first lemma and congruence, not on Pythagoras. The dependency chain matters as much as the short final algebra.

<a id="hypotenuse-median"></a>
## 5. The hypotenuse midpoint

### Theorem T-S03-05 — right-triangle median and converse

**If ABC is right at C and M is the midpoint of AB, then CM = AM = BM = AB/2.** Complete the rectangle in the order A–C–B–D. Its diagonals AB and CD are equal and bisect each other, by [C03](../congruence/03-triangle-and-quadrilateral-proofs.md#6-rectangle-diagonals-property-and-converse). Their common midpoint M is therefore equally far from all four vertices.

**Conversely**, suppose ABC is a non-degenerate triangle, M is the midpoint of AB, and CM = AB/2. Then AM = BM = CM. Let ∠CAM = ∠ACM = x and ∠CBM = ∠BCM = y, using the isosceles theorem. Since M is inside AB, ∠ACB = x + y. The whole triangle has angle sum x + y + (x + y) = 180°, so ∠ACB = 90°. This converse needs the midpoint hypothesis; equal distances to a point somewhere else are insufficient.

![A right triangle is completed to a rectangle; equal bisected diagonals show its hypotenuse midpoint is equally distant from A, B and C.](../../diagrams/similarity/03-hypotenuse-median.svg)

*Figure 5. The added rectangle edges and diagonal CD support the proof. They are not extra hypotheses about the original triangle. Schematic.*

### Worked example 6 — distinguish two special segments

In Figure 4 the altitude CH is 4.8 units, while the median CM to the hypotenuse is 5 units. H and M are different points. The altitude and median coincide in an isosceles right triangle, but not in every right triangle.

## 6. Exercises

State the theorem and check its hypotheses. Exercises 1–6 are guided applications; 7–19 include proofs and error analysis. [Full solutions](../../solutions/similarity/03-midpoints-medians-and-right-triangles.md) supply reasons as well as answers.

1. D and E are the midpoints of AB and AC in triangle ABC. BC = 14 cm. Find DE.
2. D is the midpoint of AB, DE ∥ BC and E lies on AC. AB = 18 cm and AC = 26 cm. Find AD, AE and EC.
3. D is the midpoint of AB but AE : EC = 2 : 3, with E inside AC. Can DE be parallel to BC? Compare whole-side fractions.
4. Prove both directions of T-S03-01 using S02. State which direction uses the proportional-division converse.
5. Using the Section 2 labels, AD = 15 cm and BE = 21 cm. Find AG, GD, BG and GE.
6. AG = 12 cm for centroid G on median AD. Find GD and AD.
7. Explain why finding AD ∩ BE alone does not prove that CF passes through the same point. Complete the uniqueness argument.
8. [ABC] = 60 cm². Find one of the six small areas, [GBC] and [ABD].
9. Does equal area imply congruence? Give two right triangles of equal area and different hypotenuse lengths.
10. In the Section 4 configuration p = 4 cm, q = 9 cm. Find c, h, b, a and the area exactly.
11. In that configuration a = 6 cm, b = 8 cm, c = 10 cm. Find p, q and h, then check h by area.
12. In that configuration p = 5 cm, q = 20 cm. Find c, h, b, a and the area exactly.
13. A right triangle has altitude h = 6 cm to its hypotenuse and p = 4 cm. Find q and c. Why is the stated configuration important?
14. A learner writes h² = cp and b² = pq. Correct both equations and explain how correspondence prevents the swap.
15. Write the ordered AA similarities of Section 4 and derive b² = cp and a² = cq from matched sides.
16. Derive Pythagoras from those products. Explain why this argument is independent of the earlier dissection proof.
17. In a right triangle, the median from the right vertex to the hypotenuse is 7 cm. Find the hypotenuse.
18. M is the midpoint of AB in triangle ABC and AM = BM = CM = 6 cm. Find AB and prove C is a right angle.
19. Suppose AM = BM = CM but M is not specified to lie on AB. Must C be right? Use an equilateral triangle and its [circumcentre](../congruence/05-why-constructions-work-and-loci.md#10-equal-distances-from-three-non-collinear-points) as a counterexample.
20. **Optional challenge.** ABCD is convex. E, F, G, H are the midpoints of AB, BC, CD, DA. Prove EFGH is a parallelogram. If AC ⟂ BD, prove EFGH is a rectangle. Do not assume any area relationship.

## 7. Recap and exit check

Midpoint segments give a factor 1/2. The medians are concurrent because each locates the same point two-thirds along a median. Their six equal areas need not be congruent triangles. In a right triangle, the altitude gives three AA similarities and product identities; the hypotenuse median gives a separate equal-distance result with a valid converse.

E1. Two side midpoints are joined in a triangle whose third side is 18 cm. Find the join.  
E2. A median has length 24 cm. Find its two centroid pieces, listing the vertex piece first.  
E3. A right triangle's hypotenuse pieces are p = 9 cm and q = 16 cm. Find its altitude.  
E4. What extra condition is needed before CM = AM = BM forces angle C to be right?

[Exit answers](../../solutions/similarity/03-midpoints-medians-and-right-triangles.md#exit-check) · [Next: length, area and volume scale](04-length-area-and-volume-scale.md)
