# T02 — Unit circle and directed angles

[Previous: right-triangle trigonometry](01-right-triangle-trigonometry.md) · [Home](../../README.md) · [Solutions](../../solutions/trigonometry/02-unit-circle-and-directed-angles.md)

**Place:** Part IX. **Prerequisites:** [T01 ratios and inverses](01-right-triangle-trigonometry.md), [K01 signed coordinates](../coordinates/01-the-cartesian-plane.md), [K04 circle equations](../coordinates/04-circle-equations.md); [M03 arc length](../measurement/03-measuring-circles.md#4-arcs-and-sectors) for the optional radian bridge.\
**Goals:** extend ratios to all directed angles, determine signs and axis values, use reference angles and principal inverses, and find all solutions in a stated interval.

**CAPS reference:** extension to angles from 0° to 360° has a Grade 10 treatment. Broader turns and the optional radian bridge are distinguished in the [notes](../../reference/caps-cross-reference.md#trigonometry-separately-scoped-treatments).

## Diagnostic

1. What signs do x and y have in quadrant II? 2. Does 390° make the same turn as 30°, or merely end in the same direction? 3. Can division by zero define tangent?

**Answers:** x negative, y positive; the terminal direction is the same, but the full turns differ; no. Read the axis cases and inverse ranges even if quadrants are familiar.

<a id="standard-position"></a>
## 1. Directed turns and a unit circle

> **Definitions — standard position, terminal ray and coterminal angles.** An angle is in standard position when its vertex is O and its initial ray is the positive x-axis. Positive turns are counterclockwise; negative turns are clockwise. The ending ray is the terminal ray. Angles differing by a whole number of full turns are coterminal: θ and θ + 360°n, where n is any integer, have the same terminal ray.

> **Definition — unit circle.** The circle centred at O with radius 1 in the chosen length unit is the unit circle. Its equation is x² + y² = 1.

Every terminal ray meets this circle once. If that point is P(x, y), define **cos θ = x**, **sin θ = y**, and **tan θ = y/x when x ≠ 0**. In quadrant I these agree with T01's right-triangle ratios: the hypotenuse is 1. This is an extension of the old definitions, not a replacement that changes acute values.

![A directed angle from the positive x-axis reaches a point whose coordinates are cosine and sine.](../../diagrams/trigonometry/02-unit-circle.svg)

*Figure 1. The coordinate order is (cos θ, sin θ). Equal display scales; schematic.*

### Theorem T-T02-01 — ratios from any point on the terminal ray

If Q(x, y) ≠ O lies on that ray and r = √(x² + y²) > 0, positive dilation by 1/r sends it to the unit circle at (x/r, y/r). Therefore **cos θ = x/r, sin θ = y/r, tan θ = y/x** when x ≠ 0. The positive radius r does not acquire a negative sign in another quadrant.

Square brackets include an interval endpoint; a parenthesis excludes it. Thus [0°, 360°) includes 0° but excludes 360°.

### Worked example 1 — signed coordinates

Q(−3, 4) gives r = 5, hence **cos θ = −3/5, sin θ = 4/5, tan θ = −4/3**. The ray is in quadrant II, not quadrant IV. With α = arctan(4/3) ≈ 53.13°, θ in [0°, 360°) is **180° − α ≈ 126.87°**.

<a id="reference-angle"></a>
## 2. Signs, reference angles and axes

> **Definition — reference angle.** For a terminal ray not on an axis, its reference angle α is the acute opening between that ray and the nearest direction along the x-axis. Axial angles are handled separately; we do not call a 90° opening acute.

For θ between 0° and 360° and off the axes:

| Quadrant | Reference α | sin θ | cos θ | tan θ |
| --- | --- | --- | --- | --- |
| I | θ | + | + | + |
| II | 180° − θ | + | − | − |
| III | θ − 180° | − | − | + |
| IV | 360° − θ | − | + | − |

The signs follow from x, y and y/x. The magnitudes follow from the right triangle formed with the x-axis, whose leg lengths are |x| and |y|.

![Four terminal points with the same reference angle illustrate the coordinate and ratio signs.](../../diagrams/trigonometry/02-quadrants.svg)

*Figure 2. Reflection changes coordinate signs while preserving absolute leg lengths. Schematic.*

The axis values come directly from the four unit-circle points:

| θ | Point | sin θ | cos θ | tan θ |
| --- | --- | --- | --- | --- |
| 0° | (1, 0) | 0 | 1 | 0 |
| 90° | (0, 1) | 1 | 0 | undefined |
| 180° | (−1, 0) | 0 | −1 | 0 |
| 270° | (0, −1) | −1 | 0 | undefined |
| 360° | (1, 0) | 0 | 1 | 0 |

![The four unit-circle axis points determine boundary values and undefined tangents.](../../diagrams/trigonometry/02-axis-values.svg)

*Figure 3. “Undefined” is not zero and not an infinite real value. Equal display scales; schematic.*

<a id="periods-symmetry"></a>
## 3. Repeated turns and reflection

### Theorem T-T02-02 — periodic and sign-change rules

A full turn returns to the same unit-circle point, giving **sin(θ + 360°n) = sin θ** and **cos(θ + 360°n) = cos θ**. A half-turn negates both coordinates, so **sin(θ + 180°) = −sin θ**, **cos(θ + 180°) = −cos θ** and **tan(θ + 180°) = tan θ**, wherever tangent is defined. Reflection across the x-axis gives **sin(−θ) = −sin θ**, **cos(−θ) = cos θ**, and **tan(−θ) = −tan θ** on its domain.

> **Definition — period.** A positive number T is a period when adding T to an input leaves the function's value unchanged throughout its domain, with the shifted input also in the domain. Sine and cosine repeat every 360°; tangent repeats every 180°.

These are their least positive periods too: cosine returns to 1 only at full turns. A sine period must take 0° to a zero at a multiple of 180°, and preserving its value at 90° excludes odd half-turns. A tangent period must take its zero at 0° to a zero at a multiple of 180°; 180° works. Tangent is undefined at **90° + 180°n**; sine and cosine are defined for every real degree angle.

![A positive turn greater than one revolution and a negative turn can share the same terminal direction.](../../diagrams/trigonometry/02-coterminal.svg)

*Figure 4. 390° and −330° are coterminal with 30°. The functions use the terminal point; the directed turns themselves differ. Schematic.*

### Worked example 2 — reduce the turn before finding the quadrant

765° = 720° + 45°, so its terminal ray is that of 45° in quadrant I. −210° + 360° = 150°, putting its ray in quadrant II. The sine is positive in both examples, but cosine is negative only for the second.

<a id="principal-inverses"></a>
## 4. An inverse reading is one answer, not all answers

The standard **principal ranges** are **arcsin: [−90°, 90°]**, **arccos: [0°, 180°]**, **arctan: (−90°, 90°)**. The input domains are respectively [−1, 1], [−1, 1], and all real numbers. These restrictions make each inverse single-valued; a full circle usually gives more than one angle with the same ratio.

### Worked example 3 — all angles in an interval

Solve sin θ = 0.6 for **0° ≤ θ < 360°**. The principal acute reading is α = arcsin 0.6 ≈ 36.87°. Sine is positive in I and II, so the answers are **36.87° and 143.13°** to two decimals. The second is 180° − α, not 180° + α.

For sin θ = −0.6 the principal inverse is −36.87°, but the interval requires **216.87° and 323.13°**. For all real angles, add 360°n to each branch. When the sine value is ±1 the two branches coincide; when it is 0 use the axis table and the specified endpoint convention. In [0°, 360°), 360° is excluded, while in [0°, 360°] it is included.

![A horizontal line cuts the unit circle at two points sharing a sine value.](../../diagrams/trigonometry/02-two-solutions.svg)

*Figure 5. A sine value fixes a height, not a unique terminal point. Schematic.*

<a id="inclination"></a>
## 5. Line inclination and an optional radian bridge

> **Definition — inclination of a line.** Choose the angle θ in [0°, 180°) from the positive x-axis to a direction along the line. For a non-vertical line its slope is **m = tan θ**, because a parallel ray from O has signed rise/run y/x. Vertical lines have inclination 90° and undefined slope; horizontal lines have inclination 0°.

### Worked example 4 — a negative slope

For m = −0.75, a calculator gives arctan(−0.75) ≈ −36.87°. That is outside the inclination range, so choose **θ = 180° − 36.87° = 143.13°**. Adding 180° preserves tangent. Inclination and a clockwise directed angle are different conventions.

![A line of negative slope has an obtuse inclination in the required half-turn range.](../../diagrams/trigonometry/02-inclination.svg)

*Figure 6. The parallel ray in quadrant II has x < 0, y > 0 and y/x < 0. Equal display scales; schematic.*

### Radians

**Optional bridge — radians.** Define a central angle's radian measure as arc length divided by radius: **θ_rad = L/r**. From M03, L = (θ_deg/360)2πr, giving **θ_rad = πθ_deg/180**. Thus π rad = 180° and a full turn is 2π rad. Radian inputs need RAD mode. No required exercise in this chapter mixes unmarked degree and radian inputs.

## 6. Exercises

Use 0° ≤ θ < 360° when an interval is specified; give approximate angles to two decimals. [Full solutions](../../solutions/trigonometry/02-unit-circle-and-directed-angles.md) identify every branch.

1. Give a coterminal angle in [0°, 360°) for 725°, −40° and −750°.
2. A terminal ray passes through (−5, 12). Find r and the three ratios.
3. Repeat for (−8, −15).
4. State the signs of sine, cosine and tangent at 215° and at 310°.
5. Find the reference angles for 130°, 205° and 345°.
6. Give sin 270°, cos 180°, tan 360° and tan 90°.
7. Explain why a radius r = √(x² + y²) is positive even in quadrant III.
8. Use reflection to prove the negative-angle sine and cosine rules.
9. Use a half-turn to prove tangent has period 180°, including the denominator restriction.
10. Solve sin θ = 0.6 in the stated interval.
11. Solve cos θ = −0.8 in the stated interval.
12. Solve tan θ = −4/3 in the stated interval.
13. Solve sin θ = −1 and cos θ = 1 in the stated interval.
14. List all solutions of sin θ = 0 in [0°, 360°], then explain the change for [0°, 360°).
15. Give all real degree solutions of tan θ = 1, using an integer n.
16. Find the inclination of a line with slope −2 and of a vertical line.
17. Explain why arccos(cos 250°) gives 110°, not 250°.
18. A unit-circle point has x = −0.6. Find all possible y and explain what extra information selects one.
19. **Proof.** Explain why the least positive period of sine is 360°, using its zeros and its value at 90°.
20. **Optional radian bridge.** Convert 2π/3 rad to degrees. A radius-6 circle has an arc of length 9 in the same length unit; find its central angle in radians and degrees.

## 7. Recap and exit check

The unit-circle point is **(cos θ, sin θ)**. Signs come from coordinates, and tangent requires a non-zero x-coordinate. **[Reference angles](#2-signs-reference-angles-and-axes)** find magnitudes; quadrants select signs. A principal inverse gives one restricted reading; interval solutions need all branches and endpoint checks.

E1. In quadrant II, what is the sign of tangent?  
E2. Is tangent defined at 270°?  
E3. If α is acute and sin α = 0.6, name the second positive half-turn solution.  
E4. What is the unit-circle coordinate order?

[Exit answers](../../solutions/trigonometry/02-unit-circle-and-directed-angles.md#exit-check). [Next: exact values and identities](03-exact-values-and-identities.md).
