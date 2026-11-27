# C02 — Triangle congruence criteria

[Previous: congruence and correspondence](01-congruence-and-correspondence.md) · [Home](../../README.md) · [Theorems](../../reference/theorems.md) · [Solutions](../../solutions/congruence/02-triangle-congruence-criteria.md)

**Place in the book:** Part III, congruence, constructions and geometric proof.  
**Prerequisites:** [C01's correspondence, movements and placement facts](01-congruence-and-correspondence.md#elementary-placement-facts-used-in-congruence-proofs), [triangle angle sums](../angles/03-triangle-angle-theorems.md#2-prove-the-triangle-angle-sum), and [angle addition](../angles/01-angles-at-a-point-and-on-a-line.md#1-the-starting-measurement-rule).\
**You will learn to:** select sufficient triangle data, distinguish included from non-included information, justify the principal criteria, and explain why AAA and general SSA are insufficient.

**CAPS reference:** minimum conditions for congruent triangles are investigated in Grade 9. See the [source notes](../../reference/caps-cross-reference.md#congruence-and-trianglequadrilateral-properties). The proofs and explicit foundation order below are the book's presentation.

## Diagnostic — choose your route

1. Which angle is included between sides AB and AC?
2. Do three equal angle pairs guarantee equal triangle sizes?
3. In a right triangle, which side is the hypotenuse?

**Answers:** angle BAC at A; no; the side opposite the right angle. If these are familiar, review the foundation and supporting lemma, follow the case distinctions in the SSS proof, then attempt Exercises 9–16.

<a id="included-information"></a>
## 1. Correspondence comes before the criterion

> **Definition — included angle or side.** The angle included between two sides is the angle at their common endpoint. The side included between two vertex angles joins those vertices.

Thus AB and AC include angle A, while angles A and B include side AB. The angle opposite side BC is at A; it is not the angle included between AB and BC.

![In triangle ABC, sides AB and AC have given lengths 5 and 7, and their included angle is the 40-degree angle at A.](../../diagrams/congruence/02-included-angle.svg)

*Figure 1. The two highlighted sides meet at A. The given 40° angle is included between them. An angle at B or C would supply different information. Exact supplied data; schematic.*

> **Definition — triangle congruence criterion.** A congruence criterion is a sufficient set of matching data establishing congruence for two existing [non-degenerate triangles](../angles/03-triangle-angle-theorems.md#1-state-the-setting-before-the-theorem).

Every equality must follow one consistent [vertex correspondence](01-congruence-and-correspondence.md#4-the-order-of-the-vertices-is-mathematical-information). A criterion does not assert that arbitrary numerical side or angle choices describe an existing triangle.

<a id="sas-foundation"></a>
## 2. SAS is our accepted congruence foundation

> **Accepted foundation E-C1 — SAS.** If two corresponding side pairs and their included angle pair are equal, the triangles are congruent under that correspondence.

For example, $AB=DE$, $AC=DF$ and $m\angle BAC=m\angle EDF$ establish $\triangle ABC\cong\triangle DEF$. The angle is between the two known sides at A and D.

We use SAS as an accepted starting criterion, together with C01's explicit movement and placement facts. The other criteria below are established from the stated foundations and earlier results. Measuring a promising diagram is not a proof of any of them.

### Worked example 1 — use SAS, then corresponding parts

Suppose AB = DE = 6 cm, AC = DF = 4 cm, and the included angles at A and D are 58°. **SAS** gives ABC ≅ DEF. We may now conclude BC = EF and equality of the other matching angle measures by [corresponding parts](01-congruence-and-correspondence.md#the-corresponding-parts-principle). Their numerical values are not determined by the criterion statement alone without further calculation methods.

<a id="isosceles-supporting-lemma"></a>
## 3. A supporting lemma, needed before SSS

### Lemma L-C02-01 — equal sides of a triangle have equal opposite angles

Suppose AB = AC in triangle ABC. Compare the triangle under the two orders **ABC** and **ACB**:

- AB in the first order equals AC in the second, and AC equals AB.
- The included angle BAC equals CAB: these name the same non-reflex angle at A.
- SAS therefore gives $\triangle ABC\cong\triangle ACB$ under the swapped B/C correspondence.

Corresponding parts give **$m\angle ABC=m\angle ACB$**. The conclusion is the isosceles base-angle result. Identity congruence ABC ≅ ABC alone would not exchange B and C; the equal sides and SAS justify that exchange.

This lemma uses **SAS**, not SSS. [C03 returns to it and proves its converse](03-triangle-and-quadrilateral-proofs.md#2-isosceles-results-and-their-converses). Establishing it now prevents a circular SSS argument.

<a id="sss"></a>
## 4. SSS: three corresponding side pairs

### Theorem T-C02-01 — SSS establishes triangle congruence

**Hypotheses:** $AB=DE$, $BC=EF$, $CA=FD$.  
**Conclusion:** $\triangle ABC\cong\triangle DEF$.

Use [C01's placement facts](01-congruence-and-correspondence.md#elementary-placement-facts-used-in-congruence-proofs) to align DE with AB, matching D to A and E to B. If necessary reflect the second triangle in line AB so its third vertex, now called F, lies on the opposite side of AB from C. The data become **AC = AF, BC = BF**, with AB shared.

![With AB aligned, third vertices C and F lie on opposite sides of AB. Their joining line may cross the base between A and B, outside the segment, or through an endpoint.](../../diagrams/congruence/02-sss-cases.svg)

*Figure 2. Three possible positions of the join CF. Equal-length ticks state AC = AF and BC = BF. The dashed join is auxiliary. The endpoint case shown passes through A; a case through B is handled symmetrically. No numerical scale is supplied.*

Join C to F. Since C and F lie on opposite sides of line AB, CF crosses that line. We will establish equality of the angles ACB and AFB, then apply SAS at C and F.

**Case 1 — CF crosses inside segment AB.** Triangles ACF and BCF are isosceles. By L-C02-01, their base angles at C and F agree pairwise. At each of C and F, the join lies inside the original triangle angle. Add the two matching base-angle pieces to obtain $m\angle ACB=m\angle AFB$.

**Case 2 — the crossing is outside segment AB.** The same two isosceles triangles give equal base-angle pieces. Now A and B lie on the same side of CF, so the original angle at C is the larger base-angle piece minus the smaller. The corresponding angle at F is the difference of the same two readings. Thus the original angles are equal again. Adding pieces here would use the wrong arrangement.

**Case 3 — CF passes through A or B.** If it passes through A, triangle ACF has collapsed and we must not apply the isosceles lemma to it. Triangle BCF is still non-degenerate and isosceles, so its equal base angles are exactly ACB and AFB. If the crossing is B, use the non-degenerate isosceles triangle ACF instead.

In every case, AC = AF, BC = BF and their included angles at C and F are equal. **SAS** gives $\triangle ACB\cong\triangle AFB$, hence the intended matching of ABC with ABF. Undoing the initial placement proves ABC ≅ DEF.

**Dependency check:** the angle lemma came from SAS. The sum/difference step used angle addition, and the final congruence used SAS. We did not assume SSS to prove SSS.

<a id="asa"></a>
## 5. ASA and AAS

### Theorem T-C02-02 — ASA establishes triangle congruence

Suppose two angle pairs and the side included between them match: angles A and B equal angles D and E, and AB = DE.

**Proof by placement:** align DE with AB, matching endpoints, and put the third vertices on the same side of the common line by reflection if needed. The specified angle at A determines one ray on that side, so DF's placed ray coincides with AC's ray. Similarly, the angle at B fixes the other ray, so EF's placed ray coincides with BC's ray. Those two distinct lines meet at one point; both third vertices must be that intersection. The entire triangles coincide, proving congruence.

This proof uses the explicit **ray-placement and intersection facts in C01**, not an assumption that equal angles alone fix a triangle's size. The aligned side fixes the scale.

<a id="aas"></a>
### Theorem T-C02-03 — AAS establishes triangle congruence

Two matching angles determine equality of the third angle by [T-A03-04](../angles/03-triangle-angle-theorems.md#corollary-t-a03-04--two-equal-corresponding-angle-pairs-force-equality-of-the-third-pair). If the known corresponding side was not included between the originally known angles, it is included between two of the now known angle pairs. Apply ASA to those endpoints.

Thus **two corresponding angles and any one corresponding side** suffice. **AAS** is also called **SAA**; this is not the different and generally insufficient SSA arrangement.

### Worked example 2 — identify the side's role

Angles A and D are 46°, angles B and E are 71°, and BC = EF = 8 cm. The known side is not between the two originally known angles A/B, so the direct label is **AAS**. Alternatively, the third angles C/F are each 63°; now BC/EF lies between the equal B/C and E/F angles, so **ASA** applies. Both justify ABC ≅ DEF.

<a id="rhs"></a>
## 6. RHS: a right-angle condition removes a particular SSA ambiguity

> **Definitions — hypotenuse and legs.** In a right triangle, the hypotenuse is the side opposite the right angle. The other two sides are its legs.

### Theorem T-C02-04 — RHS establishes right-triangle congruence

**RHS** means **right angle, hypotenuse, side**. If both triangles are right, their hypotenuses match and one corresponding leg matches, then they are congruent. The name **HL**, hypotenuse–leg, is also used.

![Two right triangles share leg AB and have equal hypotenuses AC and AF. Vertices C, B and F are collinear, with C and F on opposite sides of AB.](../../diagrams/congruence/02-rhs-proof.svg)

*Figure 3. After aligning the given legs AB and DE, the second triangle is placed as ABF on the opposite side. The right angles at B put BC and BF on opposite rays of the perpendicular through B. AC = AF is the given hypotenuse equality; equality of BC and BF has not been assumed. Schematic.*

**Proof:** for right triangles ABC and DEF with right angles at B/E, align the equal legs AB and DE, and choose the opposite-side placement. The right-angle and placement facts make C, B, F collinear, with B between C and F. The equal hypotenuses give AC = AF, so triangle ACF is isosceles. L-C02-01 gives equality of its base angles at C and F. These are the angles ACB and AFB because B lies between C and F.

Triangles ABC and ABF now have equal right angles at B, equal angles at C/F and common side AB. **AAS** proves them congruent. This proof does not use the Pythagorean theorem, which has not yet been established in this book.

### Worked example 3 — distinguish hypotenuse from leg

Right triangles have hypotenuses 13 cm and a corresponding leg 5 cm. **RHS** proves congruence. If instead two corresponding legs are each given equal, the included right angles allow **SAS**. A right-angle marking alone plus one leg would not supply enough matching data.

<a id="insufficient-data"></a>
## 7. Why AAA and general SSA fail

### AAA fixes angles, not size

Triangles with angles 60°, 60°, 60° can have different side lengths. For example, equilateral triangles of side 3 cm and 6 cm have those angle readings: apply L-C02-01 to their equal side pairs and the triangle sum. Their side lengths differ, so they cannot be congruent. **AAA is not a congruence criterion.** [S01 explains the weaker relationship of similarity](../similarity/01-similarity-and-enlargement.md#5-why-aa-is-sufficient-for-triangles).

### SSA can permit two different triangles

![A, C and X lie on one ray; triangles ABC and ABX share AB and angle A, and BC equals BX. Their different angle triples show failure of general SSA.](../../diagrams/congruence/02-ssa-counterexample.svg)

*Figure 4. A, C, X are collinear in that order. The supplied angles are BAX = 30° and BCX = BXC = 40°. Equal ticks on BC/BX are justified below using ASA. These data produce two triangles meeting the same SSA information. Schematic.*

First compare triangles BCX and BXC. Their angles at C and X are both 40°, and CX is the common included side. **ASA** gives BC = BX by corresponding parts. No unproved equal-angle/equal-side converse is needed.

The larger triangle ABX has angles **30°, 110°, 40°**. At C, angle BCA is supplementary to BCX, so it is 140°. Hence the smaller triangle ABC has angles **30°, 10°, 140°**.

The two triangles share **AB**, share the **30° angle at A**, and have **BC = BX**, the side pair opposite that angle. They satisfy the same SSA data but are not congruent: their angle triples differ. The known angle is not included between AB and BC/BX.

**SSA is therefore not a general criterion.** Particular extra conditions, such as the right-angle condition in RHS, can make a special case sufficient. The counterexample does not claim that every SSA data set produces two triangles.

## 8. A reliable proof layout

1. Name the triangles in the proposed correspondence order.
2. List the independently given or established equal parts, including shared sides when used.
3. Check inclusion, right-angle requirements and correspondence.
4. State the valid criterion—or explain why the data do not suffice.
5. Only then use corresponding parts for the desired conclusion.

Historical references for the classical results are [Euclid I.8](https://mathcs.clarku.edu/~djoyce/elements/bookI/propI8.html) and [Euclid I.26](https://mathcs.clarku.edu/~djoyce/elements/bookI/propI26.html). The proofs above use this book's stated movement, angle and congruence foundations.

## 9. Exercises

Unless stated otherwise, ABC and DEF are existing non-degenerate triangles with A ↔ D, B ↔ E, C ↔ F. [Full solutions](../../solutions/congruence/02-triangle-congruence-criteria.md) give the criterion and explain its hypotheses.

1. Which angle is included between (a) AB and AC, (b) AB and BC? Which side is included between angles A and C?
2. AB = DE, AC = DF and angle A = angle D. State the valid criterion and the resulting congruence order.
3. AB = DE = 4 cm, BC = EF = 6 cm and CA = FD = 5 cm. Establish congruence and name the theorem used.
4. Angles A/D are 46°, B/E are 71°, and AB = DE. Which criterion applies directly? Find the third angle pair.
5. Use the same angle data but replace AB = DE with BC = EF. Which criterion applies directly, and how could it be converted to ASA?
6. Both triangles are right at B/E, AC = DF and AB = DE. Identify the hypotenuses and explain why RHS applies.
7. Both are right at B/E, AB = DE and BC = EF. Explain why SAS applies without needing RHS.
8. Is AAA enough for congruence? Give an exact equal-angle, unequal-size example and justify its angle readings using the supporting lemma.
9. In Figure 4, prove BC = BX without using a converse that has not yet been established. Then list the two different triangle angle triples.
10. Explain why the data in Figure 4 are SSA rather than SAS. Which vertex would carry the included angle between AB and BC?
11. Reproduce the supporting isosceles lemma using ABC versus ACB. Why would ABC ≅ ABC alone not give the desired swapped correspondence?
12. In the SSS proof, why does an outside-base crossing require subtraction instead of addition? Which isosceles triangle must not be used when CF passes through A?
13. In the RHS proof, state why C, B and F are collinear, why the angles at C/F agree, and which established criterion finishes the proof.
14. Does SSS by itself prove that any three proposed lengths can be the sides of a triangle? Explain the existing-triangle condition.
15. A claimed SAS proof lists AB = DE, AC = DF and angle B = angle E. Identify the gap. Could it be repaired by silently calling the data AAS?
16. **Optional challenge.** A proposed proof of SSS begins, “Triangles ACF and AFC are congruent by SSS, so their base angles agree,” then uses those equalities to establish SSS. Explain the circularity and replace the first step with a valid earlier result.

## 10. Recap and exit check

SAS is explicitly accepted. A SAS-based isosceles lemma supports SSS; placement gives ASA; the third-angle theorem gives AAS; the isosceles lemma and AAS give RHS. AAA and general SSA fail for different reasons. Every use needs a consistent correspondence and the criterion's actual conditions.

E1. Which angle must accompany AB = DE and AC = DF for SAS?  
E2. Does two-angle data plus a corresponding non-included side suffice? Name the criterion.  
E3. Which side is opposite the right angle in RHS?  
E4. Does the general failure of SSA invalidate RHS?

[Check the exit answers](../../solutions/congruence/02-triangle-congruence-criteria.md#exit-check).

[Next: triangle and quadrilateral proofs](03-triangle-and-quadrilateral-proofs.md) · [Definitions index](../../reference/definitions.md)
