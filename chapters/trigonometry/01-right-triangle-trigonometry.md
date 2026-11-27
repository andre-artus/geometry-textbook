# T01 — Right-triangle trigonometry

[Previous: circle proof workshop](../circles/06-circle-proof-workshop.md) · [Home](../../README.md) · [Solutions](../../solutions/trigonometry/01-right-triangle-trigonometry.md)

**Place:** Part IX, trigonometry and applications.  
**Prerequisites:** [AA similarity and ratios](../similarity/01-similarity-and-enlargement.md#5-why-aa-is-sufficient-for-triangles), [Pythagoras](../measurement/02-pythagoras-and-its-converse.md), and [equivalent equations](../angles/01-angles-at-a-point-and-on-a-line.md#2-a-short-equation-refresher).\
**Goals:** define sine, cosine and tangent from similarity; choose a ratio; find sides and acute angles; interpret calculator output and measurement assumptions.

**CAPS reference:** right-triangle ratios have a Grade 10 treatment; see the [scoped notes](../../reference/caps-cross-reference.md#trigonometry-separately-scoped-treatments). The topic sequence follows prerequisites.

Study Sections 1–3 together, then Sections 4–5. If the diagnostic is secure, concentrate on the definitions and inverse notation before attempting the mixed exercises.

## Diagnostic

1. Which side is the hypotenuse? 2. Do similar right triangles with the same acute angle have the same opposite/hypotenuse ratio? 3. If x/12 = 0.4, find x.

**Answers:** the side opposite the right angle, always longest; yes; 4.8. Angles in this chapter are acute unless explicitly stated otherwise.

<a id="trig-ratios"></a>
## 1. Three ratios, one chosen angle

In a right triangle choose an acute angle θ, pronounced **theta**. Write o for the opposite leg, a for the adjacent leg, and h for the hypotenuse. The adjacent leg is the side touching θ **other than** the hypotenuse. Choosing the other acute angle swaps o and a; h stays the same.

> **Definitions — sine, cosine and tangent of an acute angle.** For 0° < θ < 90°, define $\sin\theta=o/h$, $\cos\theta=a/h$, and $\tan\theta=o/a$. Read these as “sine theta”, “cosine theta” and “tangent theta”. They are ratios, so have no length unit. The letters sin, cos and tan name functions, not three variables multiplied together.

### Theorem T-T01-01 — the ratios depend only on the angle

Any two right triangles with acute angle θ have equal angle triples, so AA makes them similar. Their corresponding sides have a common scale factor k > 0. Dividing ko by kh or ka cancels k. Thus all three ratios are independent of triangle size. This justifies their definitions as properties of θ.

![A right triangle labels its opposite leg, adjacent leg and hypotenuse relative to theta.](../../diagrams/trigonometry/01-ratios.svg)

*Figure 1. Opposite and adjacent refer to the selected angle. Schematic.*

For a 3–4–5 triangle, choosing θ opposite the 3 gives **sin θ = 3/5, cos θ = 4/5, tan θ = 3/4**. Scaling to 6–8–10 changes none of them. The memory aid SOH–CAH–TOA records these definitions, after the geometry has identified the sides.

![Two similar right triangles show identical ratios at different sizes.](../../diagrams/trigonometry/01-similarity.svg)

*Figure 2. Scaling every side by 2 preserves each ratio. Schematic.*

### Theorem T-T01-02 — quotient and complementary-angle relations

Dividing the definitions gives **tan θ = sin θ/cos θ**, since cos θ > 0. If φ = 90° − θ is the other acute angle, opposite and adjacent swap, giving **sin φ = cos θ**, **cos φ = sin θ**, and **tan φ = 1/tan θ**. These are geometric consequences, not extra calculator rules.

![Switching the chosen acute angle swaps the leg labels while preserving the hypotenuse.](../../diagrams/trigonometry/01-complements.svg)

*Figure 3. θ + φ = 90°. The two acute angles do not generally have the same sine. Schematic.*

<a id="calculator-bridge"></a>
## 2. Calculator and function notation

> **Definitions — function, domain and range.** A function assigns exactly one output to each allowed input. Its **domain** is the set of allowed inputs; its **range** is the set of outputs it actually produces. In sin(θ), the parentheses group the input θ; they do not mean multiplication by θ.

Use **degree mode**, often marked DEG, for the degree angles in this book. Check **sin(30°) = 0.5** before calculating. A calculator in radian mode gives a different output for an unmarked input 30. T02 explains radians separately.

Retain full calculator values in intermediate work. Round the final answer to the requested precision, and report its unit. An answer such as 4.64 m does not make an inaccurately measured angle exact. Drawings supply no extra precision.

For acute θ, sine and cosine lie strictly between 0 and 1; tangent is positive and may exceed 1. These are quick checks. A hypotenuse cannot be shorter than either leg.

### Worked example 1 — choose and rearrange a ratio

A right triangle has hypotenuse 12 cm and acute angle 35°. Its opposite leg x satisfies **sin 35° = x/12**, so **x = 12 sin 35° ≈ 6.88 cm**. Its adjacent leg is **12 cos 35° ≈ 9.83 cm**. Use unrounded values to check that their squares sum to 144 cm². Choosing tangent would require a leg that was not initially supplied.

<a id="inverse-trig"></a>
## 3. Recover an acute angle

> **Definitions — inverse trigonometric readings.** For a permitted positive ratio, arcsin, arccos and arctan return the acute angle whose sine, cosine or tangent equals it. Calculators commonly write these as sin⁻¹, cos⁻¹ and tan⁻¹. Here the superscript −1 means **inverse function**, not reciprocal: sin⁻¹(0.6) asks for an angle, while 1/sin θ asks for a number.

Why is the acute answer unique? With adjacent leg fixed at 1, increasing the opening θ makes its opposite leg t increase, by the order of rays meeting that vertical line. Then tan θ = t increases, cos θ = 1/√(1 + t²) decreases, and sin²θ = t²/(1 + t²) = 1 − 1/(1 + t²) increases. Positive square roots preserve order. Thus each ratio is one-to-one on the acute interval. Every positive t gives such a ray; every sine/cosine value between 0 and 1 gives a right triangle with hypotenuse 1. Existence and uniqueness both hold. T02 states the standard broader principal ranges.

### Worked example 2 — find an angle from two legs

Opposite = 7 cm and adjacent = 10 cm. Thus **tan θ = 7/10**, giving **θ = arctan(0.7) ≈ 34.99°**. The other acute angle is **55.01°**. Do not take arctan(10/7) unless you intend to find that other angle.

![A right triangle with legs ten and seven illustrates angle recovery by inverse tangent.](../../diagrams/trigonometry/01-inverse.svg)

*Figure 4. The inverse function recovers an angle, not a reciprocal length. Schematic.*

<a id="right-triangle-applications"></a>
## 4. Applications need a geometric model

### Worked example 3 — a ladder

A straight 5 m ladder makes 68° with level ground against a vertical wall. The model is a right triangle with ladder as hypotenuse. Height = **5 sin 68° ≈ 4.64 m**; horizontal base distance = **5 cos 68° ≈ 1.87 m**.

![A ladder forms the hypotenuse between level ground and a vertical wall.](../../diagrams/trigonometry/01-ladder.svg)

*Figure 5. The 68° angle is at the ground, not at the wall. Schematic.*

### Worked example 4 — include the observer's height

From an eye 1.6 m above level ground, the angle to a tower top is 32° above horizontal. The observer is horizontally 20 m from the tower's vertical line. The rise **above the eye** is **20 tan 32° ≈ 12.50 m**. The tower height is **1.6 + 20 tan 32° ≈ 14.10 m**. Omitting 1.6 m solves a different height problem.

![The observer's eye-level horizontal separates the trigonometric rise from the tower's total height.](../../diagrams/trigonometry/01-eye-height.svg)

*Figure 6. A horizontal reference line and a vertical tower are modelling premises. Schematic.*

## 5. Exercises

Use degree mode; round requested lengths to two decimals and angles to two decimals. Keep exact ratios as fractions when possible. [Solutions](../../solutions/trigonometry/01-right-triangle-trigonometry.md) include reasons.

1. A 5–12–13 right triangle has θ opposite the 5. Find sin θ, cos θ and tan θ.
2. For the other acute angle in Exercise 1, give the three ratios.
3. Scale a 3–4–5 triangle by 7. List its lengths and show that its three ratios stay unchanged.
4. Hypotenuse 15 cm, angle 28°: find opposite and adjacent legs.
5. Adjacent leg 9 cm, angle 41°: find the opposite leg and hypotenuse.
6. Opposite leg 8 cm, angle 52°: find the adjacent leg and hypotenuse.
7. Legs opposite/adjacent to θ are 6 and 11 cm. Find θ.
8. A leg opposite θ is 9 cm and the hypotenuse 15 cm. Find θ and the other acute angle.
9. A right triangle has sin θ = 5/13. Find cos θ and tan θ without a calculator.
10. Explain why an acute angle cannot have cosine 1.2. Can its tangent be 1.2?
11. Explain the difference between sin⁻¹(0.5) and 1/sin 30°; evaluate both.
12. Prove sin(90° − θ) = cos θ from one right triangle.
13. Prove tan θ = sin θ/cos θ, stating the denominator restriction.
14. A 6 m ladder makes 70° with level ground against a vertical wall. Find its height and base distance in the right-triangle model.
15. A ramp rises 0.9 m over a horizontal run of 7.5 m. Find its angle and sloping length.
16. Eye height 1.7 m, horizontal tower distance 25 m, elevation angle 38°. Find the tower height under level-ground and vertical-tower assumptions.
17. A learner uses sin 40° = hypotenuse/adjacent. Identify both side-selection errors and state the correct sine definition.
18. Why should both legs in Worked example 1 be calculated from full precision before testing Pythagoras?
19. A non-degenerate right triangle has two equal legs. Find its acute angles and all three ratios at either one, giving exact roots.
20. **Optional challenge.** Explain why sine is strictly increasing for acute angles using a fixed adjacent leg 1 and the expression t²/(1 + t²). Explain why this supports a unique inverse reading.

## 6. Recap and exit check

Ratios come from AA similarity; opposite/adjacent depend on the selected angle. Choose a ratio with the available sides, rearrange first, then calculate. **[Inverse readings](#3-recover-an-acute-angle)** recover angles and require a stated range. A physical application also needs a right-triangle model and explicit height references.

E1. Opposite/adjacent = 3/4: which function gives the ratio?  
E2. Hypotenuse 10, θ = 30°: find the opposite leg.  
E3. Which mode is required for degree inputs?  
E4. Does sin⁻¹ mean 1/sin here?

[Exit answers](../../solutions/trigonometry/01-right-triangle-trigonometry.md#exit-check) · [Next: unit-circle definitions](02-unit-circle-and-directed-angles.md)
