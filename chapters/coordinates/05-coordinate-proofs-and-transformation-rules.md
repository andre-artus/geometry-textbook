# K05 — Coordinate proofs and transformation rules

[Previous: circle equations](04-circle-equations.md) · [Home](../../README.md) · [Theorems](../../reference/theorems.md) · [Solutions](../../solutions/coordinates/05-coordinate-proofs-and-transformation-rules.md)

**Place in the book:** Part VII, coordinates and analytic geometry.  
**Prerequisites:** [K01–K04's coordinate model and analytic tests](04-circle-equations.md), [X01–X03's geometric motion and similarity rules](../transformations/03-similarity-transformations.md), [C03's parallelogram properties](../congruence/03-triangle-and-quadrilateral-proofs.md), and [S01's dilation proof](../similarity/01-similarity-and-enlargement.md#theorem-t-s01-01--a-positive-dilation-scales-every-distance-by-k-and-preserves-angles). The midpoint and centroid results of [S03](../similarity/03-midpoints-medians-and-right-triangles.md) provide comparison proofs.\
**You will learn to:** choose general coordinates without assuming the conclusion, derive motion formulas from geometry, prove segment/centroid relationships and find image equations by inverse substitution.

**CAPS reference:** coordinate axis motions and reflection in y = x have separately mapped Grade 8 and Grade 9 treatments. The arbitrary-centre formulas, dependency audit and proof workshop have no single assigned introduction grade. See the [source notes](../../reference/caps-cross-reference.md#coordinate-transformations-and-proof-workshop).

Suggested sessions: Sections 1–3 for frames and rigid motions, Sections 4–6 for division and general proofs, then Section 7 for image equations. Right-angle rotation rules are derived here. [T03 now derives arbitrary-angle coordinate rotations](../trigonometry/03-exact-values-and-identities.md#5-double-angles-and-equations) from the trigonometric identities.

## Diagnostic — choose your route

1. May every triangle be placed with A(0, 0), B(6, 0), C(3, 4) without changing its shape?
2. What information besides “90°” is needed to specify a rotation?
3. If x′ = x + 3, what expression gives the original x in terms of x′?

**Answers:** no, that chooses one particular isosceles triangle; centre and turn sense; x = x′ − 3. If secure, read the derivations and proof-dependency notes, then attempt Exercises 13–24.

<a id="coordinate-choices"></a>
## 1. Choose a frame, not extra geometry

> **Definition — parameter in a coordinate proof.** A parameter is a number left free to describe a family of figures, subject to stated restrictions. A general proof must work for every allowed value, not just the values used to draw one example.

For any non-degenerate triangle ABC, choose A as origin, put AB along the positive x-axis and choose the positive y side toward C. We can write

$$A(0,0),\qquad B(2b,0),\qquad C(2u,2v),\qquad b>0,\ v>0,\ u\text{ any real number}.$$

The factors 2 simplify midpoint arithmetic; b, u and v still vary freely. C can project left of A or beyond B, so do not assume 0 ≤ u ≤ b. The chosen origin and axes describe the original geometry; they do not force an altitude to be a median or two sides to be equal. Changing a length unit changes numerical measurements consistently. If a problem fixes units, retain that conversion rather than silently replacing given centimetres with a convenient scale.

Translations, rotations and reflections preserve the undirected length/angle properties used in these proofs. If a problem specifies clockwise sense or handedness, retain its orientation information when choosing the frame.

![A triangle has a horizontal base from zero to six and its third vertex at minus four comma four; its general parameters allow the apex projection outside the base.](../../diagrams/coordinates/05-coordinate-choices.svg)

*Figure 1. Here b = 3, u = −2, v = 2. A general triangle proof must allow this case as well as an apex over the base. Schematic.*

<a id="elementary-coordinate-rules"></a>
## 2. Derive rigid-motion rules from their point definitions

Let P(x, y) have image P′(x′, y′). Primes mark **image coordinate values**, not derivatives. In a translation “by (a, b)”, the pair records signed horizontal/vertical **changes**; it is not a point position unless the original point is O.

### Theorem T-K05-01 — translation, axis-reflection and right-angle rotation rules

| Geometric rule | Image coordinates (x′, y′) |
| --- | --- |
| Translate by signed changes (a, b) | (x + a, y + b) |
| Reflect in the x-axis | (x, −y) |
| Reflect in the y-axis | (−x, y) |
| Rotate 90° CCW about O | (−y, x) |
| Rotate 90° CW about O | (y, −x) |
| Half-turn about O | (−x, −y) |

**[Translation](../transformations/01-isometries.md#2-translation-one-displacement-for-the-whole-plane):** for a non-zero translation, every joining segment has the same length and direction. Its projections on the coordinate directions therefore have the same signed changes a and b. Adding those changes gives the first rule, including a zero horizontal or vertical change. If both changes are zero, the translation is I and the coordinates remain (x, y).

**[Axis reflections](../transformations/01-isometries.md#3-reflection-one-specified-mirror-line):** for the x-axis, the perpendicular foot keeps x fixed while the equal distance on the other side negates y. Points on the mirror have y = 0 and stay fixed. The y-axis argument exchanges the roles.

**[Quarter-turn](../transformations/01-isometries.md#4-rotation-centre-turn-size-and-sense):** put H(x, 0) and K(0, y). A 90° CCW turn sends H to (0, x) and K to (−y, 0), because it turns the signed axis rays while preserving lengths. P is the intersection of the vertical through H and horizontal through K. Their images are the horizontal through (0, x) and vertical through (−y, 0), whose intersection is **(−y, x)**. This works for negative and zero coordinates too. Reverse the turn for the CW rule; two quarter-turns give the half-turn rule.

![A point and its axis projections rotate ninety degrees counterclockwise, swapping the roles of the horizontal and vertical coordinates with one sign reversal.](../../diagrams/coordinates/05-quarter-turn.svg)

*Figure 2. P(3, 2) becomes P′(−2, 3). The projection argument proves the rule for every P, not only this example. Equal display scales; schematic.*

### Change the centre by translations

To rotate about H(h, k), first subtract (h, k), apply the origin rule, then add (h, k). Thus

$$R_{H,90^\circ\mathrm{\ CCW}}:\quad (x,y)\mapsto\bigl(h-(y-k),\ k+(x-h)\bigr),$$

$$R_{H,180^\circ}:\quad (x,y)\mapsto(2h-x,\ 2k-y).$$

These are compositions of the geometric motions already justified in X01–X02. For H(1, −1), P(4, 1), subtract the centre to get (3, 2), turn CCW to (−2, 3), then add the centre: **P′(−1, 2)**. The half-turn instead gives **(−2, −3)**.

<a id="half-turn-midpoint-bridge"></a>
### Lemma L-K05-01 — another justification for midpoint coordinates

For distinct A(x₁, y₁), B(x₂, y₂), choose M at the two averages. The derived half-turn about M sends A to B. Its geometric definition puts A and B on opposite rays from M with equal radii, so M is their **actual segment midpoint**. This is an alternative derivation of K02's formula, using rigid-motion coordinate rules rather than S03's midpoint theorem. The proof does not use coordinate averages to establish the rotation rule in return.

<a id="mirror-coordinate-rules"></a>
## 3. Offset and diagonal mirrors

### Theorem T-K05-02 — further reflection rules

| Mirror | Image of (x, y) |
| --- | --- |
| x = h | (2h − x, y) |
| y = k | (x, 2k − y) |
| y = x | (y, x) |
| y = −x | (−y, −x) |

For a vertical or horizontal offset mirror, translate its position to the appropriate axis, reflect, then translate back. For y = x, the proposed pair (x, y), (y, x) has midpoint ((x + y)/2, (x + y)/2) on the mirror, by L-K05-01. If x ≠ y their joining slope is −1, perpendicular to the mirror's slope 1. Thus the geometric reflection rule identifies the image. When x = y the point stays fixed. For y = −x, the pair (x, y), (−y, −x) has midpoint on that mirror and joining slope 1 unless the point already lies on it; the same argument applies.

### Worked example 1 — a general mirror using its foot

Reflect P(4, 1) in ℓ: y = x + 1. The perpendicular through P is y = −x + 5. Their intersection is **H(2, 3)**, the foot. Since H is the midpoint of the joining segment, the coordinate averages give $x'=2x_H-x_P$ and $y'=2y_H-y_P$. Here the subscript names the point whose coordinate is used:

$$P'=\bigl(2(2)-4,\ 2(3)-1\bigr)=\boxed{(0,5)}.$$

The joining line is perpendicular to ℓ, and H bisects PP′, so this satisfies the original reflection definition. “Swap x and y” alone would reflect in y = x, a different mirror.

![A point four comma one reflects in y equals x plus one to zero comma five, with foot two comma three bisecting the perpendicular joining segment.](../../diagrams/coordinates/05-reflection-foot.svg)

*Figure 3. Find the correct foot before doubling its coordinates. The mirror is labelled ℓ in both the chapter and diagram. Schematic.*

<a id="dilation-coordinate-rule"></a>
## 4. Positive dilation, division and composition

### Theorem T-K05-03 — dilation and segment-fraction coordinates

To avoid confusing a centre coordinate k with a scale factor, write **λ**, read “lambda”, for the positive scale here. About O, a **[positive dilation](../similarity/01-similarity-and-enlargement.md#3-a-positive-dilation-has-a-centre-and-a-factor)** multiplies each signed axis position by λ; its preserved parallel directions then give image **(λx, λy)**. Translating a centre H(h, k) to O and back gives

$$\boxed{D_{H,\lambda}(x,y)=\bigl(h+\lambda(x-h),\ k+\lambda(y-k)\bigr)},\qquad\lambda>0.$$

The centre itself is fixed, the inverse has factor 1/λ, and λ = 1 gives I. A factor 0 would collapse the plane and is not one of our invertible similarity transformations. Negative scale factors remain outside the positive-dilation convention; a half-turn can be composed with a positive dilation when opposite rays are intended.

<a id="division-points"></a>
### Fraction point of a segment

> **Definition — fraction point of a segment.** For A ≠ B and 0 ≤ t ≤ 1, the point at fraction t of the way from A to B is the point on AB with AP = tAB. Values 0 and 1 give the endpoints.

For 0 < t ≤ 1 it is D(A, t)(B), so

$$\boxed{P=\bigl((1-t)x_A+t x_B,\ (1-t)y_A+t y_B\bigr)}.$$

For t = 0 use A directly. The positive centre-ray definition proves incidence and, for 0 < t < 1, interior position. The divided-part ratio is **AP : PB = t : (1 − t)**, not the whole fraction t itself.

### Worked example 2 — centre and fraction are part of the rule

Dilation of P(4, 1) about H(1, −1) by 2 gives **(7, 3)**; halving about the same H returns P. Separately, one-third of the way from A(−2, 1) to B(4, 7) gives **P(0, 3)**, with AP : PB = **1 : 2**.

![One panel doubles a point about an offset centre; another locates the one-third division point of a segment using its coordinate changes.](../../diagrams/coordinates/05-dilation-division.svg)

*Figure 4. The two panels are independent examples, each with equal axis units. Schematic.*

Composition still acts rightmost first. For T translating 3 units right and R a 90° CCW origin rotation, P(2, 1) gives **(R ∘ T)(P) = (−1, 5)** but **(T ∘ R)(P) = (2, 2)**. Follow intermediate coordinate pairs rather than only multiplying numerical scale factors.

<a id="midsegment-coordinate-proof"></a>
## 5. A general proof must retain all its parameter cases

### Worked proof 1 — midpoint segment, with a vertical exception

Use the general triangle frame from Section 1. Let D be the **[midpoint](../congruence/01-congruence-and-correspondence.md#midpoint)** of AB and E the midpoint of AC. L-K05-01 gives **D(b, 0)**, **E(u, v)**. For u ≠ b, the slopes are

$$m_{DE}=\frac v{u-b}=\frac{2v}{2u-2b}=m_{BC}.$$

The lines are distinct: D lies on AB away from B and cannot lie on BC in a non-degenerate triangle. Hence K03 gives **DE ∥ BC**. If u = b, both lines are vertical and still distinct, so the same conclusion holds without dividing by zero. Distance gives

$$DE^2=(u-b)^2+v^2=\tfrac14BC^2,$$

and the positive lengths give **DE = BC/2**.

![A triangle whose apex projects outside its base has a midpoint segment parallel to the opposite side; the half-length calculation uses general coordinate differences.](../../diagrams/coordinates/05-midsegment-proof.svg)

*Figure 5. The example has A(0, 0), B(6, 0), C(−4, 4), D(3, 0), E(−2, 2). The proof also treats the vertical-side case u = b. Schematic.*

**Dependency audit.** K02 originally obtained midpoint coordinates from S03's midpoint theorem. Merely using that earlier derivation to claim a new independent proof of the midpoint theorem would be circular. Here L-K05-01 supplies an independent half-turn derivation first; K03's slope tests and K02's distance formula likewise did not require S03. That is what makes this particular alternative route independent of the earlier midpoint theorem.

<a id="centroid-coordinates"></a>
### Theorem T-K05-04 — centroid coordinates and median concurrency

For any non-degenerate triangle,

$$\boxed{G\left(\frac{x_A+x_B+x_C}{3},\ \frac{y_A+y_B+y_C}{3}\right)}.$$

To prove this and the concurrency, let D be the midpoint of BC, so AD is a **[median](../congruence/03-triangle-and-quadrilateral-proofs.md#median-of-a-triangle)**. The point two-thirds along AD has coordinates

$$x_G=\tfrac13 x_A+\tfrac23\left(\frac{x_B+x_C}{2}\right)
=\frac{x_A+x_B+x_C}{3}.$$

The same calculation gives the y-coordinate average. Starting at either other vertex gives the identical pair. Since 2/3 is interior, G lies on all three median segments and divides each 2 : 1 from its vertex. Two medians cannot be the same line in a non-degenerate triangle; their intersection is unique. Thus G is the **[centroid](../similarity/03-midpoints-medians-and-right-triangles.md#2-why-the-medians-meet)** defined in S03, now with a coordinate formula. This route uses midpoint/division formulas, not the previous centroid-concurrency conclusion as a premise.

For A(0, 0), B(6, 0), C(−3, 6), the formula gives **G(1, 2)**. The midpoint of BC is D(1.5, 3), and two-thirds of AD indeed reaches (1, 2).

![The medians of a triangle with vertices zero comma zero, six comma zero and minus three comma six meet at one comma two.](../../diagrams/coordinates/05-centroid.svg)

*Figure 6. The arithmetic locates an actual point inside every median. A plotted intersection alone would not prove the general formula. Schematic.*

<a id="parallelogram-coordinate-proof"></a>
## 6. Justify the coordinates before using them

### Theorem T-K05-05 — an analytic proof of the parallelogram rectangle test

For an arbitrary non-degenerate parallelogram ABCD choose **A(0, 0), B(2b, 0), D(2u, 2v)** with b > 0, v > 0 and unrestricted real u. **First derive C's coordinates.** Since DC ∥ AB, yC = 2v. If u ≠ 0, BC ∥ AD makes its slope v/u, giving xC − 2b = 2u. If u = 0, both those sides are vertical, giving xC = 2b directly. Thus **C(2b + 2u, 2v)** in every case, using already-proved opposite-side parallelism, not a diagonal assumption.

Now

$$AC^2=4(b+u)^2+4v^2,\qquad BD^2=4(u-b)^2+4v^2,$$

$$AC^2-BD^2=16bu.$$

Because b > 0, equal diagonals force **u = 0**. AD is then vertical and AB horizontal, so the parallelogram has a right angle and is a rectangle. Conversely u = 0 makes the squared diagonals equal. This proves both directions of C03's rectangle criterion analytically, without using that criterion to choose a rectangular frame initially.

![A sheared parallelogram is described by a free horizontal offset, and unequal squared diagonals show why a nonzero offset is not a rectangle.](../../diagrams/coordinates/05-parallelogram-proof.svg)

*Figure 7. A(0, 0), B(6, 0), D(2, 4) force C(8, 4). Here AC² = 80 and BD² = 32, so the rectangle conclusion does not hold. Schematic.*

If we had placed D directly on the y-axis at the start, we would already have assumed a right angle. Such coordinates can prove a statement about all rectangles, but not the missing step that an arbitrary parallelogram is a rectangle. State exactly which geometric fact permits each convenient coordinate.

<a id="image-loci"></a>
## 7. Find an image equation using the inverse rule

> **Definition — image of a set.** For a transformation f and set S, its image f(S) is the set of images f(P) of all P in S. For an invertible f, a proposed image point belongs to f(S) exactly when its unique preimage belongs to S.

### Theorem T-K05-06 — inverse substitution describes the image locus

Suppose S is given by an equation in the original coordinates x, y, and f is one of our invertible motions or positive similarities. Use its inverse to express **x and y in terms of x′ and y′**, then substitute into the original equation. The resulting condition is necessary and sufficient: every image point has a preimage satisfying it, and every satisfying image pair has a preimage in S. This proves equality of the complete loci, not just agreement at several sample points.

### Worked example 3 — translate a line

Translate y = 2x + 1 by (3, −1). Forward rules are x′ = x + 3, y′ = y − 1. Thus x = x′ − 3 and y = y′ + 1. Substituting gives

$$y'+1=2(x'-3)+1,\qquad \boxed{y'=2x'-6}.$$

Check: the original point (0, 1) maps to (3, 0), which satisfies the new equation. Forward substitution into the old equation without solving for the old variables would generally shift the locus the wrong way.

### Worked example 4 — move and scale circles

The circle (x − 1)² + (y + 1)² = 4 has centre (1, −1), radius 2. Translation by (3, 2) gives inverse x = x′ − 3, y = y′ − 2, hence

$$\boxed{(x'-4)^2+(y'-1)^2=4}.$$

The image centre is (4, 1), radius still 2. Separately, dilation by 2 about O gives inverse x = x′/2, y = y′/2. After substitution and multiplication by 4,

$$\boxed{(x'-2)^2+(y'+2)^2=16}.$$

The new centre is (2, −2) and radius **4**, as S01's all-distance factor also proves. These two examples are separate images of the original circle, not a sequence of both operations.

![An original circle centred at one comma minus one translates by three comma two to centre four comma one, with unchanged radius two.](../../diagrams/coordinates/05-image-equations.svg)

*Figure 8. The original and image outlines overlap in this example; the arrow joins their centres. Inverse substitution gives the entire image equation. Schematic.*

The rule (x, y) ↦ (2x, 3y) is not a uniform similarity: horizontal unit lengths become 2 while vertical ones become 3. The earlier circle/similarity reasoning therefore cannot be applied using one common scale factor to that rule.

## 8. Exercises

Use formulas only after checking the geometric rule and its centre or mirror. In proofs retain all permitted parameter cases. [Full solutions](../../solutions/coordinates/05-coordinate-proofs-and-transformation-rules.md) include dependency checks.

1. Explain why A(0, 0), B(2b, 0), C(2u, 2v), with b > 0, v > 0 and arbitrary real u, can describe any non-degenerate triangle after a frame choice. What extra condition would C(b, h) impose?
2. Translate (−2, 3) by signed changes (4, −5).
3. Reflect (−2, 3) separately in the x-axis and y-axis.
4. Rotate (−2, 3) about O through 90° CCW, 90° CW and 180° in separate problems.
5. Rotate P(4, 1) 90° CCW about H(1, −1), then verify the inverse turn recovers P.
6. Half-turn P(4, 1) about H(1, −1). Check that H is the geometric midpoint of the original/image pair.
7. Reflect (−2, 3) separately in y = x and y = −x.
8. Reflect (−1, 4) in x = 2 and, separately, (1, 2) in y = −3.
9. Reflect P(4, 1) in y = x + 1 by locating the foot first. Verify perpendicularity and bisection.
10. Prove the 90° CCW rule for arbitrary signed x, y using the two axis feet, including a point on an axis or at O.
11. Dilate P(4, 1) about H(1, −1) by 2, then undo it by the appropriate positive dilation.
12. Dilate (2, −6) about O by 1/2. State the corresponding length, area and similar-solid volume factors.
13. Find the one-third point of A(−2, 1) to B(4, 7). State AP : PB and distinguish it from AP/AB.
14. Explain the half-turn proof of midpoint averages. Why is it useful when comparing our analytic midpoint-segment proof with K02's earlier derivation?
15. A(0, 0), B(6, 0), C(−4, 4). Find midpoint D of AB and E of AC, prove DE ∥ BC and compare their lengths.
16. Repeat Exercise 15 for C(6, 4). Explain why a slope quotient cannot be used for the two parallel segments in this case.
17. Find the centroid of A(0, 0), B(6, 0), C(−3, 6). Verify the two-thirds point on each median gives the same coordinate pair.
18. For A(0, 0), B(2b, 0), D(2u, 2v) in an arbitrary parallelogram, derive C's coordinates from side parallelism, including u = 0. Identify the established property used without assuming a right angle.
19. A parallelogram has A(0, 0), B(6, 0), D(2, 4). Find C and both squared diagonal lengths; decide whether it is a rectangle. Then compare D(0, 4) instead.
20. A proof of a statement about arbitrary parallelograms begins with A(0, 0), B(a, 0), D(0, b). Identify the extra assumption and give a more general frame with constraints.
21. T translates 3 units right and R rotates 90° CCW about O. For P(2, 1), calculate R ∘ T and T ∘ R chronologically.
22. Find the image equation of y = 2x + 1 under translation (3, −1), using inverse substitution. Check one original/image point pair.
23. Find the separate image equations of (x − 1)² + (y + 1)² = 4 under translation (3, 2) and under dilation by 2 about O. Check centres and radii geometrically too.
24. **Optional challenge.** For mirror ax + by = d with a and b not both zero, put t = (ax + by − d)/(a² + b²). Use the foot formula proved in [K03 Exercise 24](../../solutions/coordinates/03-slope-lines-and-intersections.md) to derive reflection (x, y) ↦ (x − 2ta, y − 2tb). Show it fixes the mirror and that applying it twice gives I, while explaining why the foot/bisection argument is needed to identify it as a reflection.

## 9. Recap and exit check

Motion rules follow from their geometric point definitions. Shifting a centre requires translating to that centre and back. General coordinate proofs retain free parameters and zero-denominator cases. A half-turn supplies an independent midpoint bridge; division coordinates then support a centroid proof. Image equations use inverse substitution so that every image point, not just a few examples, is covered.

E1. Translate (−3, 2) by (1, −4).  
E2. Rotate (5, −2) 90° CCW about O.  
E3. Find the centroid of (0, 0), (6, 0), (0, 9).  
E4. A radius-3 circle centred at (0, 0) is dilated by 2 about H(1, 1). Find its image centre, radius and equation.

[Exit answers](../../solutions/coordinates/05-coordinate-proofs-and-transformation-rules.md#exit-check).

[Next: chords and the centre](../circles/01-chords-and-the-centre.md).
