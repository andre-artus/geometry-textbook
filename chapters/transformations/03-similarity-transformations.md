# X03 — Similarity transformations

[Previous: composing transformations](02-composing-transformations.md) · [Home](../../README.md) · [Theorems](../../reference/theorems.md) · [Solutions](../../solutions/transformations/03-similarity-transformations.md)

**Place in the book:** Part VI, transformations and symmetry.  
**Prerequisites:** [S01's positive dilation and similarity proofs](../similarity/01-similarity-and-enlargement.md), [S03's midpoint theorem](../similarity/03-midpoints-medians-and-right-triangles.md#1-a-line-joining-two-midpoints), [S04's measure factors](../similarity/04-length-area-and-volume-scale.md), and [X01–X02's point rules, inverses and composition](02-composing-transformations.md).\
**You will learn to:** compose similarities, distinguish an overall factor from a dilation centre, move a centre when changing order, and verify a proposed whole-figure match.

**CAPS reference:** recognition, investigated criteria and proportional enlargement effects have separate [source notes](../../reference/caps-cross-reference.md#similarity-enlargement-and-proportional-division-proofs). The particular composition, centre-change and determination proofs below have no verified first-introduction grade assigned.

## Diagnostic — choose your route

1. Do two operations with length factors 2 and 1/2 necessarily undo each other?
2. Does a positive dilation send an off-centre point to the opposite ray?
3. If a similarity has length factor 3, what are its area factor and inverse length factor?

**Answers:** no, their centres and other operations matter; no; 9 and 1/3. If familiar, study the composition and centre proofs, then attempt Exercises 6–20.

<a id="similarity-transformation"></a>
## 1. A whole-plane rule, not just a similar-looking outline

> **Definition — similarity transformation.** A finite composition of the rigid motions and positive dilations already defined in S01 is a similarity transformation. It maps the whole plane bijectively, preserves angle sizes and multiplies every point-to-point distance by one positive length factor k.

The last properties follow from [S01](../similarity/01-similarity-and-enlargement.md#theorem-t-s01-01--a-positive-dilation-scales-every-distance-by-k-and-preserves-angles); they are not new axioms. Two figures are **[similar](../similarity/01-similarity-and-enlargement.md#4-similarity-is-a-whole-figure-relationship)** when one such rule maps one exactly onto the other, with the declared correspondence. A similarity can reverse handedness if its sequence contains a reflection.

For P′ = f(P), Q′ = f(Q), write **P′Q′ = kPQ**. Any distinct P and Q determine k from their distance ratio. That same k must work for every other pair. It is a length factor: areas have factor k², and corresponding similar elementary solids have volume factor k³ by S04.

### Worked example 1 — one rectangle, three measures

A 4 cm by 3 cm rectangle is mapped to a 10 cm by 7.5 cm rectangle with the corresponding sides matched. The length factor is **5/2**. Perimeter changes from 14 cm to **35 cm**, and area from 12 cm² to **75 cm²**. Turning or reflecting the enlarged rectangle does not alter those factors.

<a id="positive-dilation-review"></a>
## 2. What is special about a pure positive dilation?

Write **D(O, k)**, or $D_{O,k}$, for the positive dilation with centre O and k > 0. It fixes O; every other P goes to the point on **the same ray OP** with OP′ = kOP. For 0 < k < 1, P′ lies inside OP; for k > 1, it lies beyond P; for k = 1 the whole rule is I.

![A positive dilation about O with factor two sends three vertices along their original centre rays to an enlarged triangle.](../../diagrams/transformations/03-positive-dilation.svg)

*Figure 1. The factor compares image/original lengths. The ray condition distinguishes this particular rule from a general similarity. Schematic.*

For k ≠ 1, **O is the only fixed point of this dilation**: any other fixed P would require OP = kOP with OP > 0, a contradiction. A line through O maps to itself as a set. A line off O maps to a parallel line; the identity case can instead leave it coincident. These line properties concern a pure dilation, not every possible composition.

A point sent to the opposite ray can still arise from a similarity: apply a positive dilation, then a half-turn about O. The book keeps k positive. For example, 4 cm to the right of O can become 8 cm to the left by **D(O, 2) followed by a half-turn**; this is not the same point rule as D(O, 2) alone.

<a id="similarity-factors-inverses"></a>
## 3. Products, inverses and factor 1

### Theorem T-X03-01 — composition and inverse factors

If f has factor a > 0 and g has factor b > 0, then **g ∘ f has factor ba**: a distance L becomes aL and then baL. Angles remain preserved, and the inverse sequence is permitted. Reversing the sequence and inverting its steps gives factor **1/(ba)**, by [X02's inverse-order argument](02-composing-transformations.md#2-undoing-a-sequence). The factors multiply in either order, although the full point rules need not commute.

Parentheses may regroup a sequence without reordering it: h ∘ (g ∘ f) and (h ∘ g) ∘ f both send P to h(g(f(P))). This is the associative property of composition, and allows the adjacent inverse steps below to cancel.

For dilations about **one common O**, the rule itself simplifies:

$$D_{O,b}\circ D_{O,a}=D_{O,ba}.$$

Both steps keep each point on its original centre ray and multiply its radius. Thus D(O, 2) and D(O, 1/2) undo each other when their centres agree.

### Worked example 2 — combine measurement factors

A similarity of factor 2 followed by one of factor 3/4 has overall length factor **3/2**, area factor **9/4**, and, for corresponding similar solids, volume factor **27/8**. Its inverse has length factor **2/3**. These calculations alone do not locate any fixed point or describe the image's position.

### Theorem T-X03-02 — separating scale from an isometry

Let f have factor k, and choose **any** point O. Define H = f ∘ D(O, 1/k). H is bijective and its distance factor is k(1/k) = 1, so H is an **[isometry](01-isometries.md#isometry)**. Hence

$$f=H\circ D_{O,k}.$$

Indeed, the adjacent dilations D(O, 1/k) and D(O, k) cancel. Thus a similarity can be written as a dilation followed by an isometry. This does not classify H into a particular elementary motion, nor does the arbitrarily chosen O have to be a fixed point of f. In particular, **factor 1 means isometry**, and need not mean identity.

![A triangle is first doubled about O and then rotated ninety degrees counterclockwise about O; its final centre rays differ from its original rays.](../../diagrams/transformations/03-rotation-dilation.svg)

*Figure 2. The final rule has factor 2 and fixes O, but is not a pure positive dilation: the rays also turn. Intermediate and final vertices have different subscripts. Schematic.*

<a id="reciprocal-centres"></a>
## 4. Reciprocal factors at different centres

### Theorem T-X03-03 — a dilation pair giving a translation

Let O ≠ Q. Apply D(O, 2), then D(Q, 1/2). If P₁ is the intermediate point and P₂ the final point, then **P is the midpoint of OP₁**, while **P₂ is the midpoint of QP₁**. In the non-collinear case, the midpoint theorem in triangle OP₁Q gives PP₂ ∥ OQ and PP₂ = OQ/2, directed from O toward Q.

For points on line OQ, put O at signed ruler position zero and Q at d > 0. A point of position s first goes to 2s, then to the midpoint position (d + 2s)/2 = s + d/2. This also gives the same directed displacement, including points at O or Q. The whole composition is therefore a **translation by half of OQ from O toward Q**.

![The original and final points are midpoints of two sides of a triangle with base OQ, so their joining segment is half of OQ.](../../diagrams/transformations/03-reciprocal-centres.svg)

*Figure 3. For OQ = 6 units, the net translation is 3 units. The overall factor is 1, but no point is fixed. Schematic.*

This is a counterexample to “reciprocal factors always cancel the transformation”. The inverse of D(O, 2) is specifically **D(O, 1/2)**, with the same centre.

<a id="moving-the-centre"></a>
## 5. Changing order moves the centre

### Theorem T-X03-04 — centre change under an isometry

For an elementary rigid motion or its finite composition F,

$$F\circ D_{O,k}=D_{F(O),k}\circ F.$$

For P = O, both sides give F(O). For P ≠ O, let P₁ = D(O, k)(P). F maps ray OP onto ray F(O)F(P), by [X01](01-isometries.md#6-what-an-isometry-carries-with-it), and preserves distances. Thus F(P₁) lies on that ray with distance k × F(O)F(P) from F(O). Ray-distance uniqueness makes it exactly the right-hand dilation image. The identity holds at every point.

In words: to perform F first instead, move the dilation centre **with F**. If F fixes O, the two original rules commute. This applies to a rotation about O or a reflection in a line through O. If k ≠ 1 and F moves O, they do not commute: evaluate both orders at O and use the dilation's unique fixed point.

### Worked example 3 — a translation changes the order result

Let D = D(O, 2), T translate 3 units right, and P start 4 units right of O. **T ∘ D** sends P to 8 then **11 units right of O**. **D ∘ T** sends it to 7 then **14 units right of O**. Both factors are 2. To recover the first rule while doing T first, dilate about **T(O)**, not O.

![A one-dimensional ruler compares a doubling followed by a three-unit translation with the reverse order, giving final positions eleven and fourteen.](../../diagrams/transformations/03-order-and-centre.svg)

*Figure 4. Signed ruler positions are measured from the same O. Equal overall length factors do not specify equal rules. Schematic.*

<a id="similarity-verification"></a>
## 6. Find a candidate, then verify the correspondence

For a proposed pure positive dilation with A ≠ A′ and B ≠ B′, its centre must lie on the **lines AA′ and BB′**. These are joining lines, not their perpendicular bisectors. If the lines meet at O, check that O is not one of those non-fixed endpoints, that corresponding points are on the same centre rays, and that **OA′/OA = OB′/OB = k > 0**. Then check every other supplied pair. Parallel distinct joining lines rule out such a non-trivial pure dilation; coincident joining lines do not locate a centre by intersection alone.

![Two joining lines meet at O and both image points lie on their original centre rays with the common ratio three.](../../diagrams/transformations/03-centre-candidates.svg)

*Figure 5. Here OA = 3, OB = 4 and AB = 5 units. The factor-3 image has OA′ = 9, OB′ = 12 and A′B′ = 15. These data form a consistent right triangle. Schematic.*

For a general triangle match, establish **[AA, SAS or SSS similarity](../similarity/02-similarity-criteria-and-parallel-division.md#1-scale-then-apply-an-existing-congruence-criterion)** with a consistent correspondence. Scale about one vertex to match a side, then use the existing congruence criterion to justify an isometric fit. Equal polygon angle lists alone remain insufficient, as [S01's two rectangles](../similarity/01-similarity-and-enlargement.md#5-why-aa-is-sufficient-for-triangles) demonstrate.

### Theorem T-X03-05 — fixed points and three-point agreement

**A similarity of factor k ≠ 1 has at most one fixed point.** Two distinct fixed points P, Q would give PQ = kPQ with PQ > 0, forcing k = 1. This argument is a uniqueness restriction, not an existence proof for every rule.

**Two known similarities agreeing on three non-collinear points agree everywhere.** Their common images A′ and B′ first force the same factor: A′B′/AB is the factor for each. For any X their candidate images U, V are then equally far from each of the common anchors A′, B′, C′. If U ≠ V, C05's perpendicular-bisector locus would put all three anchors on one line. Similarities preserve non-collinearity, by scaling and X01, so this is impossible. The argument extends [X02's three-point theorem](02-composing-transformations.md#8-when-three-point-pairs-determine-the-whole-isometry); it still compares rules **already known to be similarities**.

## 7. Exercises

State the whole rule, not just its factor. [Full solutions](../../solutions/transformations/03-similarity-transformations.md) check centres, ray directions and correspondence.

1. A 4 cm by 3 cm rectangle maps to a corresponding 10 cm by 7.5 cm rectangle. Find the length factor, image perimeter and image area.
2. Successive similarities have factors 2 and 3/4. Find the overall length, area and corresponding-solid volume factors.
3. Find the inverse length factor in Exercise 2. State how to invert the sequence itself.
4. Under D(O, 0.4), OP = 10 cm. Find OP′ and describe where P′ lies. What is the image of O?
5. Compose D(O, 1/2) followed by D(O, 2). Prove that the whole rule is I.
6. OQ = 6 cm. Describe D(Q, 1/2) ∘ D(O, 2) and prove it using midpoint geometry, including the collinear case.
7. In Figure 5, find the common factor and A′B′. Find the original and image areas of triangles OAB and OA′B′.
8. P starts 4 cm right of O and ends 8 cm left of O. Does D(O, 2) describe this? Give a similarity sequence that does.
9. D doubles about O, T translates 3 units right, and P starts 4 units right of O. Calculate both composition images and identify the correct new centre when T is done first.
10. A point starts 4 cm right of O. Compare a factor-2 dilation and a 90° CCW rotation, both about O, in both orders.
11. When does the centre-change theorem show that reflection in ℓ commutes with D(O, k)? Explain the k = 1 exception if O is off ℓ.
12. Explain why intersecting joining lines alone are not sufficient to verify a positive dilation. List the remaining checks.
13. Prove that a similarity of factor 3 cannot have two distinct fixed points. Does this alone locate a fixed point?
14. Does a similarity of factor 1 have to fix every point? Use Exercise 6 as a counterexample.
15. A similarity f has factor 3. For any chosen O, show that H = f ∘ D(O, 1/3) is an isometry and that f = H ∘ D(O, 3).
16. Two known similarities agree at distinct A and B. Prove their factors agree. What additional point agreement allows T-X03-05 to conclude equality everywhere?
17. Identity and reflection in ℓ agree on three distinct points of ℓ. Which hypothesis of the similarity determination theorem fails?
18. Two rectangles have sides 2 by 1 and 3 by 1 in one unit. Their corresponding angles are all right. Explain why no similarity transformation matches them.
19. Existing triangles have corresponding side lists 3, 4, 5 and 6, 8, 10 cm. Establish similarity, its factor, area ratio and whether a reflection is prohibited by the side data.
20. **Optional challenge.** Prove the centre-change identity at every point, explicitly including P = O. Deduce both the commuting case F(O) = O and the non-commuting case F(O) ≠ O with k ≠ 1.

## 8. Recap and exit check

Similarities have one common positive length factor, but that number does not specify a point rule. Same-centre dilations multiply; reciprocal factors at different centres can yield a translation. Changing the order with an isometry moves the centre with that isometry. Candidate centres and three-point tests need their full hypotheses.

E1. Two similarities have factors 3 and 1/2. Find the overall and inverse length factors.  
E2. What is fixed by D(O, 2)?  
E3. If F fixes O, compare F ∘ D(O, k) with D(O, k) ∘ F.  
E4. Does equal scale factor alone make two similarity rules equal?

[Exit answers](../../solutions/transformations/03-similarity-transformations.md#exit-check) · [Next: symmetry, patterns and tessellations](04-symmetry-patterns-and-tessellations.md)
