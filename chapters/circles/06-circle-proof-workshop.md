# O06 — Circle proof workshop

[Previous: products and power](05-products-and-power-of-a-point.md) · [Home](../../README.md) · [Theorems](../../reference/theorems.md) · [Solutions](../../solutions/circles/06-circle-proof-workshop.md)

**Place in the book:** Part VIII, circle geometry; a consolidation workshop.  
**Prerequisites:** [O01–O05's proved circle results](05-products-and-power-of-a-point.md), [C05's existence, uniqueness and loci](../congruence/05-why-constructions-work-and-loci.md), [S03's right-triangle altitude results](../similarity/03-midpoints-medians-and-right-triangles.md), and [A02's parallel-line converse tests](../angles/02-parallel-lines-and-transversals.md#5-prove-parallelism-using-converses).\
**You will learn to:** plan a multi-step proof, establish an auxiliary circle, combine products with perpendicularity and similarity, and audit hypotheses before accepting a numerical answer.

**CAPS reference:** reasoned circle problems and later similarity proofs have separately verified treatments. The workshop's power applications, contact-chord formula and tangential-quadrilateral extension have no separately assigned first-introduction grade. See the [scope notes](../../reference/caps-cross-reference.md#circle-products-and-the-proof-workshop).

Suggested sessions: Section 1 and Worked proofs 1–2; Worked proofs 3–4; then Worked proofs 5–6 and mixed exercises. Try each proof before reading it. The point is to choose and connect results, rather than memorise one long diagram.

## Diagnostic — choose your route

1. What does a pair of opposite right angles establish in a convex quadrilateral?
2. For external P–A–B, which two lengths enter the secant product?
3. Does an angle theorem about a known circle automatically prove that an unknown fourth point is on it?

**Answers:** cyclicity; PA and the whole far distance PB; no, that needs a proved converse. If secure, draw your own diagrams and attempt Exercises 7–22 after reviewing the worked proof plans.

<a id="proof-dependency-map"></a>
## 1. Turn a goal into a justified route

> **Definition — proof dependency map.** A proof dependency map records which given facts and previously established results support each step. An arrow means “these facts justify this next conclusion”, not “the picture suggests it”. Each step must retain the hypotheses of the theorem being used.

Begin by listing **given**, **to prove**, and **available tools**. Work backwards from the goal to identify a useful intermediate fact, then write the final proof forwards from established premises. Backwards planning does not make the desired conclusion available as a premise.

For a product goal, look for similar triangles or two secants from one point. For an angle goal, identify the chord endpoints and the vertex sides. For an unknown circle, look for opposite supplementary angles, same-side equal viewing angles, an inside product converse, or a pair of right angles.

![A proof map starts with perpendicular altitudes, establishes a diameter circle, checks external secant orders, then derives a product equality.](../../diagrams/circles/06-proof-plan.svg)

*Figure 1. This is the route in Worked proof 3. The right angles establish the circle before any secant product is used. All placements are included in the plan.*

<a id="contact-chord"></a>
## 2. Worked proof 1 — locate the chord joining two contacts

Let PA and PB be tangents from external P to a circle of centre O and radius r. Let M be the midpoint of chord AB. We will find OM in terms of OP and r.

### Theorem T-O06-01 — contact-chord location

**Line OP is the perpendicular bisector of AB, M lies strictly between O and P, and OM × OP = r².**

**Proof:** OA = OB are radii and PA = PB are equal tangent lengths. Thus O and P both lie on AB's perpendicular bisector by C05. They are distinct, so line OP is exactly that bisector. Its intersection M with AB is the midpoint, and AM ⟂ OP.

Triangle OAP is right at A. The altitude from its right-angle vertex meets the hypotenuse OP strictly inside it, as proved in [S03](../similarity/03-midpoints-medians-and-right-triangles.md#4-the-altitude-to-a-right-triangles-hypotenuse). Therefore O–M–P. Right triangles **OMA and OAP** share their angle at O, so AA gives O ↔ O, M ↔ A, A ↔ P. Corresponding ratios yield

$$\frac{OM}{OA}=\frac{OA}{OP},\qquad OM\cdot OP=OA^2=r^2.$$

Consequently

$$OM=\frac{r^2}{OP},\qquad AB=2\sqrt{r^2-\frac{r^4}{OP^2}}.$$

The second formula follows from the right triangle OMA and AB = 2AM. Since OP > r > 0, we have **0 < OM < r**: the contact chord is never a diameter for a finite external P. This is a derived result about two contacts, not a new meaning of tangent length.

![OP bisects the chord of contacts at M; similar right triangles give OM times OP equal to the radius squared.](../../diagrams/circles/06-contact-chord.svg)

*Figure 2. For r = 5 and OP = 13, OM = 25/13 and AB = 120/13. Tangent segments PA and PB are each 12. One common length unit; schematic.*

**Numerical application:** r = 5 cm and OP = 13 cm give OM = **25/13 cm**. Then AM² = 25 − 625/169 = 3600/169, so AM = **60/13 cm** and AB = **120/13 cm**. The whole contact chord is not either tangent segment.

## 3. Worked proof 2 — combine a centre distance, tangent and secant

A circle has radius 5 cm, OP = 13 cm, and PT is tangent. A secant from P has order P–A–B with PA = 9 cm. Find PT, PB and AB.

First, radius–tangent perpendicularity gives **PT² = 13² − 5² = 144**, so **PT = 12 cm**. Next, the tangent–secant theorem gives **9 × PB = 144**, hence **PB = 16 cm**. Finally, the chord is **AB = 16 − 9 = 7 cm**.

The checks use different facts: PB > PA confirms the order, AB < 2r confirms it is shorter than a diameter, and the product 9 × 16 agrees with the point's positive power 144 cm².

![A radius and an external centre distance give a tangent length, then a secant product gives its whole far distance and chord.](../../diagrams/circles/06-combined-lengths.svg)

*Figure 3. The three lengths 9, 16 and 7 belong to the near distance, far distance and interior chord respectively. Schematic.*

<a id="altitude-circle"></a>
## 4. Worked proof 3 — create the circle you need

Let ABC be an acute triangle. Let E lie on AC with BE ⟂ AC, and F lie on AB with CF ⟂ AB. Acute angles ensure **A–E–C** and **A–F–B**. Prove **AF × AB = AE × AC**.

Because EC follows AC, **∠BEC = 90°**. Because FB follows AB, **∠BFC = 90°**. Thus E and F both lie on the circle with diameter BC by the semicircle converse. Equivalently, opposite right angles establish cyclic quadrilateral **B–C–E–F**.

Point A is external to this circle: line AB meets it in order A–F–B, so A is outside its chord FB. The two secants from A have orders **A–F–B** and **A–E–C**. The external secant theorem now gives **AF × AB = AE × AC**. The original triangle ABC was not itself assumed to be inscribed in this auxiliary circle; A is outside it.

![The feet E and F of two altitudes lie on a circle of diameter BC, enabling a secant product from the original vertex A.](../../diagrams/circles/06-altitude-circle.svg)

*Figure 4. AB = 10, AC = 8 and AF = 6 give AE = 7.5. Right-angle marks establish the auxiliary circle first. Schematic.*

**Numerical application:** AB = 10 cm, AC = 8 cm, AF = 6 cm give **AE = (6 × 10)/8 = 7.5 cm**. The answer is less than AC, as the acute-triangle placement requires. This product also follows from AA similarity in the two projection triangles; the circle route reveals a different connection among the same facts.

## 5. Worked proof 4 — tangency, parallelism and an isosceles triangle

Let A, B, C lie on a circle, and let ℓ be its tangent at A. **We claim that BC ∥ ℓ if and only if AB = AC.**

Choose tangent ray AT on the opposite side of AB from C. If BC ∥ AT, alternate angles give **∠TAB = ∠ABC**. The tangent–chord theorem gives **∠TAB = ∠ACB**. Therefore ∠ABC = ∠ACB, and the [isosceles converse](../congruence/03-triangle-and-quadrilateral-proofs.md#2-isosceles-results-and-their-converses) gives **AB = AC**.

Conversely, if AB = AC, the isosceles theorem gives ∠ABC = ∠ACB. Combine this with ∠TAB = ∠ACB from tangency. Now **∠TAB = ∠ABC**, and the alternate-angle converse establishes **AT ∥ BC**. Both directions retain the same selected tangent ray and chord endpoints.

![A tangent parallel to the opposite chord makes the two triangle base angles equal, and equal sides give the converse parallelism.](../../diagrams/circles/06-parallel-tangent.svg)

*Figure 5. Matching arrow marks denote the stated parallel lines. Equality of the sloping sides is the forward conclusion. Schematic.*

## 6. Worked proof 5 — establish a circle from lengths

Distinct perpendicular lines have orders A–P–B and C–P–D, with PA = 3, PB = 8, PC = 4, PD = 6 in one length unit. Show the endpoints lie on a circle, then compare triangles APC and DPB.

The products **3 × 8 = 4 × 6 = 24** satisfy the [inside product converse](05-products-and-power-of-a-point.md#5-what-can-a-product-equality-establish), so A, B, C, D are concyclic. Now the forward chord-angle proof gives **APC ∼ DPB**, with A ↔ D, P ↔ P, C ↔ B. The factor from the first triangle to the second is **6/3 = 8/4 = 2**. Thus **DB = 2AC**, and **∠PCA = ∠PBD**.

Since the supplied lines are perpendicular, Pythagoras also gives **AC = 5** and **DB = 10**, checking the scale factor. The circle is established by a converse before any forward circle-angle theorem is used.

![An inside product equality establishes a circle through the four endpoints, after which chord angles give similarity.](../../diagrams/circles/06-product-test.svg)

*Figure 6. The dashed circle is a conclusion. Perpendicular chords make the two resulting triangles 3–4–5 and 6–8–10. Schematic.*

<a id="tangential-quadrilateral"></a>
## 7. Worked proof 6 — a circle tangent to four sides

> **Definition — tangential quadrilateral.** A convex quadrilateral is tangential when a circle lies inside it and is tangent to all four side segments. Such a quadrilateral is also described as circumscribed about the circle. This differs from a cyclic quadrilateral, whose vertices lie on a circle. A square has both properties.

### Theorem T-O06-02 — opposite-side sums in a tangential quadrilateral

**If convex ABCD is tangential, then AB + CD = BC + DA.**

Let contacts E, F, G, H lie respectively on AB, BC, CD, DA. Equal tangent lengths from each vertex give

$$AE=AH=x,\quad BE=BF=y,\quad CF=CG=z,\quad DG=DH=w.$$

Each contact lies inside its side, so length addition gives **AB = x + y**, **BC = y + z**, **CD = z + w**, **DA = w + x**. Hence both opposite-side sums equal **x + y + z + w**. The equal tangents in each pair share one starting vertex; lengths from different vertices need not be equal.

This proves a necessary side-length condition. No converse is claimed or used in this chapter; a reversed implication would require its own justification.

![Four pairs of tangent segments from the vertices of a circumscribed quadrilateral produce equal sums of opposite side lengths.](../../diagrams/circles/06-tangential-quadrilateral.svg)

*Figure 7. One, two, three and four ticks distinguish the four vertex-based equality groups. They do not say all eight tangent segments are equal. Schematic.*

**Numerical application:** if AB = 13 cm, BC = 10 cm and CD = 7 cm in a given tangential quadrilateral, then **DA = 13 + 7 − 10 = 10 cm**. Its perimeter is **40 cm**. The circle's existence is part of the premise, not inferred from the side equation alone.

## 8. Exercises

Write a short plan, then a complete proof or calculation. Exercises 1–8 develop the worked examples; 9–21 mix methods and audit reasoning. Exercise 22 is optional. [Full solutions](../../solutions/circles/06-circle-proof-workshop.md) include the proof routes.

1. Two tangents from P touch a radius-5 circle and OP = 10 cm. Find each tangent length, OM and the whole contact chord AB.
2. Repeat with r = 6 cm and OP = 10 cm. Find PA, OM, PM and AB.
3. The contact chord from external P has AB = 16 cm in a radius-10 circle. Find OM, OP and the tangent length.
4. A radius-5 circle has OP = 13 cm. A secant has near distance PA = 9 cm. Find a tangent length, PB and AB, with three separate checks.
5. A tangent length is 10 cm and a secant's near distance is 4 cm. Find its whole far distance and its interior chord.
6. A secant has near distance 3 cm and chord length 9 cm. Find the external point's power and its tangent length.
7. In Worked proof 3's acute-triangle setting, AB = 15 cm, AC = 12 cm, AF = 8 cm. Find AE and verify its required placement.
8. In the same setting, AB = 10 cm, AC = 8 cm and AF = 6 cm. Find CF and BC exactly using right triangles, then find AE by the secant product.
9. With the same altitude-circle construction, suppose ∠BCA = 68°. Find ∠BFE. Identify the relevant cyclic angle pair rather than assuming same-segment equality.
10. Reproduce both directions of Worked proof 4: BC is parallel to the tangent at A if and only if AB = AC. State the tangent-ray side choice.
11. In that setting, AB = AC and ∠BAC = 44°. Find both base angles and the tangent–chord angle for the ray opposite C across AB.
12. Distinct lines have A–P–B, C–P–D and lengths PA = 2, PB = 15, PC = 5, PD = 6. Prove concyclicity. If ∠PAC = 40°, find ∠PDB and justify it after establishing the circle.
13. Reproduce Worked proof 5's circle test and similarity correspondence. Use perpendicularity to check AC = 5 and DB = 10 independently.
14. A given tangential quadrilateral has AB = 12 cm, BC = 9 cm, CD = 8 cm. Find DA and the perimeter.
15. Prove that a rectangle tangential about a circle must be a square. Explain why every square has such an inscribed circle.
16. P is external to a known circle, P–A–B is secant, and T lies on the circle with PT² = PA × PB. Give a complete route from the product to tangency without assuming the candidate line is tangent.
17. **Error analysis.** For inside P, a proof writes PA × PB = power(P) > 0. Identify both sign errors and repair the statement.
18. A diagram shows four segment lengths with equal products. What incidence, point-order and distinctness information is still needed before applying the inside product converse?
19. **Dependency audit.** A proof says “E and F lie on the circle because same-segment angles are equal; those angles are equal because the points lie on the circle.” Explain the circularity and repair Worked proof 3 using independent premises.
20. **Correspondence audit.** A learner writes APC ∼ DPB, then PA/PD = PB/PC. Repair the ratio, derive the product and give the scale factor from APC to DPB when PA = 3 and PD = 6.
21. A tangent is 6 cm and a secant's interior chord is 9 cm. Find every algebraic candidate for its near distance, then select the geometric answer and whole far distance.
22. **Optional challenge — contact-midpoint locus on a ray.** Fix a circle of centre O and radius r, and let external P vary along one fixed ray from O. Prove 0 < OM < r for its contact-chord midpoint M, and show that no finite P gives a diameter contact chord. Conversely, prove every point M on that ray with 0 < OM < r occurs for exactly one external P on the ray.

## 9. Recap and exit check

A successful mixed proof establishes its intermediate geometry before using it. The contact-chord formula comes from a perpendicular bisector and AA. Two altitude feet create a diameter circle, which enables a secant product. A product converse creates a circle from lengths. Equal tangents give side sums only when each pair shares its starting vertex. A dependency map helps expose missing premises and circular reasoning.

E1. Contact chord from P: r = 6 cm, OP = 12 cm. Find OM.  
E2. Near distance 5 cm, whole far distance 20 cm. Find a tangent length.  
E3. In the altitude-circle proof, which vertex is outside the auxiliary circle?  
E4. Does the tangential-quadrilateral proof establish its converse?

[Exit answers](../../solutions/circles/06-circle-proof-workshop.md#exit-check).

**Part VIII is complete.** [Next: right-triangle trigonometry](../trigonometry/01-right-triangle-trigonometry.md).
