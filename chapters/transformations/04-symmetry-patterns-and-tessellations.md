# X04 — Symmetry, patterns and tessellations

[Previous: similarity transformations](03-similarity-transformations.md) · [Home](../../README.md) · [Theorems](../../reference/theorems.md) · [Solutions](../../solutions/transformations/04-symmetry-patterns-and-tessellations.md)

**Place in the book:** Part VI, transformations and symmetry.  
**Prerequisites:** [X02's composition, invariant sets and reflection pairs](02-composing-transformations.md), [A04's polygon angles](../angles/04-quadrilateral-and-polygon-angles.md), [C03's triangle/quadrilateral results](../congruence/03-triangle-and-quadrilateral-proofs.md), and [C05's centre and locus arguments](../congruence/05-why-constructions-work-and-loci.md).  
**You will learn to:** state exactly what a symmetry preserves, count polygon symmetries with reasons, distinguish finite figures from infinite patterns, and prove elementary tiling results.

**CAPS reference:** informal pattern description and tiling activities precede the Senior Phase motion work. The [source notes](../../reference/caps-cross-reference.md#symmetry-patterns-and-tessellation) separate those activities from the regular-polygon and tessellation proofs developed here; unverified earliest introduction grades remain unassigned.

Suggested sessions: Sections 1–3 for exact symmetry, Sections 4–6 for patterns and tessellations. A finite drawing illustrates an infinite tiling; the continuation rule must explain what happens beyond its border.

## Diagnostic — choose your route

1. A half-turn exchanges the endpoints of a segment. Is that a symmetry of the segment?
2. Does an ordinary non-square rectangle have a diagonal mirror axis?
3. If tile angles sum to 360° at one vertex, has a whole-plane tiling been proved?

**Answers:** yes, the set maps onto itself; no; no, a global cover without gaps or interior overlap still needs justification. If familiar, read the regular-polygon proof and tiling constructions, then attempt Exercises 7–20.

<a id="symmetry"></a>
## 1. Symmetry is equality of the complete figure and its image

> **Definition — symmetry.** A symmetry of a figure S is an isometry f with **f(S) = S**. Individual points may move; the whole figure returns as a set. A mirror axis or rotational symmetry must also preserve any colours, labels or decorations that are specified as part of S.

Use [X02's invariant-set distinction](02-composing-transformations.md#6-a-fixed-point-is-different-from-an-invariant-set): “maps onto itself” does not mean “fixes each point”. The square outline has four mirror axes, but writing a different permanent letter at each vertex can remove them. In diagrams below, vertex letters are reference names unless explicitly declared decorations.

<a id="line-rotational-symmetry"></a>
### Line and rotational symmetry

> **Definitions — line and rotational symmetry.** A line ℓ is a mirror axis, or line of symmetry, when reflection in ℓ maps the figure onto itself. A rotational symmetry is a rotation mapping it onto itself. A non-trivial rotational symmetry turns by more than 0° and less than 360° in one chosen sense.

### Theorem T-X04-01 — combine and reverse symmetries

Identity is a symmetry of every figure. If f(S) = S and g(S) = S, then g(f(S)) = g(S) = S, so g ∘ f is a symmetry too. Applying f⁻¹ to f(S) = S gives f⁻¹(S) = S, so the inverse is a symmetry. In particular, two mirror symmetries through intersecting axes give the double-angle rotational symmetry proved in [X02](02-composing-transformations.md#5-two-intersecting-mirrors-produce-a-rotation).

<a id="rotational-order"></a>
## 2. Counting finite rotational symmetries

> **Definition — rotational order about O.** When there are finitely many rotational symmetries about O, the order is their number of distinct turns from 0° up to but excluding 360°. **Count the identity turn 0° once.** Order 1 means no non-trivial rotational symmetry about that centre.

For a polygon there are finitely many such turns: a vertex not at O must map to one of finitely many vertices. If there is a least positive symmetry turn θ, repeat it. Subtracting as many θ turns as possible from 360° leaves a turn smaller than θ; by the composition/inverse result that leftover is also a symmetry. Minimality forces it to be zero. Therefore **order = 360°/θ**, an integer. For order 1 the positive full-turn description is 360°, although it is the same final rule as 0°.

### Worked example 1 — identify the shape before counting

For unmarked outlines or filled regions:

| Figure, with restrictions stated | Mirror axes | Rotational order and centre |
| --- | --- | --- |
| Equilateral triangle | 3 | 3, at its common median point |
| Isosceles triangle that is not equilateral | 1 | 1; no non-trivial rotation |
| Scalene triangle | 0 | 1; no non-trivial rotation |
| Square | 4 | 4, at its diagonal intersection |
| Rectangle that is not a square | 2, through opposite side midpoints | 2, at its diagonal intersection |
| Rhombus that is not a square | 2, its diagonals | 2, at its diagonal intersection |
| Circle | Infinitely many, every diameter line | Every turn about its centre; no finite rotational order |

Here is why the restrictions matter. A triangle reflection fixes one vertex and exchanges the others, requiring equal sides from that vertex; C03 gives the converse through the isosceles median. A non-trivial triangle rotation would cycle all three vertices and their side lengths, requiring an equilateral triangle. Its centre cannot be a vertex: the unique circumcentre is preserved, so X01 forces that centre to be the rotation centre.

For rectangles and rhombi, [C03's diagonal and midpoint properties](../congruence/03-triangle-and-quadrilateral-proofs.md) verify the listed maps. A polygon mirror must permute corners and sides. For a quadrilateral, an axis either passes through two opposite vertices or through two opposite side midpoints. Rectangle diagonal axes would exchange unequal adjacent sides; rhombus side-midpoint axes would force right angles. A rotation of their four vertices has order 2 or 4; a fixed vertex is impossible for these centred convex figures. A quarter-turn would require the square case. These checks exclude extra symmetries rather than relying on appearance.

![A non-square rectangle has two midpoint axes and a half-turn; a non-square rhombus has its two diagonal axes and a half-turn.](../../diagrams/transformations/04-symmetry-tests.svg)

*Figure 1. The rectangle's unequal side lengths and the rhombus's non-right angles exclude square-only symmetries. Reference letters are not decorations. Schematic.*

<a id="regular-polygon-fan"></a>
## 3. Why a regular n-gon has n axes and order n

### Lemma L-X04-01 — equal central triangles

Take a convex **[regular polygon](../foundations/03-figures-and-classification.md#5-regularity-requires-sides-and-angles)** with n ≥ 3 sides, each of length s. Its interior angles all equal **α = (n − 2)180°/n**, by A04. We first justify the central picture instead of assuming that “regular” already means equal circle spacing.

At consecutive vertices A and B, the interior-angle bisectors meet at O on the inner side of AB: their base angles α/2 are positive and total α < 180°, so [C04's accepted ray-intersection foundation E-CX3](../congruence/04-straightedge-and-compass-constructions.md#2-state-the-existence-facts-we-use) applies. Triangle ABO is isosceles. For the next vertex C, triangles ABO and CBO have AB = BC, common BO and equal included half-angles at B. SAS makes them congruent. Thus OA = OC, and CO is the interior-angle bisector at C. The correct half-plane is fixed by convex boundary order and the unique interior half-angle ray. Repeat around the boundary.

Consequently O lies on the inner side of every edge, hence inside the convex polygon, and all vertex radii agree. The n central triangles are congruent, fill the polygon, and each has apex angle **180° − α = 360°/n**. The centre is unique, since three non-collinear vertices already determine a unique circumcentre by C05.

<a id="regular-polygon-symmetries"></a>
### Theorem T-X04-02 — regular-polygon symmetry counts

The equal central fan shows that rotating one vertex step, **360°/n**, carries every vertex, side and interior region to the next. No smaller positive turn can be a symmetry, since one vertex must land on a vertex. Thus the rotational order is **n**.

Reflection in a line through O midway between a chosen vertex ray and any target vertex ray reverses the equal angular steps and permutes the vertices, sides and interior. There are exactly **n** distinct axes: for the case where that vertex is fixed the axis is its own radial line; for each other target the axis is the perpendicular bisector of the joining chord. Every symmetry preserves the unique equal-radius centre O, so every mirror axis must pass through O; the possible image of one vertex therefore also bounds the count by n.

If n is odd, each axis passes through a vertex and the opposite side midpoint. If n is even, half the axes join opposite vertices and half join opposite side midpoints. This concerns an unmarked regular polygon, not every decorative design inside it.

![A regular hexagon has a sixty-degree central fan and six mirror axes: three through opposite vertices and three through opposite side midpoints.](../../diagrams/transformations/04-regular-hexagon.svg)

*Figure 2. Six congruent central triangles justify the equal spacing. Axis line patterns distinguish the two kinds; colour is supplementary. Schematic.*

### Worked example 2 — forward and reverse counts

An unmarked regular decagon has **10 axes**, order **10**, and least positive turn **36°**. An unmarked regular polygon whose least positive turn is 40° has n = 360/40 = **9** sides and 9 axes. A general figure of rotational order 9 need not be a polygon with nine sides; the regular-polygon hypothesis is doing work.

<a id="periodic-pattern"></a>
## 4. Finite figures and infinite repeating patterns

> **Definitions — bounded figure and periodic pattern.** A figure is bounded if it fits inside some circle of finite radius. An infinite pattern is periodic when some non-zero translation maps the entire pattern, including its specified markings, onto itself.

### Theorem T-X04-03 — a bounded nonempty figure has no translation or glide symmetry

If a non-zero translation were a symmetry, starting at any point of the figure and repeatedly applying it would produce points advancing by the same positive step along a line. Those points eventually leave every finite circle, contradicting boundedness. A glide symmetry would have its square as a symmetry by T-X04-01, but [X02](02-composing-transformations.md#7-a-reflection-combined-with-a-slide-along-its-mirror) makes that square a non-zero translation. Thus it is impossible too.

An infinite pattern can have translations and glides. Its visible rectangular crop need not have the same symmetries: boundaries of the crop are not boundaries of the infinite pattern. Conversely, a symmetric tile outline does not guarantee that an arrangement of marked tiles has every symmetry of that outline.

![A bounded rectangle is contrasted with a patch of an infinite square grid carrying identical right-pointing arrows; the arrows remove vertical mirror and quarter-turn symmetries.](../../diagrams/transformations/04-pattern-symmetry.svg)

*Figure 3. In the right-hand pattern all arrows continue identically in every cell of the infinite grid. One-cell translations and horizontal mirrors preserve it; vertical mirrors reverse the arrows. The dashed guide is not a decoration. Schematic.*

<a id="tessellation"></a>
## 5. Tiling the whole plane

> **Definitions — tessellation; edge-to-edge tiling.** A tessellation is a collection of tiles covering the whole plane without gaps or overlapping interiors. Shared boundaries are allowed. An edge-to-edge polygon tiling has each meeting along a whole common edge or at a common vertex; a vertex of one tile does not stop inside another tile's edge.

> **Definition — regular tessellation.** An edge-to-edge tessellation using congruent copies of one kind of convex regular polygon is a regular tessellation, in the convention used here.

<a id="regular-tessellations"></a>
### Theorem T-X04-04 — the three regular tessellations

If q tiles meet at a vertex, their whole polygon corners must total 360°. With n sides and α = (n − 2)180°/n,

$$q\frac{(n-2)180^\circ}{n}=360^\circ,
\qquad q=\frac{2n}{n-2}=2+\frac4{n-2}.$$

Both n and q are integers, with n ≥ 3 and q ≥ 3 because each corner is less than 180°. For q to be an integer, the positive integer n − 2 must divide 4. Its only possibilities are 1, 2, 4. Thus **n = 3, 4, 6**, respectively **q = 6, 4, 3**.

This is a necessary-angle calculation. Existence needs constructions too: square rows give the square grid. Pair two equilateral triangles along a side into a rhombus and repeat that cell along its two side directions to give the triangular grid.

To obtain hexagons, select every third vertex in one horizontal row of the triangular grid. In each next row, shift the selection by one vertex index to the right. The three vertices of each small triangle occupy the three different positions in that repeating three-class rule, so each small triangle has exactly one selected vertex. Group the six triangles incident to each selected vertex. Every triangle is in exactly one group, and the equal central fan makes each group a regular hexagon. This proves a cover without gaps or interior overlap. For side s, the resulting hexagon centres have horizontal spacing 3s within a row, vertical row spacing (√3)s/2, and alternate rows shifted horizontally by 3s/2. The diagrams show finite patches of the continuing grids. All three angle candidates therefore occur.

![Finite patches of equilateral-triangle, square and regular-hexagon tilings show respectively six, four and three corners meeting at a vertex.](../../diagrams/transformations/04-regular-tilings.svg)

*Figure 4. These patches continue across the plane. Cropped boundary tiles are not additional tile types. Schematic.*

### Worked example 3 — a failed candidate and a mixed candidate

A regular pentagon has corner angle 108°. Since 360/108 = 10/3 is not an integer, congruent regular pentagons cannot give a regular tessellation. This statement concerns **regular** pentagons under the stated edge-to-edge convention; it does not decide every possible pentagonal tiling.

A regular octagon has angle 135°. It does not tile alone, but **90° + 135° + 135° = 360°** suggests a mixed square–octagon tiling. A construction below verifies that suggestion globally; the one angle equality alone would not do so.

<a id="triangle-tessellation"></a>
## 6. Two constructions beyond the regular list

### Theorem T-X04-05 — every non-degenerate triangle tiles the plane

Start with triangle ABC. A half-turn about the midpoint of AB exchanges A and B and sends C to C′. The two triangles fit on opposite sides of AB, making parallelogram **A–C–B–C′**: the half-turn makes each pair of opposite sides parallel and equal. Repeat that parallelogram in rows along its two side directions. Opposite edges match; adjacent parallel rows fill strips, and the strips cover the plane. Keeping the diagonal AB in every cell gives a tiling by congruent copies of the original triangle. It need not be equilateral or even isosceles.

![A scalene triangle and its half-turn mate form a parallelogram that repeats in two side directions; each cell retains its triangle division.](../../diagrams/transformations/04-triangle-tiling.svg)

*Figure 5. A repeated parallelogram cell gives the global cover. The patch is displayed at half the cell panel's drawing scale; its tiles represent congruent copies of the original triangle. Congruence follows from the half-turn. Schematic.*

<a id="mixed-square-octagon"></a>
### Construction — squares and regular octagons

Start with a square grid of side L. At every corner of every square, cut off an isosceles right triangle with perpendicular legs x along the original edges. Choose **L = (2 + √2)x**, with x > 0; √2x here abbreviates (√2) × x. Each remaining octagon has four old-edge pieces of length L − 2x = √2x and four cut edges of length √2x, all with interior angles 135°. Hence it is regular.

At every original grid vertex, the four removed corner triangles join into a tilted square of side √2x. Retain that square as the second tile type. The original grid was an exact plane cover, and its finite corner partitions leave neither gaps nor overlapping interiors. All meeting edges have length √2x. This proves the mixed tiling exists, with one square and two octagons at each new vertex.

![Cutting equal right-isosceles corners from a square grid produces regular octagons and the tilted squares filling the removed-corner regions.](../../diagrams/transformations/04-mixed-octagons.svg)

*Figure 6. The ratio L/x is chosen to make the two kinds of octagon edge equal. This mixed tiling is not a regular tessellation under the one-polygon-type definition. Schematic.*

## 7. Exercises

Specify whether outlines, filled regions, labels and colours count as part of the figure. [Full solutions](../../solutions/transformations/04-symmetry-patterns-and-tessellations.md) justify both counts and constructions.

1. Define symmetry in terms of an isometry and a set. Must every point of a symmetric figure stay fixed?
2. Give the mirror-axis count and rotational order of an unmarked non-square rectangle. Explain why its diagonals fail as mirrors.
3. Give those counts for an unmarked non-square rhombus. Why does allowing the square case change both counts?
4. Give those counts for equilateral, non-equilateral isosceles and scalene triangles, with reasons.
5. Find the axes, rotational order and least positive turn of an unmarked regular decagon.
6. An unmarked regular polygon has least positive symmetry turn 40°. Find its number of sides and axes. Why is the regular-polygon hypothesis needed?
7. Prove that composing two symmetries of one figure gives another symmetry, and that inverses are symmetries.
8. A figure has mirror symmetries in lines meeting at an ordered angle of 30°. What rotational symmetry follows? Does this alone prove the figure is a regular hexagon?
9. Explain how permanent distinct labels at a square's four vertices can destroy all its non-identity symmetries.
10. For a regular hexagon, distinguish its two kinds of axes and count each. Explain why there are no extra axes off its centre.
11. Sketch an unmarked circle. Describe its mirror axes and rotations; explain why “rotational order 360” is incorrect.
12. Prove that a bounded nonempty figure has no non-zero translation symmetry, and deduce that it has no glide symmetry.
13. In Figure 3's infinite marked grid, test one-cell horizontal translation, horizontal reflection, vertical reflection and a quarter-turn. Include the arrows in the test.
14. State the no-gap, no-interior-overlap and whole-plane requirements of a tessellation. What extra restrictions define a regular tessellation here?
15. Derive q = 2 + 4/(n − 2), and list the integer pairs (n, q) for regular tessellations.
16. Explain why regular pentagons fail the regular-tessellation angle test. Does the argument rule out every non-regular pentagonal tiling?
17. Verify the vertex angle sum for a square with two regular octagons. Why does that equation need a global construction as well?
18. Prove that any non-degenerate triangle tiles by completing it to a parallelogram with a half-turn mate.
19. In the square–octagon construction, choose x = 1 cm. Find L and every new tile's side length exactly; verify both kinds of octagon edge agree.
20. **Optional challenge.** Reproduce the regular-polygon central-fan argument from equal sides and equal interior angles, then use the unique centre and one vertex's possible images to prove exactly n mirror axes. Do not assume equal circle spacing as an extra definition.

## 8. Recap and exit check

Symmetry concerns the complete specified figure and allows points to permute. Regular-polygon counts follow from a justified equal central fan. Bounded figures cannot have non-zero translation or glide symmetry, while infinite patterns can. Angle sums restrict tilings locally; repeating constructions establish their existence across the whole plane.

E1. State the least positive turn and rotational order of an unmarked regular octagon.  
E2. How many square corners meet at a vertex of the regular square tiling?  
E3. Does any scalene triangle tile the plane? Name the construction.  
E4. Is one vertex angle sum of 360° sufficient to verify an arbitrary proposed tessellation?

[Exit answers](../../solutions/transformations/04-symmetry-patterns-and-tessellations.md#exit-check).

[Next: the Cartesian plane](../coordinates/01-the-cartesian-plane.md).
