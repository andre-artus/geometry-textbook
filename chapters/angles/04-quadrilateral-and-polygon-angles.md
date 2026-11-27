# A04 — Quadrilateral and polygon angles

[Previous: triangle angle theorems](03-triangle-angle-theorems.md) · [Home](../../README.md) · [Theorems](../../reference/theorems.md) · [Solutions](../../solutions/angles/04-quadrilateral-and-polygon-angles.md)

**Place in the book:** Part II, angle relationships and deduction.  
**Prerequisites:** [simple, convex and concave polygons](../foundations/03-figures-and-classification.md#polygon), [interior angles and diagonals](../foundations/03-figures-and-classification.md#interior-angle), [triangle angle sum](03-triangle-angle-theorems.md#2-prove-the-triangle-angle-sum), and [linear-pair sums](01-angles-at-a-point-and-on-a-line.md#3-straight-line-sums).\
**You will learn to:** derive polygon angle sums, handle reflex interior angles, distinguish a general polygon from a regular one, and check conditions in interior- and exterior-angle calculations.

**CAPS reference:** investigation of quadrilateral angle sums is specified in Grade 8 and general polygon angle sums in Grade 9. See the [source notes](../../reference/caps-cross-reference.md#triangle-and-polygon-angle-sums). The concave extension and its stated supporting fact are part of this book's explanation.

## Diagnostic — choose your route

1. Into how many triangles does a diagonal divide a convex quadrilateral?
2. Does a concave polygon's reflex interior angle get counted as its smaller outside opening?
3. Does $360\div n$ give one exterior angle of every convex n-sided polygon?

**Answers:** two; no, count the actual reflex interior angle; no, dividing the total equally requires equal exterior angles. If these are secure, read the proof scopes in Sections 1–3, then attempt Exercises 9, 10, 12–16.

<a id="n-gon"></a>
## 1. Count triangles in a convex polygon

An **n-gon** is a polygon with $n$ sides, where $n$ is a whole number at least 3. Its vertices are distinct and listed in boundary order. Our [simple-polygon convention](../foundations/03-figures-and-classification.md#polygon) excludes crossed boundaries, holes and redundant vertices along one straight side.

For a [convex polygon](../foundations/03-figures-and-classification.md#convex-and-concave-polygons), draw diagonals from one vertex to every non-adjacent vertex. Each diagonal stays inside the polygon. These diagonals meet only at their common starting vertex and divide the figure into a fan of triangles.

![A convex hexagon is divided into four triangles by three diagonals from vertex A.](../../diagrams/angles/04-convex-polygon-fan.svg)

*Figure 1. In hexagon ABCDEF, the diagonals AC, AD and AE divide the interior into ABC, ACD, ADE and AEF. The dashed diagonals are partitions, not extra polygon sides. Schematic; no angle measurements are supplied.*

The chosen vertex has $n-1$ other vertices. Two are its neighbours and already joined to it by sides, so there are **$n-3$ diagonals** in this fan. They make **$n-2$ triangles**. This is a fan count from one boundary vertex; it is not the count obtained by joining every vertex to a new interior point.

<a id="convex-angle-sum"></a>
### Theorem T-A04-01 — a convex n-gon's interior-angle sum is (n − 2) × 180°

**Proof:** the fan consists of $n-2$ triangles, each with angle sum 180° by [T-A03-01](03-triangle-angle-theorems.md#2-prove-the-triangle-angle-sum). At polygon vertices the triangle angles exactly partition the polygon's interior angles. There are no new interior vertices contributing extra angles. Therefore

$$S_n=(n-2)\times180^\circ.$$

The notation $S_n$ means “the interior-angle sum for n sides”. The subscript n is a label telling you which polygon size is meant, not multiplication by n.

### Worked example 1 — quadrilateral and heptagon sums

For a convex quadrilateral, one diagonal gives two triangles, so the sum is **360°**. For a convex heptagon, the fan gives $7-2=5$ triangles, so the sum is **900°**.

**Check:** a triangle gives $(3-2)\times180^\circ=180^\circ$, agreeing with A03. Using $n\times180^\circ$ would count two triangles too many for this boundary-vertex fan.

<a id="triangulation"></a>
## 2. Concave polygons require an internal partition

> **Definition — vertex triangulation.** A vertex triangulation divides a simple polygon into non-overlapping, non-degenerate triangles using internal diagonals between its existing vertices. Diagonals meet only at shared endpoints. It adds no new vertices, and the triangles cover the polygon without gaps.

For concave polygons, a fan drawn from an arbitrary vertex can leave the polygon. The convex fan proof does not justify those outside pieces. Inspect the actual region and use diagonals that stay inside it.

![A concave pentagon is triangulated using diagonals from its indented vertex C to A and E, covering its three regions without crossing outside.](../../diagrams/angles/04-concave-triangulation.svg)

*Figure 2. The pentagon is ABCDE in boundary order. Diagonals AC and CE divide it into ABC, ACE and CDE. The interior angle at C is the reflex turn through all three triangle sectors, not the smaller opening in the notch. Schematic.*

<a id="triangulation-existence"></a>
### A supporting geometric fact, stated separately

> **Accepted decomposition fact E-TR1 — triangulation existence.** Every simple polygon in our setting admits a vertex triangulation.

A full proof of existence is not supplied in this chapter; [MIT's polygon-triangulation theorem statement](https://groups.csail.mit.edu/graphics/classes/6.838/F01/lectures/PolygonTriangulation/theorem_3_1.html) provides an external reference for the accepted result. This fact is not needed for the direct convex fan proof above. The displayed concave example can be checked directly; the existence statement concerns all simple polygons, not just that example.

We can nevertheless prove the triangle count for **any given vertex triangulation**, instead of assuming that count as another fact.

<a id="simple-polygon-angle-sum"></a>
### Theorem T-A04-02 — the same sum holds for simple concave polygons, using the stated existence fact

**Count proof:** let a vertex triangulation have $t$ triangles and $d$ diagonals. Each non-crossing diagonal splits one current region into two, adding one piece. Starting with one polygon gives $t=d+1$.

Count all triangle edges with repetitions. There are $3t$. Each of the $n$ polygon boundary edges occurs once, while each internal diagonal occurs twice, once for each neighbouring triangle. Thus $3t=n+2d$.

Substitute $d=t-1$:

$$3t=n+2(t-1),\qquad t=n-2.$$

The triangles exactly partition every interior angle, including any reflex one. By the triangle-sum theorem and angle addition, the polygon sum is again **$(n-2)\times180^\circ$**. The accepted existence fact supplies a triangulation for every simple polygon; the argument above proves the count and the angle-sum consequence once it is supplied.

**Scope:** the formula applies to our simple polygons, convex or concave. A self-crossing boundary or a region with a hole is outside that statement. It requires its own conventions and count.

### Worked example 2 — retain the reflex angle

**Question.** Three interior angles of a simple concave quadrilateral are 46°, 58° and 64°. Find the fourth.

**Solution.** Its sum is $(4-2)\times180^\circ=360^\circ$. The remaining measure is $(360-46-58-64)^\circ=192^\circ$.

**Check:** 192° is reflex, consistent with concavity. Replacing it with its smaller 168° outside opening would no longer count the polygon's actual interior angle. The formula adds interior measures, not whichever openings look smallest.

<a id="polygon-exterior-angle"></a>
## 3. Choose exterior angles consistently

For a **convex** polygon, traverse its boundary in one chosen direction. At each vertex, extend the incoming side beyond the vertex. The non-reflex angle from that forward extension to the outgoing side is the exterior **turning angle**. Make this same choice at every vertex.

If the interior angle there is $I$ and the chosen exterior is $E$, the linear pair gives $I+E=180^\circ$. A convex interior is less than 180°, so each chosen exterior turn is positive and less than 180°.

![A convex regular pentagon shows the forward extensions and five exterior turns in one traversal direction. Each turn is 72 degrees.](../../diagrams/angles/04-exterior-turns.svg)

*Figure 3. Follow A, B, C, D, E, then return to A. Each dashed segment continues the incoming edge forward, so the exterior turns are chosen consistently. This particular regular pentagon has 72° turns; the general sum proof below does not require equal turns. Schematic.*

<a id="exterior-sum"></a>
### Theorem T-A04-03 — one consistently chosen exterior turn at each convex vertex totals 360°

**Proof:** each interior-plus-exterior pair totals 180°. Across $n$ vertices, all these pairs total $n\times180^\circ$. Subtract the interior-angle sum:

$$\text{exterior sum}=n\times180^\circ-(n-2)\times180^\circ=360^\circ.$$

No equality of the individual angles was used. For an irregular convex polygon the turn sizes can differ, while the total still equals 360°.

### Why the convex condition matters for unsigned turns

At a concave vertex you turn in the opposite sense. In the [L-shaped region from F05](../../diagrams/foundations/05-composite-boundaries.svg), five corners have 90° interior angles and the notch corner C has a 270° interior angle. Following its boundary gives five quarter turns in one sense and one quarter turn in the other. The unsigned turn sizes total **540°**, whereas the net turn is one full turn.

Thus adding positive exterior magnitudes indiscriminately in a concave polygon does not use T-A04-03 correctly. A signed-turn convention can account for the opposite turn, but a formal treatment of directed angles comes later in T02. The convex theorem here uses only positive, consistently chosen turns.

<a id="equiangular-equilateral"></a>
## 4. Equal angles, equal sides and regular polygons

> **Definitions — equiangular and equilateral polygons.** An equiangular polygon has all interior angle measures equal. An equilateral polygon has all side lengths equal. A [regular polygon](../foundations/03-figures-and-classification.md#5-regularity-requires-sides-and-angles) meets both conditions.

Do not confuse *equiangular* with *regular*. A 6 cm by 4 cm rectangle has four equal interior angles but unequal adjacent side lengths, so it is equiangular and irregular.

<a id="equal-angle-formulas"></a>
### Corollary T-A04-04 — individual angles of a convex equiangular n-gon

Since the n interior measures are equal and sum to $(n-2)\times180^\circ$, each is

$$I_n=\frac{(n-2)\times180^\circ}{n}.$$

Its consistently chosen exterior measures are also equal, because each is $180^\circ-I_n$. Their 360° total therefore gives

$$E_n=\frac{360^\circ}{n}.$$

These formulas apply in particular to convex regular polygons. Equal side lengths are not needed for this angle calculation; equal angle measures are.

### Worked example 3 — a regular octagon

**Question.** Find one interior and one exterior turn of a convex regular octagon.

**Solution.** The interior sum is $6\times180^\circ=1080^\circ$, so each interior is $1080^\circ\div8=135^\circ$. Each exterior is $360^\circ\div8=45^\circ$.

**Check:** $135+45=180$, and eight 45° turns total 360°. Dividing 360° by eight finds an exterior turn, not an interior angle.

### Worked example 4 — find a missing polygon angle

**Question.** A convex pentagon has interior angles 90°, 110°, 115°, 125° and $x^\circ$. Find $x$.

**Solution.** Its sum is $3\times180^\circ=540^\circ$. The four known readings total 440, so **$x=100$**.

**Check:** all five readings are positive and less than 180°, and they total 540. Dividing 540 by five would give their average, 108°, rather than the missing angle of this irregular polygon.

### Worked example 5 — an inverse answer must be a possible side count

**Question.** A convex regular polygon has interior angle 150°. How many sides does it have? Could a convex regular polygon instead have every interior angle exactly 145°?

**Solution.** For 150°, each exterior is 30°, so $n=360\div30=12$. The first polygon is a **dodecagon**, a twelve-sided polygon.

For 145°, each exterior would be 35°, giving $n=360\div35=72/7$. That is not a whole number, so **no such regular polygon exists**. Rounding the side count would change the angle data and would not solve the stated exact problem.

<a id="parallel-quadrilateral-deduction"></a>
## 5. Use all the available quadrilateral information

### Worked example 6 — a parallelogram angle problem

**Question.** ABCD is a parallelogram in boundary order, with interior angle A equal to 68°. Find B, C and D.

**Solution.** The [parallelogram definition](../foundations/03-figures-and-classification.md#parallelogram) supplies $AD\parallel BC$ and $AB\parallel CD$. Using AB as a transversal, A and B are co-interior, so B is $180^\circ-68^\circ=112^\circ$. Using AD as a transversal gives D = 112° in the same way. The quadrilateral sum then gives C = $(360-68-112-112)^\circ=68^\circ$.

**Check:** both the parallel-line information and the 360° sum were used. A single known angle in a completely general quadrilateral would not determine all the others. Side and diagonal theorems for parallelograms are organised and proved in [C03](../congruence/03-triangle-and-quadrilateral-proofs.md#theorem-t-c03-03--parallelogram-opposite-sides-and-angles-are-equal-adjacent-angles-are-supplementary).

## 6. Exercises

State whether you need simplicity, convexity, equal angles or parallel sides. [Full solutions](../../solutions/angles/04-quadrilateral-and-polygon-angles.md) explain the proof conditions.

1. A convex quadrilateral has interior angles 90°, 85°, 100° and $x^\circ$. Find $x$.
2. Three interior angles of a simple concave quadrilateral are 40°, 55° and 65°. Find the fourth and identify which turn must be counted there.
3. A convex hexagon is divided into a fan from one vertex. How many diagonals are drawn, how many triangles result, and what is its interior-angle sum?
4. Find the interior-angle sum of a simple nine-sided polygon. Does the sum change if it is concave? Identify the accepted supporting fact for the general concave extension.
5. Find the missing interior angle of a convex pentagon with readings 90°, 110°, 115°, 125° and $x^\circ$. Why is the equal-angle formula not the right method?
6. Find the interior and exterior angles of a convex regular twelve-sided polygon.
7. A convex regular polygon has exterior turns of 24° each. Find its side count and one interior angle.
8. A convex regular polygon has interior angles of 144°. Find one exterior turn and the side count.
9. Could every interior angle of a convex regular polygon be exactly 145°? Show the side-count check.
10. A convex quadrilateral has four equal interior angles. Find each. Must it be regular? Give a counterexample if not.
11. A parallelogram ABCD has angle A equal to 73°. Find the remaining angles using parallel-line reasons and an angle-sum check.
12. A convex polygon has one exterior turn of 30°. Does it follow that it has twelve sides? State the missing equal-angle condition, and test the inference using a triangle with interior angles 150°, 10° and 20°.
13. The L-shaped polygon in F05 has six vertices, five 90° interior angles and one 270° interior angle. Verify its interior sum. Why does adding six positive 90° turn magnitudes give the wrong result for the convex exterior-sum theorem?
14. A rhombus is also given to be equiangular. Prove that it is a square using the quadrilateral sum and the nested definitions in F03. Do not assume that every rhombus already has right angles.
15. A simple octagon has been vertex-triangulated with no extra vertices. Determine its numbers of triangles and diagonals using $t=d+1$ and $3t=n+2d$. Verify both counts; do not assume a fan from an arbitrary vertex is internal if the octagon is concave.
16. **Optional challenge — a second convex proof.** Choose a point O strictly inside a convex n-gon and join it to every vertex, making n triangles. Show why the sum of all triangle angles is the polygon's interior sum **plus 360°**. Deduce the polygon formula, and explain why counting n triangles here does not contradict the n − 2 triangles in a boundary-vertex fan.

## 7. Recap and exit check

A convex boundary-vertex fan supplies a direct proof of the interior sum. A concave polygon needs a valid internal triangulation; its general existence has been stated as an accepted supporting fact. Use actual interior angles, including reflex ones. Exterior sums require a consistent turn convention; individual-angle formulas additionally require equal angles.

E1. Find the interior-angle sum of a convex octagon.  
E2. A convex regular polygon has exterior turns of 40°. Find its side count.  
E3. A simple concave quadrilateral has three interior angles totalling 145°. Find the fourth.  
E4. Does having all side lengths equal justify dividing a polygon's interior sum equally among its angles?

[Check the exit answers](../../solutions/angles/04-quadrilateral-and-polygon-angles.md#exit-check). Revisit Sections 1–4 as needed.

[Next: congruence and correspondence](../congruence/01-congruence-and-correspondence.md) · [Topic roadmap](../../CURRICULUM.md)
