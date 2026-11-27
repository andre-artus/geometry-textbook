# S01 — Similarity and enlargement

[Previous: solid measurement](../measurement/05-cylinders-pyramids-cones-and-spheres.md) · [Home](../../README.md) · [Solutions](../../solutions/similarity/01-similarity-and-enlargement.md)

**Place in the book:** Part V, similarity and proportional geometry.  
**Prerequisites:** [correspondence and rigid motions](../congruence/01-congruence-and-correspondence.md), [triangle congruence criteria](../congruence/02-triangle-congruence-criteria.md), [triangle angle sums](../angles/03-triangle-angle-theorems.md), [parallel-line rules](../angles/02-parallel-lines-and-transversals.md), and [M01's triangle areas](../measurement/01-area-by-rearrangement.md#3-every-triangle-has-area-bh2). The proportion refresher is included below.\
**You will learn to:** keep the direction of a scale factor consistent, define positive dilations, prove their length/angle effects, and justify AA similarity without circular reasoning.

**CAPS reference:** recognition of similar figures, investigation of triangle conditions and formal proportionality/similarity proofs enter at different stages. See the [scoped notes](../../reference/caps-cross-reference.md#similarity-enlargement-and-proportional-division-proofs). The proof order here is the book's own connected route.

## Diagnostic — choose your route

1. A length changes from 4 cm to 6 cm. What is the image/original ratio?
2. Do equal triangle angles force equal side lengths?
3. Do two rectangles automatically have the same shape in the precise sense of similarity?

**Answers:** 6/4 = 3/2; no; no, their aspect ratios may differ. If these are familiar, study the area lemma and dilation proof before trying Exercises 10–18. Those arguments establish facts used throughout the remaining part.

<a id="proportion-bridge"></a>
## 1. Ratios, proportional lengths and a chosen direction

The [ratio refresher in M03](../measurement/03-measuring-circles.md#1-refresher-ratios-and-a-fraction-of-a-whole) compares quantities by division. Convert lengths to the same unit first: **6 cm / 2 m = 6/200 = 3/100**, not 3.

> **Definitions — proportion and proportional corresponding lengths.** A proportion is an equality of ratios. Corresponding positive length lists are proportional when every image/original ratio has the same positive value k. That common dimensionless value is the linear scale factor in the specified direction.

For example, 4, 6, 5 cm matched with 6, 9, 7.5 cm have common factor **k = 3/2**. Reversing the comparison gives **1/k = 2/3**. Mixing one original/image ratio with another image/original ratio does not express one common factor.

For positive denominators, a/b = c/d is equivalent to **ad = bc**: multiply both sides by bd. This is cross multiplication, a consequence of equality rather than a separate geometric rule. For example, x/12 = 2/3 gives **3x = 24**, hence x = 8. Alternatively x = 12 × 2/3. Check by substitution.

The letter k may name a line in an earlier diagram; here it denotes a positive number. Its role is always stated. Equal angles and proportional sides will be necessary consequences of similarity, but their sufficiency must be justified for the figure being considered.

<a id="area-ratio-lemma"></a>
## 2. A supporting parallel-cut lemma, proved before similarity

### Lemma L-S01-01 — an interior parallel cut gives the same fraction on all three sides

In a non-degenerate triangle ABC, let D be strictly between A/B and E strictly between A/C, with **DE ∥ BC**. We prove

$$\frac{AD}{AB}=\frac{AE}{AC}=\frac{DE}{BC}.$$

The word *interior* matters: all pieces and denominators below are positive. The proof uses area, parallels and parallelograms already established, not AA similarity or a later proportionality theorem.

**First prove the two fractions on the rays from A.** Write **[XYZ]** for the area of triangle XYZ. Put Z = [ADE], X = [BDE] and Y = [CDE]. Triangles BDE/CDE share base DE, and their other vertices lie on the parallel line BC. Their perpendicular heights agree, so **X = Y** by M01.

Triangles ADE/ABE have bases AD/AB on one line and the same altitude from E. Also [ABE] = Z + X, because D divides AB. Thus **AD/AB = Z/(Z + X)**. Similarly ADE/ACD share the altitude from D to AC and [ACD] = Z + Y, giving **AE/AC = Z/(Z + Y)**. Since X = Y, the two fractions agree. Call their common value t, with 0 < t < 1.

![Two area comparisons show the common triangle ADE and equal-area triangles BDE and CDE on the shared base DE between parallels.](../../diagrams/similarity/01-area-ratio-lemma.svg)

*Figure 1. Left: ABE is partitioned into areas Z and X. Right: ACD is partitioned into Z and Y. X and Y are equal, but are not disjoint pieces to be added together as a partition of the whole ABC. Schematic.*

**Now prove the third-side fraction.** Through E draw EF parallel to AB, meeting BC at F. The ray entering the bounded triangle cannot meet AB, since it is parallel to AB, and therefore exits through BC; F is between B/C. Quadrilateral DBFE is a parallelogram, so **DE = BF** by T-C03-03.

Apply **only the two-ray fraction equality just proved** to triangle CAB, whose interior points E/F have EF ∥ AB. It gives **CF/CB = CE/CA = 1 − t**. Therefore BF/BC = t. With DE = BF, this gives **DE/BC = t**, completing the lemma.

![An auxiliary parallel EF creates parallelogram DBFE, allowing the third-side fraction DE over BC to be proved from the two-ray result.](../../diagrams/similarity/01-third-side-ratio.svg)

*Figure 2. DE = BF comes from a parallelogram. Applying the already proved two-ray equality in triangle CAB gives CF/CB = CE/CA. No similarity criterion is assumed in this step. Schematic.*

This area-first order echoes a classical approach to proportional division; see [Euclid VI.2](https://mathcs.clarku.edu/~djoyce/elements/bookVI/propVI2.html). Our stated dependencies are the ones used above.

<a id="dilation"></a>
## 3. A positive dilation has a centre and a factor

> **Definition — positive dilation.** A dilation with centre O and factor k > 0 fixes O. For every other point P, its image P′ is the point on ray OP satisfying **OP′ = k × OP**. The prime marks an image point as in C01.

- **k > 1:** distances from O increase; the image is an enlargement.
- **0 < k < 1:** distances from O decrease; the image is a reduction.
- **k = 1:** every point stays fixed.

The word *enlargement* is sometimes used for the whole dilation family, including reductions. This book states k explicitly. We do not use negative factors in this chapter. Factor zero would collapse every point to O and has no inverse, so it is excluded from similarity.

![A triangle and its dilation about O have corresponding points on the same three rays, with factor three-halves.](../../diagrams/similarity/01-dilation.svg)

*Figure 3. The factor is 3/2. Centre-to-point lengths follow the definition. The fact that every side also changes by 3/2 needs the proof below; it is not supplied merely by labelling the rays. Schematic.*

<a id="dilation-properties"></a>
### Theorem T-S01-01 — a positive dilation scales every distance by k and preserves angles

**Distances, first for 0 < k < 1.** For points P/Q with O, P, Q non-collinear, construct through P′ the parallel to PQ meeting OQ at E. L-S01-01 gives **OE/OQ = OP′/OP = k**. The unique point at that positive distance on ray OQ is Q′, so E = Q′. The lemma's third fraction gives **P′Q′ = k × PQ**.

If O/P/Q are collinear, use length addition or subtraction: same-ray distances differ, opposite-ray distances add. Multiplying both by positive k multiplies their difference or sum by k. If one point is O, the conclusion is the dilation definition itself.

For **k > 1**, the inverse placement is a reduction of factor 1/k. The proved reduction result gives PQ = P′Q′/k, hence P′Q′ = kPQ. For k = 1 the result is immediate.

**Angles.** The image segment's supporting line is parallel or coincident with its original. Its direction also agrees: in the non-collinear reduction case, the lemma's auxiliary parallelogram becomes P′PFQ′, with F between P/Q. Opposite-side order makes P′Q′ point the same way as PF, hence as PQ. The inverse argument handles enlargement, and positive multiplication preserves order in the collinear case. Translate an image angle's vertex onto the original vertex. Its two arm rays then coincide with the original arm rays. Translation preserves angle measures by C01's E-R1, so the intended angles agree. In particular all triangle interior angles are preserved.

Thus uniform length scaling and angle preservation have been proved from the area lemma, basic placement, parallels and rigid motions. We did not accept AA similarity in order to obtain them.

<a id="similarity"></a>
## 4. Similarity is a whole-figure relationship

> **Definition — similar figures.** Two plane figures are similar if a finite sequence of rigid motions and positive dilations maps one exactly onto the other. Write **F ∼ G**, read “F is similar to G”.

Each rigid motion contributes length factor 1 and each dilation contributes its factor. Therefore all matched lengths have one common positive factor, the product of those factors, and corresponding angles agree. A reflection is allowed, so handedness need not match. Congruent figures are similar with factor 1; for triangles the converse with factor 1 follows from SSS.

For labelled triangles, **ABC ∼ QRP** means A ↔ Q, B ↔ R, C ↔ P, exactly as vertex order did for congruence. It gives

$$\frac{QR}{AB}=\frac{RP}{BC}=\frac{PQ}{CA}=k.$$

The symbol ∼ is different from **≅**, congruence, and **≈**, approximate equality. A common numerical scale factor does not change when the figures are moved, turned or reflected.

### Worked example 1 — use the direction and the order

Given ABC ∼ QRP with AB = 4 cm, BC = 6 cm, CA = 5 cm and QR = 10 cm, the image/original factor is **10/4 = 5/2**. Thus **RP = 15 cm**, **PQ = 12.5 cm**. Reverse ratios would all be 2/5, not 5/2.

In a separate angle example with that same correspondence, A = 48° and B = 67°. The third angle is 65°, giving **Q = 48°, R = 67°, P = 65°**. These are independent angle data, not additional measurements of the side-length example.

<a id="aa-similarity"></a>
## 5. Why AA is sufficient for triangles

### Theorem T-S01-02 — two corresponding angle equalities establish triangle similarity

Suppose triangles ABC/DEF have equal angles A/D and B/E. Their third angles agree by T-A03-04. Choose **k = DE/AB > 0** and dilate ABC about A by that factor, obtaining AB′C′.

By T-S01-01, **AB′ = DE** and the angles at A/B′ still match D/E. **ASA congruence**, already proved in C02, gives **AB′C′ ≅ DEF**. Thus a dilation followed by rigid motions matches the original ABC to DEF, proving **ABC ∼ DEF**.

![Two triangles with corresponding angles fifty, sixty and seventy degrees have base lengths eight and twelve; scaling the first base by three-halves permits ASA congruence.](../../diagrams/similarity/01-aa-scaling.svg)

*Figure 4. Equal angles do not fix the size. The factor 12/8 = 3/2 first matches a side; ASA then matches the whole scaled triangle. The angle/side data shown are consistent. Schematic.*

AA is also described as AAA, since the third angle follows. It is a **triangle** criterion. It does not say that equal angles alone make every pair of polygons similar.

![Two rectangles have all angles right, but side lengths two by one and three by one give incompatible corresponding scale factors.](../../diagrams/similarity/01-angle-only-polygons.svg)

*Figure 5. The longer-side ratio is 3/2 while the shorter-side ratio is 1. There is no common factor, so these rectangles are not similar despite equal corresponding angles. Supplied lengths in one unit; schematic.*

<a id="similarity-relation"></a>
## 6. Reverse and combine similarities

### Theorem T-S01-03 — similarity is reflexive, symmetric and transitive

Leave a figure fixed for reflexivity. For symmetry, reverse the order of the mapping steps and undo each rigid motion or dilation; a dilation of factor k is undone by the same-centre dilation of factor **1/k**. For transitivity, concatenate the two finite sequences. These are all operations permitted by the definition.

For example, successive scale factors **2** and **3/4** give overall factor **3/2**; the reverse comparison has factor **2/3**. The centres or positions may differ, but the product still gives every corresponding length ratio. No area or volume scale law is being assumed here; those will be established in S04.

### Worked example 2 — drawing scale

A drawing uses **1 : 50**, meaning drawing length : actual length in the same unit. A drawn 6 cm represents **300 cm = 3 m**. The actual-to-drawing map has k = 1/50; drawing-to-actual has k = 50. A unit label is part of the comparison, not an optional decoration.

## 7. Exercises

State the correspondence and the direction of every ratio. [Full solutions](../../solutions/similarity/01-similarity-and-enlargement.md) show the geometric and arithmetic reasons.

1. Simplify the ratio 6 cm / 2 m. Explain why dividing the displayed numbers alone is wrong.
2. Corresponding lengths change from 6 cm to 9 cm. Find the image/original scale factor and the reverse factor.
3. A triangle has sides 4, 6, 5 cm and is dilated by 3/2. Find its image side lengths.
4. Use ABC ∼ QRP with AB = 4, BC = 6, CA = 5 and QR = 10 cm. Find the common factor, RP and PQ.
5. In an independent angle example ABC ∼ QRP has A = 48° and B = 67°. Find Q, R and P, without importing the side data of Exercise 4.
6. Explain why rectangles 2 by 1 and 3 by 1 are not similar under corresponding long/short side matching. Could swapping long and short sides repair the claim?
7. Explain how a 3 cm by 2 cm rectangle can be mapped to a 9 cm by 6 cm rectangle using a dilation and rigid placement. State k.
8. A dilation has centre O, factor 0.4 and OP = 15 cm. Find OP′ and describe the order of O/P′/P.
9. With k = 2.5 and OP = 4 cm, find OP′. If PQ = 6 cm, find P′Q′ and name the theorem needed for this second calculation.
10. In the area lemma let Z = 12 cm² and X = Y = 8 cm². Find AD/AB, AE/AC, DE/BC and AD/DB. Why must X/Y not simply be added with Z as a partition of ABC?
11. Explain why X = Y in the supporting lemma. Identify their common base and the parallel lines supplying equal heights.
12. Reproduce the auxiliary EF step proving DE/BC equals the two-ray fraction. Which result gives DE = BF, and which part of the lemma may already be used?
13. Explain why a proof of the dilation distance result must handle O/P/Q collinear as well as non-collinear.
14. Prove AA by scaling a side and then using ASA. Why would an appeal to AAA congruence fail?
15. Existing triangles ABC/DEF have A/D = 30°, B/E = 60°, AB = 8 cm, DE = 12 cm and BC = 4 cm. Establish similarity, find F and EF, and give the consistent factor.
16. A drawing scale is 1 : 50. What actual length does 6 cm represent? What drawing length represents 4 m?
17. A figure undergoes scale factors 2 and 3/4. Find the overall factor and its inverse. Explain why an inverse dilation requires a positive non-zero factor.
18. **Optional challenge — locate the centre along a ray.** A dilation sends P to P′ with PP′ = 3 cm. For (a) k = 2 and (b) k = 1/2, give the order of O, P and P′ and find OP. Use length addition, not coordinates or an assumed drawing scale.

## 8. Recap and exit check

An area proof gives the parallel-cut ratios before similarity is used. Those ratios establish dilation distance effects; parallel directions establish angle preservation. AA then follows by scaling a side and applying ASA. Correspondence and ratio direction remain essential, and triangle-only criteria must not be extended to arbitrary polygons without proof.

E1. A side grows from 8 cm to 12 cm. Find k in that direction.  
E2. Does k = 1/4 give a reduction or an enlargement?  
E3. Two corresponding angles in each of two triangles agree. Which similarity criterion applies?  
E4. Does equality of all four rectangle angles alone establish similarity?

[Check the exit answers](../../solutions/similarity/01-similarity-and-enlargement.md#exit-check).

[Next: similarity criteria and parallel division](02-similarity-criteria-and-parallel-division.md) · [Definitions index](../../reference/definitions.md)
