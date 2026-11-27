# O05 — Products and power of a point

[Previous: tangents](04-tangents.md) · [Home](../../README.md) · [Theorems](../../reference/theorems.md) · [Solutions](../../solutions/circles/05-products-and-power-of-a-point.md)

**Place in the book:** Part VIII, circle geometry.  
**Prerequisites:** [O01–O04's chord, circle-angle and tangent results](04-tangents.md), [S01's AA similarity](../similarity/01-similarity-and-enlargement.md#5-why-aa-is-sufficient-for-triangles), [S02's corresponding-side ratios](../similarity/02-similarity-criteria-and-parallel-division.md), and [M02's Pythagoras and roots](../measurement/02-pythagoras-and-its-converse.md). [K04's quadratic bridge](../coordinates/04-circle-equations.md#3-quadratics-factor-complete-a-square-or-use-the-formula) supports exercises where the unknown occurs in both factors.\
**You will learn to:** derive chord/secant/tangent products from similarity, distinguish a whole secant distance from its interior chord, use signed power consistently, and justify two product converses.

**CAPS reference:** this chapter extends the verified circle-theorem and similarity treatments; no first-introduction grade is assigned here to power of a point or each product theorem. See the [scope notes](../../reference/caps-cross-reference.md#circle-products-and-the-proof-workshop).

Suggested sessions: Sections 1–2 for two similarity proofs, Sections 3–4 for tangents and signed power, then Section 5 for converse tests. All core proofs are geometric; analytic circle equations are not required.

## Diagnostic — choose your route

1. If P–A–B, PA = 4 and AB = 7, what is PB?
2. Does triangle similarity permit any side ratio, or must corresponding sides be matched consistently?
3. If x is a length and x² = 36, which root is admissible?

**Answers:** 11; correspondence must be consistent; x = 6. If secure, read the proof conditions and signed-power convention, then attempt Exercises 14–24.

<a id="intersecting-chord-products"></a>
## 1. Two chords intersect inside a circle

Let distinct chord lines AB and CD meet at P, with **A–P–B** and **C–P–D**. All four endpoints lie on one circle. Each named segment length is positive.

### Theorem T-O05-01 — intersecting-chord products

$$PA\cdot PB=PC\cdot PD.$$

The centred dot means multiplication. It does not say that whole chord AB multiplied by whole chord CD is constant.

**Proof:** join AC and DB. Triangles **APC and DPB** have equal angles APC and DPB, which are vertically opposite. Also ∠PAC = ∠PDB: rays AP and DP follow AB and DC, so these are the inscribed angles BAC and CDB on the same chord BC, with A and D on its same open arc. The intersecting-chord order places the endpoints alternately around the circle. **AA** therefore gives

$$\triangle APC\sim\triangle DPB,\qquad A\leftrightarrow D,\ P\leftrightarrow P,\ C\leftrightarrow B.$$

Corresponding ratios give **PA/PD = PC/PB**. Multiplying by the positive denominators PD and PB proves the product equality. The two triangles are non-degenerate because the chord lines differ and no endpoint is P.

![Two crossing chords form similar triangles APC and DPB, producing equal products of distances from P.](../../diagrams/circles/05-inside-similarity.svg)

*Figure 1. PA = 3, PB = 8, PC = 4, PD = 6 gives 3 × 8 = 4 × 6. The angles at P need not be right angles. One common length unit; schematic.*

### Worked example 1 — use the two portions of each chord

PA = 3 cm, PB = 8 cm and PC = 4 cm. Then **3 × 8 = 4 × PD**, so **PD = 6 cm**. The whole chords are **AB = 11 cm** and **CD = 10 cm**. Their whole-length product 110 cm² is different from the common portion product **24 cm²**.

<a id="two-secant-products"></a>
## 2. Two secants from an external point

Now P is outside the circle. Two different secant rays have intersections in the orders **P–A–B** and **P–C–D**. Thus PA and PC are the near distances, while PB and PD are the whole distances from P to the far endpoints. In particular, **PB = PA + AB**, not PB = AB.

### Theorem T-O05-02 — external secant products

$$PA\cdot PB=PC\cdot PD.$$

**Proof:** join AD and CB. Triangles **PAD and PCB** share the angle between the two secant rays at P. Their angles PDA and PBC are the inscribed angles CDA and ABC, equal by the same-segment theorem on chord AC. The far endpoints D and B lie on the same side of line AC: in triangle PBD, A and C are interior points of sides PB and PD, and line AC separates P from both far endpoints. Hence

$$\triangle PAD\sim\triangle PCB,\qquad P\leftrightarrow P,\ A\leftrightarrow C,\ D\leftrightarrow B.$$

The ratio **PA/PC = PD/PB** gives the product equality. Here the angles at P are the same opening, whereas the inside proof used vertically opposite angles. Identical final formulas do not make the two configurations identical.

![Two secants from P show the near distances and the whole distances to the far endpoints.](../../diagrams/circles/05-outside-secants.svg)

*Figure 2. Near × whole gives 8 × 18 = 9 × 16 = 144. The chord lengths are 10 and 7. One common length unit; schematic.*

### Worked example 2 — add the chord before multiplying

On one secant, PA = 5 cm and AB = 15 cm, giving **PB = 20 cm**. A second secant has PC = 4 cm. Therefore **5 × 20 = 4 × PD**, giving **PD = 25 cm** and **CD = 25 − 4 = 21 cm**. Multiplying 5 × 15 would use the interior chord in place of the whole far-end distance.

<a id="tangent-secant-product"></a>
## 3. A tangent and a secant from the same point

Let PT be tangent at T, and let P–A–B be a secant through the same external P.

### Theorem T-O05-03 — tangent–secant product

$$PT^2=PA\cdot PB.$$

**Proof:** join TA and TB. Triangles **PAT and PTB** have the same angle at P. The [tangent–chord theorem](04-tangents.md#4-the-tangentchord-theorem-choose-the-ray) gives **∠PTA = ∠ABT = ∠PBT**. Its side condition holds: P and B are on opposite sides of line TA because A lies between P and B on their secant. AA gives

$$\triangle PAT\sim\triangle PTB,\qquad P\leftrightarrow P,\ A\leftrightarrow T,\ T\leftrightarrow B.$$

Thus **PA/PT = PT/PB**, and multiplication gives the result. PT is a positive **[tangent length](04-tangents.md#3-two-tangents-give-congruent-right-triangles)**; PT² has area units, even though no region's area is being calculated.

![A tangent and a secant from P form two similar triangles and give the tangent length squared.](../../diagrams/circles/05-tangent-secant.svg)

*Figure 3. PT = 12, PA = 8 and PB = 18 satisfy 12² = 8 × 18. Chord AB is 10. Schematic.*

### Worked example 3 — a quadratic with a geometric restriction

A tangent length is 6 cm. A secant has near distance x cm and chord length 9 cm. The whole far distance is x + 9, so

$$x(x+9)=36,\quad x^2+9x-36=0,\quad(x-3)(x+12)=0.$$

By the [zero-product rule](../coordinates/04-circle-equations.md#3-quadratics-factor-complete-a-square-or-use-the-formula), x = 3 or x = −12. The geometric condition **x > 0** retains **x = 3 cm** only. The whole secant distance is **12 cm**. Substitution checks 6² = 3 × 12.

<a id="power-of-a-point"></a>
## 4. One signed quantity unifies the products

> **Definition — power of a point.** For a circle Γ with centre O and radius r > 0, the power of a point P relative to Γ is the signed number $\operatorname{Pow}_{\Gamma}(P)=OP^2-r^2$. The symbol Γ is capital gamma, used to name the circle. Read the expression as “the power of P relative to gamma”. It is a difference of squared distances, not an exponent applied to P.

Power has squared-length units when lengths carry units. It can be negative; ordinary segment lengths in our product formulas remain positive.

### Theorem T-O05-04 — products depend on the point and circle, not the secant

**Outside:** put d = OP > r. The diameter line OP gives near/far distances **d − r** and **d + r**. Their product is **d² − r²**. T-O05-02 equates every other secant product to this diameter product; if the given secant already is that line, the diameter calculation applies directly. T-O05-03, or O04's right triangle, gives the same value for every tangent length squared.

**Inside:** if 0 < d = OP < r, the diameter chord through P has positive portions **r − d** and **r + d**, whose product is **r² − d²**. T-O05-01 gives this value for every other chord through P, with the diameter case direct. If P = O, every such chord is a diameter with portions r and r, so its product is r² directly. This case does not require naming a line through two coincident points O and P.

**On the circle:** OP = r makes power zero by definition. The inside/external theorems above have strict point-order conditions, so they are not statements about zero-length chord portions. A point on the circle has one tangent, not two positive tangent segments to itself.

| Position of P | Signed power | Positive-length product when applicable |
| --- | --- | --- |
| Outside | OP² − r² > 0 | Near × whole = PT² = power |
| On the circle | 0 | Separate boundary case |
| Inside | OP² − r² < 0 | PA × PB = r² − OP² = **−power** |

![Inside, boundary and outside points have negative, zero and positive power respectively.](../../diagrams/circles/05-power-signs.svg)

*Figure 4. A radius-3 circle gives powers −5, 0 and 16 for centre distances 2, 3 and 5. Powers are signed squared-length quantities. Schematic.*

### Worked example 4 — an inside product recovers a radius

Two portions of a chord through inside P have lengths 4 cm and 9 cm, and OP = 2 cm. Their positive product is **36 cm² = r² − 4 cm²**, so **r² = 40 cm²** and **r = 2√10 cm**. The signed power is **−36 cm²**, not +36 cm². The radius exceeds OP, confirming the inside placement.

<a id="product-converses"></a>
## 5. What can a product equality establish?

### Theorem T-O05-05 — tangent–secant converse with circle membership

Let P be external to a known circle, with secant P–A–B and **T on that circle**. If **PT² = PA × PB**, then line PT is tangent at T.

By T-O05-04, **PT² = OP² − r²**, so **OP² = OT² + PT²**. O, P and T cannot be collinear: in that case PT would be OP − r or OP + r, neither of whose squares equals OP² − r² when OP > r > 0. The converse of Pythagoras therefore gives ∠OTP = 90°. The [radius–tangent converse](04-tangents.md#1-tangency-is-an-intersection-condition) establishes tangency.

The membership hypothesis is necessary. For example, take r = 3 cm and OP = 5 cm. A diameter secant has near/far distances 2 and 8 cm. Through P draw a perpendicular to OP, and put T on it with PT = 4 cm. Then PT² = 2 × 8, but this line has centre distance 5 cm and is disjoint from the circle. T is not a circle point. An equal number alone cannot supply that missing hypothesis.

![A segment of length four gives the numerical power equality, but its endpoint is not on the circle and its line is disjoint.](../../diagrams/circles/05-membership-counterexample.svg)

*Figure 5. PT² = 4² = 2 × 8 does not make PT tangent unless T lies on the known circle. Schematic.*

### Theorem T-O05-06 — intersecting-segment test for concyclicity

Suppose **A–P–B**, **C–P–D**, the two lines differ, and **PA × PB = PC × PD**. Then A, B, C, D are concyclic.

Take the unique circumcircle of non-degenerate triangle ABC. P lies strictly inside it because P is inside chord AB. To justify that last assertion, let M be the chord midpoint and h its half-length: along AB, MP < h, so **OP² = OM² + MP² < OM² + h² = r²**, with a zero distance or diameter read directly. The line PC therefore meets this circle twice, once in each direction from inside P, by the perpendicular-foot line/circle classification. Besides C, let its intersection on the opposite ray be D′.

The forward chord theorem gives **PA × PB = PC × PD′**. Compare the given equality and cancel **PC > 0** to get PD = PD′. Both D and D′ are on the same ray from P, so they are the same point. Hence D is on ABC's circumcircle too. The common circle has been established without assuming it in the product premise.

![A product equality for two internally intersecting segments establishes the dashed common circle through all four endpoints.](../../diagrams/circles/05-product-converse.svg)

*Figure 6. 3 × 8 = 4 × 6 establishes the circle; the constructed second intersection D′ must be D. Schematic.*

### Worked example 5 — separate a sufficient test from a necessary check

With the stated inside orders, PA = 2, PB = 10, PC = 4, PD = 5 gives **20 = 20**, so T-O05-06 proves concyclicity. Replacing PD by 6 gives products 20 and 24. Those data cannot describe two chords of one circle through P, by the forward theorem. In both uses, the common intersection and orders are part of the geometry.

## 6. Exercises

Use compatible units and retain all point-order restrictions. Exercises 1–14 are calculations; 15–23 include proof and error analysis. Exercise 24 is optional. [Full solutions](../../solutions/circles/05-products-and-power-of-a-point.md) include the admissible roots and all converse conditions.

1. Chords cross inside at P. PA = 4 cm, PB = 9 cm, PC = 6 cm. Find PD and both whole chord lengths.
2. Inside orders A–P–B, C–P–D give PA = 3, PB = 12, PC = x and PD = x + 5, in centimetres. Find x and CD, rejecting any inadmissible root.
3. On an external secant PA = 5 cm and AB = 15 cm. Another has PC = 4 cm. Find PB, PD and CD.
4. External secants have PA = 6 cm, PB = 15 cm and PC = 9 cm. Find PD and both interior chord lengths.
5. PT = 12 cm is tangent and P–A–B has PA = 8 cm. Find PB and AB.
6. A secant has near distance 4 cm and chord length 5 cm. Find a tangent length from the same external point.
7. A tangent is 6 cm; a secant's near distance is x cm and its interior chord is 9 cm. Solve for x and the whole far distance.
8. A radius-5 circle has OP = 3 cm. Find power and the positive product of portions of any chord through P.
9. A radius-5 circle has OP = 13 cm. Find power, a secant near × whole product, and a tangent length from P.
10. A radius-10 circle has OP = 6 cm. A chord through P has PA = 4 cm. Find PB and explain whether this chord is a diameter.
11. A radius-7 circle has OP = 7 cm. Find power and give the number of tangent lines through P.
12. Power is −45 cm² and OP = 2 cm. Find r and classify P's position.
13. Chords cross inside P. PA = 20 mm, PB = 50 mm and PC = 3 cm. Find PD in centimetres.
14. Inside a circle PA : PB = 1 : 4 and PA × PB = 36 cm². Find both portions and the whole chord.
15. **Error analysis.** On an external secant PA = 3 cm and AB = 9 cm. A learner writes PT² = 3 × 9. Repair the equation and find PT.
16. Reproduce the AA proof of T-O05-01, with the vertex correspondence and the ratio that yields its product.
17. Reproduce the tangent–secant similarity proof. Why do P and B satisfy the tangent–chord side condition across TA?
18. Explain Figure 5's counterexample to a tangent–secant converse that omits “T is on the circle”. Use r = 3, OP = 5, PT = 4.
19. Two distinct lines have A–P–B, C–P–D and lengths PA = 2, PB = 10, PC = 4, PD = 5. Prove the endpoints are concyclic.
20. With those same strict inside orders, products PA × PB = 24 and PC × PD = 25 are supplied. Can all four endpoints lie on one circle? Explain.
21. In T-O05-06, explain separately why P is inside ABC's circumcircle, why D′ is on D's ray, and why cancellation of PC is valid.
22. Prove T-O05-05 using Pythagoras and its converse. Explain why its triangle is non-degenerate and why the radius is OT.
23. **Boundary audit.** At a point on a circle, power is zero. Does that give two tangent segments of length zero? Explain using the external-point hypotheses and the definition of a line.
24. **Optional challenge — external product converse.** Suppose distinct lines have P–A–B and P–C–D, and PA × PB = PC × PD. Prove A, B, C, D are concyclic. Begin with ABC's circumcircle. Show P is external, rule out tangency of PC using the strict inequality PC × PD > PC², then locate the other intersection on the ray PC.

## 7. Recap and exit check

Similarity supplies the three product theorems. Inside, multiply the two positive chord portions. Outside, multiply near distance by whole far distance, or use the tangent length squared. **[Power](#4-one-signed-quantity-unifies-the-products)** is always OP² − r², so an inside positive product equals **minus** power. Converse tests retain their membership, intersection and order hypotheses.

E1. An inside chord product is 45 cm² and OP = 2 cm. Find the radius.  
E2. An external secant has near/far distances 3 and 12 cm. Find a tangent length.  
E3. The positive inside product is 16 cm². What is the signed power?  
E4. What circle-membership condition is required in the tangent–secant converse?

[Exit answers](../../solutions/circles/05-products-and-power-of-a-point.md#exit-check) · [Next: circle proof workshop](06-circle-proof-workshop.md)
