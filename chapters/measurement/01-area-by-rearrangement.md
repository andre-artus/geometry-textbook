# M01 — Area by rearrangement

[Previous: construction proofs and loci](../congruence/05-why-constructions-work-and-loci.md) · [Home](../../README.md) · [Solutions](../../solutions/measurement/01-area-by-rearrangement.md)

**Place in the book:** Part IV, measurement in the plane and in space.  
**Prerequisites:** [F06's area model and rectangle formula](../foundations/06-area-and-square-units.md#accepted-properties-of-elementary-area), [triangle angle results](../angles/03-triangle-angle-theorems.md), [C03's parallelogram properties](../congruence/03-triangle-and-quadrilateral-proofs.md#theorem-t-c03-03--parallelogram-opposite-sides-and-angles-are-equal-adjacent-angles-are-supplementary), and [perpendicular distance between parallels](../congruence/05-why-constructions-work-and-loci.md#8-distance-from-a-point-to-a-line).\
**You will learn to:** distinguish height from sloping side length, derive triangle/parallelogram/trapezium formulas, and justify a composite-area calculation.

**CAPS reference:** triangle formulas are used in the Senior Phase overview, while Grade 8 explicitly extends decomposition of polygons. This is a scoped placement, not a completed first-exposure audit of every formula. See the [measurement notes](../../reference/caps-cross-reference.md#plane-formulas-pythagoras-and-circles).

## Diagnostic — choose your route

1. What area properties let us move pieces or subtract a cut-out?
2. For a horizontal chosen base, is a sloping side necessarily its height?
3. If a triangle has area 24 cm² and base 8 cm, must its height be 3 cm?

**Answers:** invariance under rigid motions and finite additivity; no; no, its height is 6 cm, since a triangle occupies half the corresponding base-times-height product. If these are familiar, read the external-height proof, then try Exercises 9–18.

<a id="base-height"></a>
## 1. Choose a base, then find its perpendicular height

> **Definitions — base, altitude and height of a triangle.** Any side may be chosen as the base. The altitude for that base is the perpendicular segment from the opposite vertex to the line containing the base. Its length is the corresponding height. The foot can lie on the base segment, at an endpoint, or outside the segment.

Base and height belong together. Choosing a different base generally changes the corresponding height, even though the area stays the same. We use **b** for a base length and **h** for its perpendicular height. They must use compatible length units.

> **Definition — height between parallel bases.** For a parallelogram or trapezium with a chosen pair of parallel base lines, the height is their perpendicular separation. It is constant by the [two-parallel-line distance result](../congruence/05-why-constructions-work-and-loci.md#8-distance-from-a-point-to-a-line).

Turning a figure does not change its area or these perpendicular relationships. A height need not be vertical on the page. A right-angle mark or a stated perpendicular condition identifies it; appearance alone does not.

<a id="right-triangle-area"></a>
## 2. A right triangle is half a rectangle

### Theorem T-M01-01 — a right triangle with perpendicular legs b and h has area bh/2

Complete its legs to a rectangle. A diagonal divides that rectangle into two triangles with equal corresponding side lengths: the opposite rectangle sides agree and the diagonal is shared. **SSS** makes the triangles congruent, so they have equal areas by [F06's movement invariance](../foundations/06-area-and-square-units.md#accepted-properties-of-elementary-area). Their interiors do not overlap and together they fill the rectangle.

The rectangle has area bh. Therefore each triangle has area **bh/2**. The diagonal is not the height for either of the perpendicular leg bases.

![A diagonal partitions a rectangle of base b and height h into two congruent right triangles of equal area.](../../diagrams/measurement/01-right-triangle-area.svg)

*Figure 1. Opposite sides and the common diagonal supply SSS. Congruence and additivity justify the factor one-half; measuring the coloured piece is unnecessary. Schematic.*

<a id="triangle-area"></a>
## 3. Every triangle has area bh/2

### Theorem T-M01-02 — triangle area is half the chosen base times its corresponding height

For triangle ABC choose AB as base and let H be the perpendicular foot from C to line AB. Put AB = b and CH = h.

- **H between A and B:** add the two right-triangle areas ACH and BCH. Their sum is $(AH+HB)h/2=ABh/2$.
- **H at A or B:** the triangle is already right, so T-M01-01 applies directly.
- **H outside AB:** suppose the order is H–A–B. The large right triangle BCH consists of ABC and ACH with disjoint interiors. Subtract: $A_{ABC}=(BH-AH)h/2=ABh/2$. The opposite outside position is handled by exchanging A/B.

Thus in every case,

$$A_{\triangle}=\frac12 bh.$$

The subscript triangle identifies the region whose area is meant; it is not another operation. The proof uses F06's rectangle formula, including its explicitly accepted extension to arbitrary real side lengths. No new area-continuity proof is being claimed here.

![One triangle's perpendicular height falls inside its base, while another's height falls on an extension beyond an endpoint. Both have base 8 and height 3.](../../diagrams/measurement/01-triangle-heights.svg)

*Figure 2. Both triangles have area 12 square units. In the outside case subtract two right-triangle areas; do not replace the perpendicular height with a sloping side. Supplied lengths; schematic.*

### Worked example 1 — identify the right pair

A triangle has base 8 cm, perpendicular height 3 cm, and a sloping side 5 cm. Its area is **8 × 3 / 2 = 12 cm²**. The 5 cm side is irrelevant to this base-height calculation. Using 8 × 5 / 2 would require 5 cm to be the perpendicular height, which it is not.

### Worked example 2 — recover a missing height

A triangle has area 42 cm² and base 12 cm. From $42=12h/2=6h$, divide by 6 to get **h = 7 cm**. More generally, $h=2A/b$ for positive b. The units work: square units divided by length units give length units.

<a id="parallelogram-area"></a>
## 4. Parallelogram area is bh

### Theorem T-M01-03 — a parallelogram has area base × perpendicular height

In parallelogram ABCD, draw diagonal AC. Triangles ABC and CDA have equal base lengths AB/CD by [T-C03-03](../congruence/03-triangle-and-quadrilateral-proofs.md#theorem-t-c03-03--parallelogram-opposite-sides-and-angles-are-equal-adjacent-angles-are-supplementary). Their heights are the common perpendicular separation h of those parallel base lines. Each triangle has area bh/2, so together they give

$$A_{\text{parallelogram}}=bh.$$

This works even when the parallelogram leans so far that an altitude falls outside a base segment. We already proved the needed external-height triangle case. A familiar “cut off the end and move it” picture illustrates the result for suitable positions, but is not used to skip those cases.

<a id="trapezium-area"></a>
## 5. Trapezium area is the mean of the parallel bases times height

### Theorem T-M01-04 — a trapezium with parallel base lengths a and b has area (a + b)h/2

Our **[trapezium](../foundations/03-figures-and-classification.md#trapezium)** convention includes parallelograms. The figure is simple and non-degenerate. With AB ∥ CD, its boundary order puts A/B along one line and C/D along the other in the opposite traversal direction; the region is convex. A diagonal AC therefore partitions it into triangles ABC and ACD.

These triangles have bases AB and CD and the same perpendicular height h between the lines. Their areas add:

$$A_{\text{trapezium}}=\frac12 ah+\frac12 bh=\frac12(a+b)h.$$

> **Definition — mean of two lengths.** Their mean is their sum divided by 2, after using the same unit.

Thus take the average parallel-base length, then multiply by perpendicular height. If a = b, the formula reduces to bh, agreeing with the parallelogram result. It is the parallel sides, not any convenient pair of sides, that enter the average.

![A parallelogram and a trapezium are each split by a diagonal into triangles with equal perpendicular heights between the parallel base lines.](../../diagrams/measurement/01-parallelogram-trapezium.svg)

*Figure 3. The parallelogram has base 7 and height 4, hence area 28. The trapezium's parallel bases are 10 and 6 with height 4, hence area 32. Lengths use one common unit; schematic.*

### Worked example 3 — compatible units first

A trapezium has parallel bases 1.2 m and 80 cm, and perpendicular height 50 cm. Convert to metres: 1.2 m, 0.8 m, 0.5 m. Its area is **(1.2 + 0.8) × 0.5 / 2 = 0.5 m²**. In centimetres, $(120+80)\times50/2=5\,000\text{ cm}^2$, which agrees.

<a id="composite-area-formulas"></a>
## 6. Composite regions and formula choice

### Worked example 4 — a wall with a roof-shaped top and an opening

A rectangular region is 10 m wide and 6 m high. A triangle on its top has base 10 m and perpendicular height 4 m. A 2 m by 3 m opening is removed from the rectangular part.

The two outer pieces meet only along an edge, so add their areas; then subtract the opening:

$$A=(10\times6+\tfrac12\times10\times4-2\times3)\text{ m}^2=74\text{ m}^2.$$

![A composite wall consists of a 10 by 6 rectangle and a triangular top of height 4, with a 2 by 3 opening removed.](../../diagrams/measurement/01-composite-area.svg)

*Figure 4. The dashed roof base is an internal join. The white opening is absent material. All stated dimensions are in metres; schematic.*

**Check:** the full outer region is 80 m²; removing 6 m² leaves 74 m². A perimeter calculation would follow different boundaries and would require the roof's sloping lengths. Area data must not silently be treated as a full perimeter specification.

| Region | Area formula | Check before using it |
| --- | --- | --- |
| Rectangle | lw | Adjacent sides perpendicular; common units. |
| Triangle | bh/2 | Height perpendicular to the chosen base line. |
| Parallelogram | bh | Opposite pairs parallel; h is their perpendicular separation. |
| Trapezium | (a + b)h/2 | a/b are the parallel bases; h is their perpendicular separation. |

Equal base and equal corresponding height give equal triangle areas, but need not give congruent triangles. Area is one invariant, not a complete congruence test. A partition or subtraction must account for every region once, with no overlapping interiors counted twice.

## 7. Exercises

Show the formula, its geometric conditions and the units. [Full solutions](../../solutions/measurement/01-area-by-rearrangement.md) explain the proof and numerical checks.

1. Explain the difference between an altitude segment and its height length. Can its foot lie outside the base segment?
2. Complete a right triangle with legs 6 cm and 4 cm to a rectangle. Prove its area is 12 cm² using congruence and additivity.
3. Find triangle areas for (a) base 9 cm, height 4 cm, (b) base 2.4 m, height 1.5 m.
4. A triangle has base 8 cm, perpendicular height 3 cm and another side 5 cm. Find its area and explain why 20 cm² is unsupported.
5. In the outside-height proof, AH = 2 cm, AB = 8 cm and CH = 3 cm with H–A–B. Find the two right-triangle areas and their difference.
6. A triangle has area 42 cm² and base 12 cm. Find its height. Another has area 30 m² and height 5 m; find its base.
7. Find a parallelogram's area with base 7 cm, height 4 cm and sloping side 5 cm. Identify the unused datum.
8. Prove the parallelogram formula using a diagonal. Which earlier theorem handles a height whose foot is outside the segment?
9. Find a trapezium's area with parallel bases 10 cm and 6 cm and perpendicular height 4 cm. Show the two triangle contributions.
10. Find the area with bases 1.2 m and 80 cm and height 50 cm. Give the answer in m² and cm².
11. A trapezium has area 63 cm², parallel bases 12 cm and 6 cm. Find its height and check by substitution.
12. Explain why the trapezium formula agrees with the parallelogram formula when its two parallel base lengths are equal.
13. Find Figure 4's remaining area. Explain the additivity or subtraction rule at each step.
14. A 12 m by 5 m rectangle has a triangular notch removed, with notch base 4 m and perpendicular depth 3 m. Find the remaining area.
15. A triangle has area 24 cm² and one base of 8 cm. The same triangle is described using a different base of 12 cm. Find both corresponding heights.
16. **Error analysis.** A learner averages a trapezium's two non-parallel legs and multiplies by height. Explain the missing hypothesis, and identify the sides the formula actually needs.
17. Two triangles have the same 8 cm base and the same 3 cm height. Must they be congruent? Explain how one can have a right angle while another has an outside altitude foot, without changing their areas.
18. **Optional challenge.** In a convex quadrilateral, a diagonal of length d divides it into two triangles. Their opposite vertices have perpendicular distances h₁ and h₂ from the diagonal line. Prove the total area is d(h₁ + h₂)/2. State why the position of those vertices matters.

## 8. Recap and exit check

Triangle area follows from rectangle area, congruence and addition/subtraction, including the outside-height case. Splitting into triangles then gives parallelogram and trapezium formulas. Choose a base and its corresponding perpendicular height, keep units compatible, and justify every piece in a composite calculation.

E1. Find a triangle's area with base 10 cm and height 7 cm.  
E2. A parallelogram has base 9 cm and perpendicular height 4 cm. Find its area.  
E3. Find a trapezium's area with parallel bases 8 m and 4 m and height 5 m.  
E4. Must a triangle's altitude foot lie on its base segment?

[Check the exit answers](../../solutions/measurement/01-area-by-rearrangement.md#exit-check).

[Next: Pythagoras and its converse](02-pythagoras-and-its-converse.md) · [Definitions index](../../reference/definitions.md)
