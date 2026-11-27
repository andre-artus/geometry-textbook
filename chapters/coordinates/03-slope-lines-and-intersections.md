# K03 — Slope, straight lines and intersections

[Previous: distance and midpoint](02-distance-and-midpoint.md) · [Home](../../README.md) · [Theorems](../../reference/theorems.md) · [Solutions](../../solutions/coordinates/03-slope-lines-and-intersections.md)

**Place in the book:** Part VII, coordinates and analytic geometry.  
**Prerequisites:** [K01–K02's calibrated coordinates and distance formula](02-distance-and-midpoint.md), [S01's dilation properties](../similarity/01-similarity-and-enlargement.md#theorem-t-s01-01--a-positive-dilation-scales-every-distance-by-k-and-preserves-angles), [X01's half-turns](../transformations/01-isometries.md#4-rotation-centre-turn-size-and-sense), [M02's Pythagorean theorem and converse](../measurement/02-pythagoras-and-its-converse.md), and [C05's unique perpendicular foot](../congruence/05-why-constructions-work-and-loci.md#4-prove-the-perpendicular-procedures-and-uniqueness-of-a-foot). An algebra refresher for linear equations is included.\
**You will learn to:** justify a constant slope, derive line equations, test parallelism/perpendicularity, and solve or classify line intersections with all vertical/horizontal exceptions explicit.

**CAPS reference:** slope/intercepts of linear graphs, coordinate gradient tests, and equations through points have separate Grade 9–11 treatments. See the [source notes](../../reference/caps-cross-reference.md#slopes-line-equations-and-analytic-circle-geometry). The book's proof order follows its own prerequisites.

Suggested sessions: Sections 1–3 for slope/equations, Sections 4–5 for geometric tests, and Section 6 for systems. No trigonometric definition of slope is needed here.

## Diagnostic — choose your route

1. What are the horizontal and vertical changes from (−2, 1) to (4, 4)?
2. May a quotient have denominator zero?
3. If two equations describe the same line, do they have just one common point?

**Answers:** 6 and 3; no; no, every point on that line is common. If secure, study the proofs and exceptional cases, then attempt Exercises 9–24.

<a id="slope"></a>
## 1. Slope is a ratio of signed changes

> **Definition — slope or gradient.** For distinct points A(x₁, y₁), B(x₂, y₂) with x₁ ≠ x₂, their joining line has slope
>
> $$m=\frac{y_2-y_1}{x_2-x_1}=\frac{\Delta y}{\Delta x}.$$

Use one consistent endpoint order in both differences. Reversing both signs leaves the quotient unchanged. With our common length unit, slope is dimensionless: it is not a length or an angle measured in degrees. A positive slope rises as x increases; a negative one falls. A horizontal line has slope 0. A **vertical line has undefined slope**, because its non-zero vertical change would be divided by zero. Two coincident points give 0/0 and do not determine a unique line at all.

### Theorem T-K03-01 — the choice of two points does not change a non-vertical line's slope

Fix A and another point B on a non-vertical line. Measure coordinate changes on the horizontal and vertical lines through A, which stay fixed as sets under dilations and half-turns about A. For any other P on the original line, a positive dilation about A takes B to P if they are on the same ray; a half-turn followed by a positive dilation does so if they are on opposite rays. The perpendicular projection distances scale in the same way, by S01's angle and distance properties. Consequently both signed coordinate changes from A are multiplied by the same non-zero factor t: positive on the first ray and negative on the opposite ray. Their quotient stays Δy/Δx. The horizontal case has zero numerator throughout. No other point of a non-vertical line has A's x-coordinate, since that would give two intersections with the vertical line through A.

To compare a pair not containing A, subtract its two coordinate-change equations from A. The same constant m gives y₂ − y₁ = m(x₂ − x₁), so its quotient is m too. Thus the definition belongs to the line, not just to one chosen triangle on it.

![Two right step triangles on one line have signed changes six and three, then four and two, giving the same slope one-half.](../../diagrams/coordinates/03-slope-triangles.svg)

*Figure 1. A(−2, 1), B(4, 4), C(8, 6) give slopes 3/6 = 2/4 = 1/2. The coordinate axes use equal units; schematic.*

<a id="linear-algebra-bridge"></a>
## 2. Algebra needed for line equations

An equation is unchanged in meaning when the same addition/subtraction is applied to both sides, or both sides are multiplied/divided by the same non-zero number. Expanding uses the distributive law: a(u + v) = au + av. For example,

$$2(y-1)=x+2\ \Longleftrightarrow\ 2y-2=x+2
\ \Longleftrightarrow\ y=\tfrac12x+2.$$

The double arrow here means equivalent conditions: every solution of either equation solves the other. Substitution means replacing a variable with a known equal expression, keeping parentheses around that expression. Elimination means adding suitable multiples of equations so a variable cancels; a worked example follows in Section 6.

One expansion needed in our perpendicularity proof is

$$(u-v)^2=(u-v)(u-v)=u^2-2uv+v^2.$$

It is not u² − v². A squared bracket squares its whole contents.

<a id="line-equations"></a>
## 3. Equations describe every point on a line

### Theorem T-K03-02 — point-slope, slope-intercept and general forms

For a non-vertical line through A(a, b) with slope m, every point satisfies

$$\boxed{y-b=m(x-a)}\quad\text{(point-slope form).}$$

For a point other than A this is the slope equality rearranged; A also satisfies it. Conversely, for every chosen x, its vertical line meets the given non-vertical line once. The slope equality forces that intersection's y-coordinate to be b + m(x − a), so there are no additional points in the equation's graph.

Expanding gives **y = mx + c**, where **c = b − ma**. This is slope-intercept form. The symbol c names the y-intercept value; some texts use b for that value instead. Here b was the supplied point's y-coordinate, so distinguish those local roles.

### Intercepts

> **Definitions — intercepts.** An x-intercept is a point where a graph meets the x-axis, found by setting y = 0. A y-intercept meets the y-axis, found by setting x = 0. We sometimes name its coordinate along that axis as the intercept value, which can be zero.

A vertical line is **x = a**, not y = mx + c with an infinite m. A horizontal line is **y = b**. The general linear form **ax + by = d**, with a and b **not both zero**, covers both cases: if b ≠ 0, rearrange to y = −(a/b)x + d/b; if b = 0, then x = d/a. In this general-form notation a and b are coefficients, not the earlier point's coordinates. Multiplying the equation by a non-zero constant describes the same line. If a = b = 0, the condition is either the whole plane (d = 0) or empty (d ≠ 0), not a line.

### Worked example 1 — from two points to a whole line

Through A(−2, 1), B(4, 4), m = 3/6 = 1/2. Hence y − 1 = (1/2)(x + 2), or **y = x/2 + 2**. Check both supplied pairs. Its intercepts are **(0, 2)** and **(−4, 0)**. C(8, 6) satisfies the equation; (8, 5) does not.

![A line of slope one-half crosses the axes at minus four comma zero and zero comma two; a vertical and a horizontal example show the exceptional forms.](../../diagrams/coordinates/03-line-forms.svg)

*Figure 2. A non-vertical line has one y-intercept, but a vertical line may miss the y-axis entirely. The axes themselves are coincident-axis exceptions. Schematic.*

The line y = 2x meets both axes at the **same point O**; its two intercept calculations do not provide two distinct plotting points. The line x = 3 has no y-intercept, while x = 0 is the y-axis itself and contains every point of that axis. Similarly, y = −2 misses the x-axis, while y = 0 is that axis.

<a id="parallel-slope-test"></a>
## 4. Parallel means distinct and non-intersecting

### Theorem T-K03-03 — parallel and coincident line tests

For non-vertical lines y = m₁x + c₁ and y = m₂x + c₂:

- If m₁ = m₂ and c₁ ≠ c₂, no point can satisfy both, so the distinct lines are **parallel**.
- If both m and c agree, they are the **same line**.
- If m₁ ≠ m₂, equating the expressions gives one real x = (c₂ − c₁)/(m₁ − m₂), then one y. They therefore intersect and cannot be parallel.

This proves the converse too: distinct non-vertical parallel lines must have equal slopes. Distinct vertical lines x = a and x = b are parallel; equal a and b give one line. A vertical and a non-vertical line always meet, since its fixed x can be substituted into the other equation.

### Worked example 2 — equal slopes need a distinctness check

y = 2x + 1 and y = 2x − 3 are parallel. But 2x + y = 4 and 4x + 2y = 8 are equivalent equations for one line, not two distinct parallel lines. Their common slope is −2 and their common y-intercept is 4.

![Two lines of slope two with different intercepts are parallel; a repeated equation for one of them is shown as the same geometric line.](../../diagrams/coordinates/03-parallel-lines.svg)

*Figure 3. The drawing distinguishes two actual lines from several algebraic descriptions of a single line. Schematic.*

<a id="perpendicular-slope-test"></a>
## 5. Prove the perpendicular slope test without trigonometry

### Theorem T-K03-04 — product −1, with vertical/horizontal cases

**Two non-vertical lines are perpendicular exactly when m₁m₂ = −1.** Translate their intersection to a local origin O without changing coordinate differences or slopes. Choose U(1, m₁) and V(1, m₂) on the two lines in this local frame. K02 gives

$$OU^2=1+m_1^2,\quad OV^2=1+m_2^2,\quad UV^2=(m_1-m_2)^2.$$

If the lines are perpendicular, Pythagoras in OUV gives UV² = OU² + OV². Expanding and cancelling gives −2m₁m₂ = 2, hence the product −1. Conversely, product −1 makes the slopes different, so an intersection exists. The same algebra yields UV² = OU² + OV²; **M02's converse** proves the right angle at O. The triangle is non-degenerate because the slopes differ. Thus the test is not merely an observed pattern in a few slopes.

A vertical line is perpendicular exactly to horizontal lines, by uniqueness of the perpendicular through the intersection. Those cases are handled directly, not by inserting an undefined slope into a product. In particular, a horizontal line's zero slope has no finite negative reciprocal.

![Two non-vertical lines through O have slopes two and minus one-half; points one unit to the right give the triangle used in the Pythagorean proof.](../../diagrams/coordinates/03-perpendicular-proof.svg)

*Figure 4. U(1, 2), V(1, −1/2) illustrate the general argument. Their squared distances are 5, 5/4 and 25/4, satisfying Pythagoras at O. Schematic.*

### Worked example 3 — construct a perpendicular equation

Through P(2, −1), perpendicular to ℓ: y = 2x + 1, choose slope −1/2. The required line is y + 1 = −(1/2)(x − 2), or **y = −x/2**. It passes through P and has the required product −1. A line through (1, 4) perpendicular to x = 3 would instead be **y = 4**.

<a id="line-intersections"></a>
## 6. Solve simultaneous equations and check both

> **Definition — simultaneous solution.** A common solution satisfies all the given equations at once. For two line equations it is a common point of the two graphs.

### Worked example 4 — substitution

Solve y = 2x + 1 and y = −x + 7. Equate the expressions: 2x + 1 = −x + 7, so 3x = 6 and x = 2. Then y = 5. Check: 2(2) + 1 = 5 and −2 + 7 = 5. The intersection is **(2, 5)**.

### Worked example 5 — elimination

Solve 2x + y = 7 and x − y = 2. Adding the equations eliminates y: 3x = 9, hence x = 3. Substitution gives y = 1. Checking both originals gives 7 and 2 as required. Thus the intersection is **(3, 1)**. Recovering y after elimination is essential; x alone is not the point.

### Theorem T-K03-05 — one, none or infinitely many common points

The cases of T-K03-03 show that two genuine straight lines have exactly one intersection, no intersection when distinct and parallel, or infinitely many common points when coincident. In an elimination calculation, **0 = a non-zero number** signals inconsistency, while **0 = 0** leaves the remaining original line condition; it does not mean every point of the plane solves the pair. A vertical-line equation can be substituted directly, so the classification includes those cases too.

![Three panels contrast intersecting, distinct parallel and coincident lines, corresponding to one, no and infinitely many common solutions.](../../diagrams/coordinates/03-intersection-cases.svg)

*Figure 5. Coincident equations still restrict their common points to the original line. Schematic.*

### Worked example 6 — find a perpendicular foot by solving two lines

For P(2, −1) and ℓ: y = 2x + 1, the perpendicular through P is y = −x/2. Solving gives **H(−2/5, 1/5)**. H satisfies both equations; the lines are perpendicular, so it is the unique foot. K02 gives

$$PH=\sqrt{(12/5)^2+(-6/5)^2}=\frac{6\sqrt5}{5}\text{ units}.$$

![A point and its perpendicular foot on a line are located by the intersection of the original line and the perpendicular through that point.](../../diagrams/coordinates/03-perpendicular-foot.svg)

*Figure 6. The distance is justified by a proved perpendicular and the distance formula. It is not a vertical coordinate difference. Schematic.*

## 7. Exercises

Treat all coordinates as using one calibrated length unit. [Full solutions](../../solutions/coordinates/03-slope-lines-and-intersections.md) include exceptional cases and verification.

1. Find the slope through (−2, 1) and (4, 4).
2. Reverse both endpoints in Exercise 1. Show the two changed signs and the same quotient.
3. Find the slope through (−1, 4) and (3, −4). Describe the direction as x increases.
4. Compare the pairs (2, 3), (7, 3); (2, −1), (2, 5); and two copies of (2, −1). State what line/slope information each gives.
5. Explain why two different point pairs on one non-vertical line give the same slope, including points on opposite rays from a chosen anchor.
6. Find the equation through (−2, 1) and (4, 4) in point-slope and slope-intercept forms. Check both points.
7. Find the line through (3, −1) with slope −2.
8. Find the vertical and horizontal lines through (3, −1).
9. Rewrite 3x + 2y = 8 in slope-intercept form. Find both intercept points.
10. Why do the two intercept calculations for y = 2x fail to give two different plotting points? Supply a second point.
11. Test (8, 6) and (8, 5) against the line from Exercise 6.
12. Classify y = 2x + 1 versus y = 2x − 3, and separately 2x + y = 4 versus 4x + 2y = 8.
13. Test perpendicularity for slopes 2 and −1/2, then for 1/2 and −1/2. State why opposite signs alone are insufficient.
14. Find the perpendicular through (2, −1) to y = 2x + 1.
15. Through (1, 4), find the perpendicular to x = 3 and, in a separate problem, to y = −2.
16. Solve y = 2x + 1 with y = −x + 7 by substitution. Check both equations.
17. Solve 2x + y = 7 with x − y = 2 by elimination and check.
18. Classify/solve: y = 2x − 1 with y = 2x + 4; 3x + 2y = 6 with 6x + 4y = 12; x = −2 with y = x + 3.
19. Derive the unique-intersection x formula for unequal finite slopes. Explain what changes when slopes agree.
20. Find the foot and perpendicular distance from P(2, −1) to y = 2x + 1.
21. Prove the product −1 perpendicularity test using U(1, m₁), V(1, m₂), Pythagoras and its converse. Include the missing vertical/horizontal case separately.
22. Show that (1, −2), (1, 3), (1, 8) are collinear without dividing by zero.
23. What sets satisfy 0x + 0y = 0 and 0x + 0y = 5? Why are these not genuine general-form line equations?
24. **Optional challenge.** For ax + by = d, with a and b not both zero, and P(x₀, y₀), put t = (ax₀ + by₀ − d)/(a² + b²). Show H(x₀ − ta, y₀ − tb) is the perpendicular foot and derive distance |ax₀ + by₀ − d|/√(a² + b²). Include a = 0 or b = 0 cases. This formula is optional; the earlier foot method remains sufficient.

## 8. Recap and exit check

Slope uses a consistent ratio of signed changes. Point-slope and general linear equations describe entire lines. Equal finite slopes need a distinctness check; product −1 handles perpendicular non-vertical lines, with axis-parallel cases separate. Simultaneous equations describe common points, and every proposed point should satisfy both originals.

E1. Find the slope through (−1, 2), (3, 4).  
E2. Give the line through (2, 5) parallel to y = 3x + 1.  
E3. What slope is perpendicular to −2, and what line direction is perpendicular to a vertical line?  
E4. Solve x = 2 with 3x + y = 10.

[Exit answers](../../solutions/coordinates/03-slope-lines-and-intersections.md#exit-check) · [Next: circle equations](04-circle-equations.md)
