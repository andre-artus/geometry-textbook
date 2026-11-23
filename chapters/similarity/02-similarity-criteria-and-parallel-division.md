# S02 — Similarity criteria and parallel division

[Previous: similarity and enlargement](01-similarity-and-enlargement.md) · [Home](../../README.md) · [Theorems](../../reference/theorems.md) · [Solutions](../../solutions/similarity/02-similarity-criteria-and-parallel-division.md)

**Place in the book:** Part V, similarity and proportional geometry.  
**Prerequisites:** [S01's ratios, dilation properties and AA proof](01-similarity-and-enlargement.md), [parallel-line rules and converse tests](../angles/02-parallel-lines-and-transversals.md), [C02's congruence criteria](../congruence/02-triangle-congruence-criteria.md), and [C04's parallel construction](../congruence/04-straightedge-and-compass-constructions.md#perpendicular-constructions).  
**You will learn to:** justify SAS/SSS similarity, use and prove proportional side division and its converse, divide a segment exactly, and audit correspondence in indirect and crossed-triangle problems.

**CAPS reference:** investigated triangle conditions and later formal proportionality/similarity proofs are separately mapped in the [source notes](../../reference/caps-cross-reference.md#similarity-treatment). No single school grade is assigned to this whole proof sequence.

## Diagnostic — choose your route

1. Is AD/DB the same ratio as AD/AB when A–D–B?
2. In SAS similarity, must the equal angle be included between the proportional sides?
3. Does one numerical equality involving four arbitrarily selected segments establish a parallel line?

**Answers:** no, the denominators are a part and the whole; yes; no, the correct side pairing and point order are essential. If these are familiar, read the proofs and domain restrictions, then attempt Exercises 8–20.

<a id="similarity-criteria"></a>
## 1. Scale, then apply an existing congruence criterion

All triangle criteria below concern **existing non-degenerate triangles**, with one consistent correspondence. They do not manufacture existence for impossible side or angle data. Similarity uses proportional sides; congruence uses equal sides.

<a id="sas-similarity"></a>
### Theorem T-S02-01 — SAS similarity

Suppose **DE/AB = DF/AC = k > 0**, and the included angles BAC/EDF agree. Dilate ABC about A by k, giving AB′C′. S01 gives **AB′ = DE, AC′ = DF** and preserves the included angle. **SAS congruence** then gives AB′C′ ≅ DEF. Therefore **ABC ∼ DEF** by the similarity definition.

![Right triangles with perpendicular sides six/eight and nine/twelve illustrate two proportional side pairs and their equal included angles.](../../diagrams/similarity/02-sas-criterion.svg)

*Figure 1. The factor is 3/2 and the included angles are both 90°. The third side need not be known before using SAS similarity. The right-angle version is an example, not a restriction of the general criterion. Schematic.*

<a id="sss-similarity"></a>
### Theorem T-S02-02 — SSS similarity

Suppose all three corresponding side ratios agree:

$$\frac{DE}{AB}=\frac{EF}{BC}=\frac{FD}{CA}=k>0.$$

Dilate ABC by k. All three side lengths of its image now equal those of DEF, so **SSS congruence** makes that image congruent to DEF. Hence **ABC ∼ DEF**. Angle equality is a conclusion, not an extra premise that SSS similarity needs.

<a id="right-triangle-similarity"></a>
### Theorem T-S02-03 — proportional hypotenuse and leg suffice for right triangles

Suppose both triangles are right and the corresponding hypotenuse/leg pairs have a common positive ratio k. Dilate the first by k. The right angles remain right and the required lengths now agree; **RHS congruence** finishes the match. This is a right-triangle similarity test. It does not make general non-included SSA data sufficient.

### Worked example 1 — read the criterion's actual information

Side lists **4, 5, 6** and **6, 7.5, 9**, matched in that order, have common factor **3/2**. Existing triangles with those data are similar by SSS. Replacing 7.5 with 8 makes the middle ratio 8/5 rather than 3/2, so the proposed correspondence is not a similarity.

For SAS, the angle must lie between the two proportional sides. C02's [SSA counterexample](../congruence/02-triangle-congruence-criteria.md#insufficient-data) has two equal side pairs and one equal non-included angle, yet angle triples 30°, 10°, 140° and 30°, 110°, 40°. These triangles are not similar either. Calling that data “proportional” does not remove the same ambiguity.

These criteria are specific to triangles. A square of side 4 and a rhombus of side 6 with angles 60°/120° have all corresponding side ratios 3/2, but their angles disagree, so the quadrilaterals are not similar. A polygonal extension needs its own hypotheses and proof.

<a id="parallel-side-division"></a>
## 2. Parallel cuts: whole-side and divided-side ratios

### Theorem T-S02-04 — an interior parallel cut divides two sides proportionally

Let **A–D–B** and **A–E–C**, with D/E strictly interior, and **DE ∥ BC**. Corresponding angles at D/B and E/C agree by A02; AA gives **ABC ∼ ADE**, under A ↔ A, B ↔ D, C ↔ E. Therefore

$$\frac{AD}{AB}=\frac{AE}{AC}=\frac{DE}{BC}=t,\qquad0<t<1.$$

Since DB = AB − AD = (1 − t)AB and EC = (1 − t)AC, division gives

$$\frac{AD}{DB}=\frac{AE}{EC}=\frac{t}{1-t}.$$

This restates and extends S01's area-first lemma using the now justified similarity route. **S01 did not depend on this AA proof:** its earlier area argument supplied the foundation for AA in the first place.

![A parallel cut has AD eight, AB twelve, AC eighteen and BC fifteen, giving AE twelve and DE ten under the common fraction two-thirds.](../../diagrams/similarity/02-parallel-division.svg)

*Figure 2. The small/whole fraction is 2/3, while the first-part/remainder ratio is 2. Those ratios have different denominators. All stated lengths use the same unit; schematic.*

### Worked example 2 — use the whole side, not the remainder

Let AB = 12 cm, AD = 8 cm, AC = 18 cm and BC = 15 cm. The inner/outer fraction is **t = 8/12 = 2/3**, so **AE = 12 cm**, **DE = 10 cm**. The remainder lengths are **DB = 4 cm** and **EC = 6 cm**, giving AD/DB = AE/EC = 2. Writing AE/EC = 2/3 would mix the whole-side and divided-side comparisons.

<a id="parallel-division-converse"></a>
## 3. The converse needs the matching ratio

### Theorem T-S02-05 — proportional interior side division forces a parallel

For the same strict point orders A–D–B and A–E–C, suppose **AD/DB = AE/EC = q > 0**. Whole-side fractions are then

$$\frac{AD}{AB}=\frac{q}{1+q}=\frac{AE}{AC}.$$

For example AD = qDB and AB = (q + 1)DB, explaining the conversion. The common included angle at A and these two proportional pairs give **SAS similarity: ABC ∼ ADE**. Corresponding angles ABC/ADE agree. Their rays and point order make them a corresponding pair at the AB transversal, so [A02's converse test](../angles/02-parallel-lines-and-transversals.md#parallel-tests) proves **DE ∥ BC**.

Equivalently, equal whole-side fractions AD/AB = AE/AC suffice directly. A mixed equality such as **AD/AB = AE/EC** is not the stated hypothesis.

### Worked example 3 — expose a mispaired proportion

Let AB = 10, AD = 4, AC = 14 and AE = 4 in an existing triangle. Then **AD/AB = 4/10 = AE/EC**, since EC = 10. Nevertheless AD/AB = 2/5 differs from AE/AC = 2/7. If DE were parallel to BC, the forward theorem would force those whole-side fractions equal. Thus **DE is not parallel to BC**. A numerical match of the wrong segments does not meet the converse.

<a id="parallel-intercepts"></a>
## 4. Three parallels across a ray fan

### Theorem T-S02-06 — corresponding intervals between the parallels are proportional

Take two rays on different lines through O. Three parallel lines cut them in orders **O–A₁–A₂–A₃** and **O–B₁–B₂–B₃**. Then

$$\frac{A_1A_2}{A_2A_3}=\frac{B_1B_2}{B_2B_3}.$$

By AA, each triangle OAᵢBᵢ is similar to OA₃B₃. The subscript i selects 1, 2 or 3. Rearranging its corresponding side proportions gives **OBᵢ = q × OAᵢ**, with the same positive number **q = OB₃/OA₃** for each i. Subtract the ordered ray lengths to get **B₁B₂ = q × A₁A₂** and **B₂B₃ = q × A₂A₃**. Dividing cancels q and proves the claim.

![Three parallel lines cut two rays from O; intervals four and six on one ray correspond to ten and fifteen on the other.](../../diagrams/similarity/02-three-parallels.svg)

*Figure 3. Here 4/6 = 10/15. The complete ray order and parallel conditions are supplied. The theorem is stated for this ray-fan configuration; no unmentioned extension or directed-length convention is being used. Schematic.*

The number q compares distances on the two rays within the fan; the similarity factor from one entire fan triangle to another is a different comparison. Write the actual side pairs before assigning a number a role.

<a id="equal-division"></a>
## 5. Construct equal or prescribed-ratio divisions

### Theorem T-S02-07 — parallel construction divides a segment into n equal parts

For distinct A/B and an integer n ≥ 2:

1. Draw an auxiliary ray from A not on line AB.
2. With one retained positive compass opening, mark equally spaced P₁, P₂, …, Pₙ on that ray.
3. Join Pₙ to B.
4. Through each Pᵢ for i < n construct the parallel to PₙB using C04. Let it meet AB at Xᵢ.

The interior parallel-cut theorem in triangle APₙB gives **AXᵢ/AB = APᵢ/APₙ = i/n**. Set X₀ = A and Xₙ = B for the endpoints. Consecutive differences give **Xᵢ₋₁Xᵢ = AB/n** for every part. Thus the procedure's correctness follows from the proved ratios, not from measuring whether the small pieces look equal.

![Five equal compass steps on an auxiliary ray and constructed parallels divide a twelve-centimetre segment into five equal parts.](../../diagrams/similarity/02-equal-division.svg)

*Figure 4. Each part of AB is 12/5 = 2.4 cm. The arbitrary auxiliary step need not fit the target segment an integer number of times. Dashed parallels are constructed, not assumed from appearance. Schematic.*

To divide AB in a positive whole-number ratio **m : n**, take m + n equal auxiliary steps and select the point Xₘ. Its first/remainder ratio is m/n. For example, a **15 cm** segment divided **3 : 2** gives **9 cm and 6 cm**. Here the ratio parts total 5, not 3 or 2 separately.

For a ratio given by two **supplied positive segment lengths** a and b, there is a shorter construction: mark A–P–Q on an auxiliary ray with AP = a and PQ = b. Join QB and draw its parallel through P to meet AB at X. The divided-side result gives **AX/XB = AP/PQ = a/b**. Thus the inputs need not first be expressed as a common whole-number count; the available segment lengths can be transferred directly with the compass.

<a id="similarity-applications"></a>
## 6. Indirect lengths and crossed triangles

### Worked example 4 — shadows with stated geometric conditions

On the same horizontal ground, a vertical 1.5 m rod has a 2 m shadow while a vertical tree has a 12 m shadow. Treat the sunlight rays as parallel. The two section triangles have a right angle and the same sunlight/ground angle, so they are similar by **AA**. Thus **tree height / 1.5 = 12/2 = 6**, giving **9 m**.

Vertical objects, horizontal ground and common parallel illumination justify the angle matching. Matching two arbitrary shadow-like lengths without those conditions would not establish the required similarity.

### Worked example 5 — correspondence in a crossed configuration

Let A–O–D and B–O–C, with AB ∥ DC. Vertical equality gives the two angles at O; alternate angles give the A/D pair, so **OAB ∼ ODC**. The match is O ↔ O, A ↔ D, B ↔ C, even though the drawing crosses.

If OA = 4 cm, OD = 6 cm, OB = 5 cm and AB = 8 cm, the first-to-second factor is **6/4 = 3/2**. Hence **OC = 7.5 cm** and **DC = 12 cm**.

![Crossed triangles OAB and ODC have parallel bases and matched opposite rays through O, giving the correspondence O with O, A with D and B with C.](../../diagrams/similarity/02-crossed-triangles.svg)

*Figure 5. The order OAB ∼ ODC is essential. Writing OAB ∼ OCD instead would swap the matched A/D and B/C roles. The length data are consistent; schematic.*

## 7. Exercises

State the criterion, point order and actual side pairs used. [Full solutions](../../solutions/similarity/02-similarity-criteria-and-parallel-division.md) distinguish whole sides, remainders and scale direction.

1. Two existing triangles have AB = 6 cm, AC = 8 cm, DE = 9 cm, DF = 12 cm and equal included right angles A/D. Prove ABC ∼ DEF and state k.
2. Use SSS similarity for matched sides AB = 4, BC = 5, CA = 6 and DE = 6, EF = 7.5, FD = 9 in one unit.
3. Replace EF = 7.5 by EF = 8 in Exercise 2. Why does the stated correspondence fail?
4. Explain why proportional AB/DE and AC/DF together with equal angles B/E do not automatically establish SAS similarity. Use C02's SSA example to disprove a general SSA similarity rule.
5. Two right triangles have hypotenuses 10 cm and 15 cm and corresponding legs 6 cm and 9 cm. Establish similarity, and find the second triangle's other leg if the first other leg is 8 cm.
6. In triangle ABC, D/E are interior points on AB/AC and DE ∥ BC. Given AB = 12 cm, AD = 8 cm, AC = 18 cm and BC = 15 cm, find AE, DE, DB and EC.
7. In the same interior parallel configuration, AD : DB = 2 : 3 and AC = 25 cm. Find AE and EC. If AB = 20 cm, also find AD and DB.
8. For AB = 10, AD = 4, AC = 14 and AE = 4, check AD/AB = AE/EC. Then prove DE cannot be parallel to BC.
9. Let A–D–B and A–E–C, with AD = 3, DB = 6, AE = 4 and EC = 8. Prove DE ∥ BC and give the inner/whole fraction.
10. Three parallels cut two rays as in Figure 3. If A₁A₂ = 4, A₂A₃ = 6 and B₁B₂ = 10, find B₂B₃. State the configuration assumptions.
11. Construct a 12 cm segment divided into five equal parts by the auxiliary-ray method. Find each part and AX₃.
12. Construct a 15 cm segment divided 3 : 2. Which auxiliary point is selected, and what are the two resulting lengths?
13. Use the stated rod/tree shadow model to find the tree height. Identify the two equal angle pairs rather than citing “same shape” from appearance.
14. Use the crossed configuration OAB ∼ ODC with OA = 4 cm, OD = 6 cm, OB = 5 cm and AB = 8 cm. Find OC and DC, tracing the correspondence.
15. A square has side 4 cm. A rhombus has side 6 cm and angles 60°/120°. Are proportional side lists sufficient to prove these quadrilaterals similar? Explain the triangle-only scope of SSS similarity.
16. Reproduce the SAS similarity proof by dilation and SAS congruence. Which angle has to be preserved and matched?
17. Reproduce the SSS similarity proof. At which stage may you infer corresponding angle equalities?
18. Prove the interior parallel-division converse from divided-side ratios using algebra, SAS similarity and a justified parallel-line converse. Explain why the given point orders matter.
19. A triangle has AB = 4 cm, AC = 6 cm and BC = 5 cm. It is dilated about A to AD = 10 cm and AE = 15 cm. Find DE. If using the interior-cut theorem, identify the outer triangle and the inner points correctly.
20. **Optional challenge.** Prove the auxiliary-ray construction for arbitrary integer n ≥ 2. Explain why all Xᵢ lie inside AB for 1 ≤ i < n, and why equal increments follow from the whole-side fractions i/n. Do not assume that a ruler has already marked the intended target pieces.

## 8. Recap and exit check

SAS/SSS similarity follow by scaling before applying the proved congruence criteria. Parallel cuts give both whole-side fractions and divided-side ratios; the converse needs consistent pairs and point order. Parallel intervals and exact segment division follow from those results. Crossed or indirect configurations still require explicit angle reasons and correspondence.

E1. Matched triangle side lists are 3, 4, 5 and 6, 8, 10. Name the criterion and factor.  
E2. An interior parallel cut has AD/AB = 2/5 and AC = 15 cm. Find AE.  
E3. If AD : DB = AE : EC = 1 : 2 with the stated interior point orders, what follows about DE and BC?  
E4. What lengths result from dividing a 20 cm segment in ratio 3 : 2?

[Check the exit answers](../../solutions/similarity/02-similarity-criteria-and-parallel-division.md#exit-check).

**Next planned batch:** S03–S04, midpoints, medians, right-triangle relationships and length/area/volume scale laws. These chapters have not yet been written. See the [roadmap](../../CURRICULUM.md).
