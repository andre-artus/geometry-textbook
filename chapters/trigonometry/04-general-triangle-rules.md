# T04 — General triangle rules

[Previous: identities](03-exact-values-and-identities.md) · [Home](../../README.md) · [Solutions](../../solutions/trigonometry/04-general-triangle-rules.md)

**Place:** Part IX. **Prerequisites:** [T03 identities and exact values](03-exact-values-and-identities.md), [M01 triangle area](../measurement/01-area-by-rearrangement.md), [K02 distance](../coordinates/02-distance-and-midpoint.md), and [triangle existence conditions](../congruence/05-why-constructions-work-and-loci.md#5-existence-and-uniqueness-for-triangle-constructions).\
**Goals:** prove the area, cosine and sine rules; select a rule from the actual data; count SSA solutions rather than trusting one inverse reading.

**CAPS reference:** sine, cosine and area rules with proofs have a Grade 11 treatment; see the [notes](../../reference/caps-cross-reference.md#trigonometry-separately-scoped-treatments).

## Diagnostic

1. What is opposite angle A in triangle ABC under the usual side-letter convention? 2. Does SSA always determine one triangle? 3. Can a triangle have angles totalling 190°?

**Answers:** side a = BC; no; no. If secure, focus on the proofs and the complete SSA case analysis.

<a id="triangle-notation"></a>
## 1. Fix the correspondence

In non-degenerate triangle ABC write **a = BC**, **b = CA**, **c = AB**, with **A, B, C** also abbreviating the respective interior angle measures when context is clear. Each side is opposite the matching capital-letter angle. All sides are positive and all angles lie strictly between 0° and 180°, with sum 180°.

![Triangle ABC pairs each lowercase side with its opposite uppercase angle.](../../diagrams/trigonometry/04-notation.svg)

*Figure 1. Lowercase letters denote lengths here, not extra vertices. Schematic.*

Check existence before solving: SSS data need the strict triangle inequalities; angle data must leave each angle positive. Calculator output does not manufacture a triangle for impossible inputs.

<a id="area-rule"></a>
## 2. Area with two sides and their included angle

### Theorem T-T04-01 — triangle area rule

$$K=\tfrac12bc\sin A=\tfrac12ca\sin B=\tfrac12ab\sin C.$$

Here K is area, a new local letter chosen to avoid confusing it with angle A. Put A at (0, 0), B at (c, 0), and C above the x-axis at **(b cos A, b sin A)**. Its perpendicular height above AB is **b sin A > 0**. M01's base–height theorem therefore gives K = cb sin A/2, even if the perpendicular foot is outside AB. Choosing another side as base gives the other forms.

![An obtuse triangle has an external altitude foot but positive height b sine A.](../../diagrams/trigonometry/04-area-height.svg)

*Figure 2. An obtuse A gives negative horizontal projection b cos A, but positive height b sin A. Schematic.*

### Worked example 1 — use the included angle

For b = 8 cm, c = 11 cm and A = 47°, **K = 44 sin 47° ≈ 32.18 cm²**. The angle must be between the two supplied sides. Substituting an unrelated angle into that same side product is not the area rule.

<a id="cosine-rule"></a>
## 3. The cosine rule includes Pythagoras

### Theorem T-T04-02 — cosine rule

With the same coordinates,

$$a^2=(b\cos A-c)^2+(b\sin A)^2=b^2+c^2-2bc\cos A.$$

Expansion and sin² A + cos² A = 1 give the final step. Relabelling yields the b² and c² forms. For A = 90°, cos A = 0 and the result is Pythagoras. For obtuse A, cosine is negative, so a² > b² + c². This single coordinate proof covers both internal and external altitude feet without using signed “heights”.

![The distance from B to C derives the cosine rule using both coordinate changes.](../../diagrams/trigonometry/04-cosine-distance.svg)

*Figure 3. The horizontal difference is b cos A − c, not b cos A alone. Schematic.*

### Worked example 2 — SAS gives a side

For b = 7 cm, c = 10 cm and included A = 60°, **a² = 49 + 100 − 140(1/2) = 79**, giving **a = √79 cm ≈ 8.89 cm**. The exact form can be kept in later calculations.

### Worked example 3 — SSS gives an angle

With a = 13, b = 14, c = 15, strict triangle inequalities hold. Rearrange to **cos A = (b² + c² − a²)/(2bc) = 252/420 = 0.6**. Since an interior angle lies in (0°, 180°), arccos gives its unique reading **A ≈ 53.13°**. Moreover sin A = 0.8, so the area is exactly **(14 × 15 × 0.8)/2 = 84 square units**.

<a id="sine-rule"></a>
## 4. Sine rule and its circumcircle meaning

### Theorem T-T04-03 — sine rule

Equate the three area expressions and divide by the positive product abc/2:

$$\frac{\sin A}{a}=\frac{\sin B}{b}=\frac{\sin C}{c},\qquad
\frac a{\sin A}=\frac b{\sin B}=\frac c{\sin C}.$$

Taking reciprocals is legitimate because all interior-angle sines are positive. A side-angle pair is necessary to determine the common ratio numerically.

**Circumradius extension:** if R is the circumradius, the common ratio is **2R**. To see this for c = AB, draw diameter AD of the circumcircle. If B ≠ D, right triangle ABD has hypotenuse 2R, giving c = 2R sin ∠ADB. Angles ADB and ACB are equal or supplementary according to their chord sides, so their sines agree. If D = C, the angle equality is direct. If B = D, AB is a diameter and C = 90°, giving the same relation directly. Thus **c/sin C = 2R**, and the sine rule gives the other sides too. This proof uses O02's established circle angles; it does not prove them in return.

![A circumcircle diameter turns a side into the opposite leg of a right triangle and identifies the sine-rule constant.](../../diagrams/trigonometry/04-circumradius.svg)

*Figure 4. The diameter length is 2R, not R. Schematic.*

### Worked example 4 — two angles avoid ambiguity

Given A = 38°, B = 72° and a = 9 cm, **C = 70°**. Then **b = 9 sin 72°/sin 38° ≈ 13.90 cm** and **c = 9 sin 70°/sin 38° ≈ 13.74 cm**. Every angle is positive. If two supplied angles total at least 180°, stop: no non-degenerate triangle exists.

<a id="ssa-ambiguity"></a>
## 5. SSA can give zero, one or two triangles

Suppose A, side a opposite it, and another side b are given. The sine rule gives **sin B = b sin A/a**. A principal arcsin reading is only one candidate. When its value is strictly between 0 and 1, also test **180° − B**; retain only candidates with **A + B < 180°**. If the quotient exceeds 1, no solution exists.

The geometry explains the full count. Place A at O, let the ray AB be the positive x-axis, and put C at (b cos A, h), where **h = b sin A > 0**. B must lie both on that positive ray and on the circle centred at C of radius a. Pythagoras gives its candidate positions

$$AB=b\cos A\pm\sqrt{a^2-h^2},\qquad AB>0.$$

For **acute A**:

| Condition | Number of triangles |
| --- | --- |
| a < h | 0 |
| a = h | 1, with B = 90° |
| h < a < b | 2 |
| a ≥ b | 1 |

Indeed, the square root must be real; the two roots are both positive exactly when a < b and distinct exactly when a > h. At a = b the minus root is zero and is excluded. For **right or obtuse A**, b cos A ≤ 0, and a positive root exists exactly when **a > b**, yielding one triangle; otherwise none. This also explains why an arbitrary pair of arcsin outputs need not represent valid triangles.

![An SSA construction has zero, one or two circle intersections with a specified positive ray.](../../diagrams/trigonometry/04-ssa-cases.svg)

*Figure 5. Count admissible ray intersections, excluding the original vertex A and negative-ray points. Schematic.*

### Worked example 5 — retain both triangles

Let A = 30°, a = 7 cm, b = 10 cm. Height h = 5 cm, so h < a < b predicts two. The sine rule gives sin B = 5/7. The candidates are **B₁ ≈ 45.58°**, **B₂ ≈ 134.42°**. Their third angles are **C₁ ≈ 104.42°**, **C₂ ≈ 15.58°**, both positive. The remaining sides are **c₁ ≈ 13.56 cm**, **c₂ ≈ 3.76 cm**. Keep full inverse values until the final rounding. Subscripts label the two different triangles.

![Two positions of B produce different triangles with the same SSA data.](../../diagrams/trigonometry/04-two-triangles.svg)

*Figure 6. The numerical answers refer to two configurations, not four freely interchangeable angle/side values. Schematic.*

## 6. Exercises

Use two-decimal approximations when exact answers are not requested. State existence and the number of solutions. [Full solutions](../../solutions/trigonometry/04-general-triangle-rules.md) include both SSA branches.

1. Explain the correspondence among a, A, b, B, c and C.
2. Find area for b = 8, c = 11, A = 47°, with lengths in cm.
3. Find a exactly when b = 7, c = 10 and A = 60°.
4. Find angle A when a = 13, b = 14, c = 15. Then find area exactly.
5. For A = 38°, B = 72°, a = 9 cm, find C, b and c.
6. For a = 9, b = 7, c = 8, find A.
7. Derive the area rule using coordinates and explain the obtuse case.
8. Derive the cosine rule by expanding the coordinate distance.
9. Derive the sine rule from the area rule, checking divisions.
10. A = 30°, b = 10 cm. Count solutions for a = 4, 5, 7, 10, 12 cm without solving every triangle.
11. Solve the SSA data A = 30°, a = 7, b = 10, including both c values.
12. Solve A = 35°, a = 8, b = 12, including both angle and side branches.
13. For A = 110°, a = 8 and b = 10, explain why no triangle exists without trusting arcsin alone.
14. For A = 40°, a = 12 and b = 8, find B, C and c; explain why only one branch survives.
15. Can sides 3, 4, 8 form a triangle? What might go wrong if the cosine-rule rearrangement is used without that check?
16. Can angles 80° and 105° belong to one triangle? Explain.
17. A triangle has circumradius 10 cm and angle A = 30°. Find a. Could a exceed 20 cm?
18. A triangle has sides b = 6, c = 9 and included angle A = 120°. Find a exactly and area exactly.
19. Explain why sin B = 0.8 alone does not choose between an acute and an obtuse B, while a known interior cosine chooses one angle.
20. In the SSA coordinate construction, explain why AB = 0 is rejected even though it solves a squared-distance equation.
21. **Proof.** For acute A, show that the minus root is positive exactly when a < b, provided the square root exists and is non-zero.
22. **Optional challenge.** Prove a/sin A = 2R using a circumcircle diameter, including the diameter-side case.

## 7. Recap and exit check

Area uses two sides and their included angle. The cosine rule handles SAS or SSS. The sine rule uses opposite side-angle pairs, with a second SSA branch checked when needed. Existence, positivity and correspondence come before rounding.

E1. State the cosine rule for a². E2. What is the sine-rule constant in terms of R? E3. For acute A with h < a < b, how many SSA triangles exist? E4. Is a zero-length side permitted?

[Exit answers](../../solutions/trigonometry/04-general-triangle-rules.md#exit-check). [Next: bearings, heights and spatial geometry](05-bearings-heights-and-spatial-geometry.md).
