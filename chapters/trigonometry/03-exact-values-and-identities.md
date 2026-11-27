# T03 — Exact values and identities

[Previous: unit circle](02-unit-circle-and-directed-angles.md) · [Home](../../README.md) · [Solutions](../../solutions/trigonometry/03-exact-values-and-identities.md)

**Place:** Part IX. **Prerequisites:** [T02's signed coordinate definitions](02-unit-circle-and-directed-angles.md), [K02 distance](../coordinates/02-distance-and-midpoint.md#2-derive-distance-from-pythagoras), [geometric rotations](../transformations/01-isometries.md#4-rotation-centre-turn-size-and-sense), and [square roots](../measurement/02-pythagoras-and-its-converse.md#1-refresher-squares-roots-and-exact-lengths).\
**Goals:** derive special-angle values and identities, distinguish identities from equations, and retain domains through algebraic transformations.

**CAPS reference:** compound/double-angle proof work has Grade 12 treatment; other trigonometric treatments are separately scoped in the [notes](../../reference/caps-cross-reference.md#trigonometry-separately-scoped-treatments).

## Diagnostic

1. Is √8 = 2√2? 2. What does sin²θ mean? 3. May an equation be divided by sin θ without checking whether it is zero?

**Answers:** yes; (sin θ)², not sin(θ²); no. If secure, focus on the compound-angle proof and domain audits before the exercises.

<a id="exact-values"></a>
## 1. Exact values come from special triangles

Equal legs 1 and 1 give a right triangle with hypotenuse √2 and acute angles 45°. Thus sin 45° = cos 45° = 1/√2 = √2/2. The last equality follows by multiplying numerator and denominator by √2; it does not change the value.

Bisect an equilateral triangle of side 2 by its median/altitude. The resulting right triangle has angles 30°, 60°, 90° and sides 1, √3, 2, by Pythagoras. Therefore sin 30° = 1/2, cos 30° = √3/2, and the complementary relations give the 60° values.

![An isosceles right triangle and a bisected equilateral triangle supply the exact special-angle ratios.](../../diagrams/trigonometry/03-special-triangles.svg)

*Figure 1. The lengths are exact, not measured approximations. Schematic.*

### Theorem T-T03-01 — special-angle table

The constructions above and T02's axis values establish:

| θ | sin θ | cos θ | tan θ |
| --- | --- | --- | --- |
| 0° | 0 | 1 | 0 |
| 30° | 1/2 | √3/2 | √3/3 |
| 45° | √2/2 | √2/2 | 1 |
| 60° | √3/2 | 1/2 | √3 |
| 90° | 1 | 0 | undefined |

For positive u, v, √(uv) = √u√v because both sides are non-negative and have square uv. This supports products such as √2√3 = √6. Square roots do **not** distribute over sums: √(1 + 1) = √2, not 2. Expanding a square requires its middle term: (u + v)² = u² + 2uv + v².

<a id="identities-domains"></a>
## 2. An identity includes its domain

> **Definition — trigonometric identity.** An identity is an equality true for every input in its stated domain. An equation asks for the inputs where a particular equality holds. Simplifying one side into the other proves an identity only when each algebraic step preserves the stated domain.

### Theorem T-T03-02 — Pythagorean and quotient identities

The unit-circle equation gives **sin²θ + cos²θ = 1** for every real degree angle. Also **tan θ = sin θ/cos θ** when cos θ ≠ 0. Dividing the first identity by cos²θ gives **1 + tan²θ = 1/cos²θ** on that restricted domain.

> **Definitions — secant, cosecant and cotangent functions.** Define sec θ = 1/cos θ when cos θ ≠ 0; csc θ = 1/sin θ and cot θ = cos θ/sin θ when sin θ ≠ 0. These reciprocal functions are not inverse angle functions. The word *secant* here names a function, distinct from a secant line of a circle.

Thus **1 + tan²θ = sec²θ** and **1 + cot²θ = csc²θ** on their domains. Writing cot θ = 1/tan θ additionally requires tangent to exist and be non-zero; at 90°, cot θ is 0 while 1/tan θ is undefined.

![A unit-circle right projection relates its coordinate squares to one.](../../diagrams/trigonometry/03-pythagorean.svg)

*Figure 2. x² + y² = 1 becomes cos²θ + sin²θ = 1 in every quadrant. Schematic.*

### Worked example 1 — simplify without adding forbidden inputs

For cos θ ≠ 0,

$$\frac{1-\sin^2\theta}{\cos\theta}=\frac{\cos^2\theta}{\cos\theta}=\cos\theta.$$

The original quotient is undefined where cos θ = 0. Its simplified expression has values there, but those extra inputs do not belong to the identity's original domain. Equality of expressions on a domain is different from extending a function.

<a id="reduction-rules"></a>
## 3. Symmetry derives reduction rules

T02 proved half-turn and x-axis reflection rules. Reflection in the y-axis changes (x, y) to (−x, y), giving **sin(180° − θ) = sin θ**, **cos(180° − θ) = −cos θ**. The quarter-turn rule (x, y) → (−y, x), proved geometrically in [K05](../coordinates/05-coordinate-proofs-and-transformation-rules.md#2-derive-rigid-motion-rules-from-their-point-definitions), gives **sin(90° + θ) = cos θ**, **cos(90° + θ) = −sin θ**. Combine reflection with a quarter-turn to obtain **sin(90° − θ) = cos θ**, **cos(90° − θ) = sin θ** for all real θ.

![Reflection and quarter-turn effects on a unit-circle point produce reduction rules.](../../diagrams/trigonometry/03-reductions.svg)

*Figure 3. Coordinate rules supply both the function change and the sign. Schematic.*

### Worked example 2 — retain exactness and the quadrant

sin 150° = sin 30° = **1/2**; cos 210° = −cos 30° = **−√3/2**; tan 315° = −tan 45° = **−1**. Reduce to an exact reference value and then select its sign. Rounding √3 before the final calculation would lose exactness unnecessarily.

<a id="compound-angles"></a>
## 4. Compound angles from a preserved chord length

### Theorem T-T03-03 — compound-angle identities

Take unit-circle points U = (cos α, sin α) and V = (cos β, sin β). The coordinate distance formula and sin² + cos² = 1 give

$$UV^2=2-2(\cos\alpha\cos\beta+\sin\alpha\sin\beta).$$

Rotate both points by −β about O. The geometric rotation preserves distance and sends V to (1, 0) and U to the unit-circle point at α − β. Applying the distance formula again gives **UV² = 2 − 2cos(α − β)**. Comparing the two expressions proves

$$\cos(\alpha-\beta)=\cos\alpha\cos\beta+\sin\alpha\sin\beta.$$

This argument uses a geometric rotation, not an unproved coordinate formula for arbitrary rotations. Negative angles and repeated turns cause no change because the coordinate definitions already cover them. It also works when the points coincide.

Replacing β by −β gives cosine addition. Applying cosine difference to (90° − α) − β and using the reduction rules gives sine addition; negating β then gives sine subtraction:

$$\cos(\alpha+\beta)=\cos\alpha\cos\beta-\sin\alpha\sin\beta,$$
$$\sin(\alpha+\beta)=\sin\alpha\cos\beta+\cos\alpha\sin\beta,$$
$$\sin(\alpha-\beta)=\sin\alpha\cos\beta-\cos\alpha\sin\beta.$$

All four hold for every real α, β. Dividing sine addition by cosine addition yields

$$\tan(\alpha+\beta)=\frac{\tan\alpha+\tan\beta}{1-\tan\alpha\tan\beta},$$

provided **cos α, cos β and cos(α + β) are all non-zero**. The last condition is equivalent to the displayed denominator being non-zero when the first two hold. An unrestricted tangent-addition formula would be false as a domain statement.

![Rotating two unit-circle points preserves their chord while reducing the difference angle to a coordinate calculation.](../../diagrams/trigonometry/03-chord-proof.svg)

*Figure 4. Compare the same distance before and after a common rotation. Schematic.*

### Worked example 3 — an exact angle not in the first table

sin 15° = sin(45° − 30°) = (√2/2)(√3/2) − (√2/2)(1/2) = **(√6 − √2)/4**. Likewise cos 15° = **(√6 + √2)/4**. Their signs are positive because 15° is acute; the formulas agree with that independent check.

<a id="double-angles"></a>
## 5. Double angles and equations

### Theorem T-T03-04 — double-angle identities

Set α = β = θ in the addition identities:

$$\sin 2\theta=2\sin\theta\cos\theta,$$
$$\cos 2\theta=\cos^2\theta-\sin^2\theta=1-2\sin^2\theta=2\cos^2\theta-1.$$

The alternate cosine forms use sin² + cos² = 1. These identities have no excluded real angles. Tangent's form **tan 2θ = 2tan θ/(1 − tan²θ)** requires both tan θ and tan 2θ to exist; for example it cannot be used at θ = 90° even though tan 180° exists.

### Worked example 4 — factoring keeps zero cases

Solve sin 2θ = sin θ for 0° ≤ θ < 360°. Substitute and factor:

$$2\sin\theta\cos\theta-\sin\theta=\sin\theta(2\cos\theta-1)=0.$$

Either **sin θ = 0** gives 0°, 180°, or **cos θ = 1/2** gives 60°, 300°. Thus the full set is **0°, 60°, 180°, 300°**. Dividing at the start by sin θ would lose two valid solutions.

![Two factor branches give all four solutions of a double-angle equation.](../../diagrams/trigonometry/03-equation-branches.svg)

*Figure 5. Both factors require attention; the half-open interval excludes 360°. Schematic.*

### Worked example 5 — derive the promised coordinate rotation

A point P(x, y) at radius r > 0 and direction θ has x = r cos θ, y = r sin θ. After a CCW rotation by φ, the compound formulas give **x′ = x cos φ − y sin φ**, **y′ = x sin φ + y cos φ**. The origin stays fixed, so the same formulas hold there directly. For centre H(h, k), subtract (h, k), apply these origin formulas, then add (h, k). This completes the arbitrary-angle rule deferred in K05.

![A point rotates through phi and its old and new coordinates follow from compound-angle identities.](../../diagrams/trigonometry/03-coordinate-rotation.svg)

*Figure 6. The rotation formula is a consequence of the identities, not their proof premise. Schematic.*

## 6. Exercises

Give exact values unless approximation is requested. Equations use 0° ≤ θ < 360°. [Full solutions](../../solutions/trigonometry/03-exact-values-and-identities.md) retain domains.

1. Derive sin 30° and cos 30° from an equilateral side-2 triangle.
2. Derive the three 45° ratios from equal legs 1.
3. Simplify √12/2, √2√3 and 1/√3 exactly.
4. Find sin 120°, cos 225° and tan 330° exactly.
5. If sin θ = 5/13 in II, find cos θ, tan θ and sec θ.
6. State the domains of sec, csc and cot; evaluate cot 90° and explain why 1/tan 90° fails.
7. Prove (1 − cos²θ)/sin θ = sin θ on its original domain.
8. Simplify (1 − sin²θ)/cos²θ and state its domain.
9. Explain why sin²θ differs from sin(θ²), and why an identity is different from an equation.
10. Derive sin(180° − θ) and cos(180° − θ) from a reflection.
11. Outline the preserved-chord proof of cosine difference, stating why it is not circular.
12. Derive sine addition using cosine difference and complementary identities.
13. Find sin 75° and cos 75° exactly.
14. Find sin 2θ and cos 2θ if sin θ = 3/5 in II.
15. Solve sin 2θ = sin θ in the stated interval.
16. Solve cos²θ = 1/4 in the stated interval.
17. Solve 2sin²θ − sin θ = 0 in the stated interval.
18. State all restrictions needed for tangent addition. Give an input where its right side is undefined although the left side exists.
19. Rotate P(2, 0) CCW by 60° about O, giving exact coordinates. Check its distance from O.
20. Rotate P(3, 1) CCW by 90° about H(1, 1), using the general formula or centre translations.
21. Prove that the arbitrary-angle coordinate rotation preserves x² + y² by expansion and sin² + cos² = 1.
22. **Optional challenge.** From cos 2θ = 1 − 2sin²θ, derive sin²θ = (1 − cos 2θ)/2. Explain why taking a square root requires a sign determined by θ's quadrant.

## 7. Recap and exit check

Exact values have geometric derivations. Identities include domains. Reflection and rotation give reduction rules; a preserved chord proves compound angles; substitution gives double angles and arbitrary-angle coordinate rotations. Factoring equations keeps zero branches that division may erase.

E1. Give cos 60° exactly. E2. State sin 2θ. E3. Does cancelling cos θ restore inputs where the original denominator is zero? E4. How many solutions did Worked example 4 have?

[Exit answers](../../solutions/trigonometry/03-exact-values-and-identities.md#exit-check) · [Next: general triangle rules](04-general-triangle-rules.md)
