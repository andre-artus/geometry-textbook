# K04 — Circle equations

[Previous: slope, lines and intersections](03-slope-lines-and-intersections.md) · [Home](../../README.md) · [Theorems](../../reference/theorems.md) · [Solutions](../../solutions/coordinates/04-circle-equations.md)

**Place in the book:** Part VII, coordinates and analytic geometry.  
**Prerequisites:** [F03's circle definition](../foundations/03-figures-and-classification.md#6-circles-and-their-parts), [K02's distance formula](02-distance-and-midpoint.md#2-derive-distance-from-pythagoras), [K03's line equations and perpendicularity](03-slope-lines-and-intersections.md), [M02's Pythagoras](../measurement/02-pythagoras-and-its-converse.md), and [C05's perpendicular foot and circumcentre](../congruence/05-why-constructions-work-and-loci.md). Quadratic algebra is supplied here.\
**You will learn to:** derive circle equations, complete squares, solve line/circle and circle/circle intersections, and prove and calculate tangent lines without relying on later circle-angle theorems.

**CAPS reference:** circle equations with any centre and tangent equations occur in Grade 12 analytical geometry. Earlier graph/gradient work is dated separately in the [source notes](../../reference/caps-cross-reference.md#slopes-line-equations-and-analytic-circle-geometry). The algebra and proofs are developed here when their prerequisites are ready.

Suggested sessions: Sections 1–2 for equations, Sections 3–4 for quadratic intersections, and Sections 5–7 for tangent and circle-intersection proofs. Retain exact roots until a question requests rounding.

## Diagnostic — choose your route

1. Does (x − 2)² expand to x² − 4x + 4?
2. If y² = 9, are both signs possible for y?
3. Does a point have to lie on the circle before we can ask for the tangent **at that point**?

**Answers:** yes, by multiplication; yes, y = ±3; yes. If secure, read the quadratic formula derivation and tangent proof, then attempt Exercises 11–24.

<a id="circle-equation"></a>
## 1. The circle is a distance locus

### Theorem T-K04-01 — equation of a circle and its disk

A circle with centre **C(h, k)** and radius **r > 0** consists exactly of points P(x, y) satisfying

$$\boxed{(x-h)^2+(y-k)^2=r^2}.$$

Indeed, K02 gives CP = √((x − h)² + (y − k)²). Both CP and r are non-negative, so CP = r is equivalent to the squared equality. This proves both inclusions of the locus: every circle point satisfies the equation, and every real solution is at radius r. For C = O it reduces to **x² + y² = r²**.

The filled **[disk](../foundations/03-figures-and-classification.md#parts-of-a-circle)** has **(x − h)² + (y − k)² ≤ r²**; strictly smaller values give its interior, larger ones its exterior. The boundary equation alone is a circle, not its entire filled region.

### Worked example 1 — centre signs and radius

For C(2, −1), r = 3, the equation is **(x − 2)² + (y + 1)² = 9**. The plus sign inside y + 1 means y − (−1). P(5, −1) is on the circle because 9 + 0 = 9; A(2, 0) is inside because 0 + 1 < 9; B(6, 1) is outside because 16 + 4 > 9. In (x + 4)² + (y − 2)² = 25, the centre is **(−4, 2)** and radius **5**, not 25.

![A translated circle centred at two comma minus one has radius three; labelled points illustrate its boundary, interior and exterior.](../../diagrams/coordinates/04-translated-circle.svg)

*Figure 1. Coordinates, rather than the picture's position on the page, locate the centre. All axes use one calibrated length unit. Schematic.*

<a id="completing-square"></a>
## 2. Completing squares reveals the geometry

The distributive law gives **(u + a)² = u² + 2au + a²**. Reverse that identity to rewrite

$$u^2+pu=\left(u+\frac p2\right)^2-\left(\frac p2\right)^2.$$

This procedure is called **completing the square**: add the missing squared half-coefficient, and subtract the same value to preserve equality.

### Worked example 2 — do not lose the compensating constants

Rewrite x² + y² − 4x + 2y − 4 = 0:

$$ (x-2)^2-4+(y+1)^2-1-4=0,
\qquad (x-2)^2+(y+1)^2=9.$$

The centre is **(2, −1)** and radius **3**. The equation 2x² + 2y² − 8x + 4y − 8 = 0 describes the same circle after division by 2.

### Theorem T-K04-02 — circle, point or empty set

For **x² + y² + Dx + Ey + F = 0**, completing both squares gives

$$\left(x+\frac D2\right)^2+\left(y+\frac E2\right)^2=s,
\qquad s=\left(\frac D2\right)^2+\left(\frac E2\right)^2-F.$$

If s > 0 this is a circle with centre (−D/2, −E/2) and radius √s. If s = 0, both non-negative squares must vanish, so the locus is just that centre point. If s < 0 there are no real points. The last two cases are **not positive-radius circles** under F03's definition. Equal non-zero coefficients on x² and y² can first be divided out; unequal coefficients do not permit this circle-reading rule.

![Three equation cases with the same shifted square terms produce a circle for a positive right-hand side, one point for zero, and no real points for a negative value.](../../diagrams/coordinates/04-completing-square.svg)

*Figure 2. A circle's centre is a reference point, not an additional boundary point. In the zero case the centre itself is the entire solution set. Schematic.*

<a id="quadratic-bridge"></a>
## 3. Quadratics: factor, complete a square or use the formula

> **Definition — quadratic equation and root.** An equation au² + bu + c = 0 with a ≠ 0 is quadratic in u. A root is a value of u satisfying the equation. Coefficients here are numbers, not coordinates of a point.

If a product is zero, at least one factor is zero: if one factor were non-zero, division forces the other to be zero. Thus u² − 5u + 6 = (u − 2)(u − 3) = 0 gives **u = 2 or 3**. Factorisation must be checked by multiplying back out.

For a general quadratic, multiply the equation by 4a and rearrange:

$$4a^2u^2+4abu+4ac=0,
\qquad (2au+b)^2=b^2-4ac.$$

### Discriminant

> **Definition — discriminant.** The number **Δ = b² − 4ac** is the quadratic discriminant. Here Δ is one scalar, distinct from the coordinate changes Δx and Δy used in K02.

Since 2a ≠ 0, this proves the **quadratic formula**

$$\boxed{u=\frac{-b\pm\sqrt{b^2-4ac}}{2a}}\quad\text{when }\Delta\ge0.$$

Δ > 0 gives two distinct real roots, Δ = 0 one real root, and Δ < 0 none. The symbol ± directs us to calculate both sign choices; it is not an uncertain measurement. For 2u² + u − 1 = 0, Δ = 9 gives **u = 1/2 or −1**. This derivation remains valid for negative a; it never divides by a square root assumed to equal 2a.

<a id="line-circle-intersections"></a>
## 4. Intersect a line with a circle

### Theorem T-K04-03 — at most two line/circle intersection points

For a non-vertical line y = mx + c, substitute that expression for y into (x − h)² + (y − k)² = r². It becomes

$$(1+m^2)x^2+2\bigl(m(c-k)-h\bigr)x+h^2+(c-k)^2-r^2=0.$$

The leading coefficient 1 + m² is positive, so this is a genuine quadratic. Each admissible x gives **one** y from the line. Its discriminant therefore determines two, one or no common points. For a vertical line x = t, substitute directly instead:

$$(y-k)^2=r^2-(t-h)^2.$$

Again there are at most two real solutions. This proves the intersection bound including vertical lines. Check candidates in both original equations and keep each x paired with the y calculated from it.

### Worked example 3 — an oblique line and exact roots

For x² + y² = 25 and y = x + 1,

$$x^2+(x+1)^2=25
\ \Longleftrightarrow\ x^2+x-12=0
\ \Longleftrightarrow\ (x+4)(x-3)=0.$$

Thus x = −4 or 3, giving **(−4, −3)** and **(3, 4)**. Both have squared radius 25 and satisfy y = x + 1. Independently mixing the two x and y lists would invent unchecked points.

![A line y equals x plus one intersects the radius-five origin circle at minus four comma minus three and three comma four.](../../diagrams/coordinates/04-line-circle-solutions.svg)

*Figure 3. Solving the quadratic gives paired points, not freely interchangeable coordinate entries. Schematic.*

For the circle (x − 2)² + (y + 1)² = 9 and horizontal line y = 1, substitution gives **x = 2 ± √5**. The two points are **(2 − √5, 1)** and **(2 + √5, 1)**. Irrational coordinates are exact answers too.

<a id="tangent-secant"></a>
## 5. Tangency is one-point contact, with a proved radius test

> **Definitions — secant, tangent and point of contact.** A line meeting a positive-radius circle in two distinct points is a secant. A line meeting it in exactly one point is a tangent; that point is its point of contact. A disjoint line has no circle point.

### Theorem T-K04-04 — compare perpendicular distance with the radius

Let H be the perpendicular foot from circle centre C to a line ℓ, and put d = CH. If C ≠ H and P ≠ H, Pythagoras gives **CP² = d² + HP²** for P on ℓ. If P = H, the same equality holds with HP = 0; if C = H, it holds directly with d = 0 and CP = HP. Hence CP = r is equivalent to

$$HP^2=r^2-d^2.$$

If d < r, two points on opposite line rays from H satisfy the positive distance √(r² − d²). If d = r, only H satisfies it. If d > r, none can. Therefore a line is **secant, tangent or disjoint** according as d is **less than, equal to or greater than r**. This is an all-points proof using perpendicular feet and Pythagoras, independent of later circle-angle theorems.

In the tangent case H is the contact point, so **the radius to contact is perpendicular to the tangent**. Conversely, a perpendicular to a radius at its circle endpoint has d = r and is a tangent. Both directions are proved, including when the foot is C itself: d = 0 < r gives a diameter secant.

![Three radius-three circle panels show horizontal lines at centre distances one, three and four, giving respectively two, one and no common points.](../../diagrams/coordinates/04-secant-tangent-none.svg)

*Figure 4. The foot H and comparison d versus r explain the contact count geometrically. The tangent radius is perpendicular because H is the unique contact, not because the sketch looks square. Schematic.*

<a id="tangent-equation"></a>
## 6. Derive a tangent equation at a given circle point

### Theorem T-K04-05 — an equation valid also for vertical tangents

Let C(h, k), r > 0, and **T(p, q) on the circle**. The tangent at T is

$$\boxed{(p-h)(x-p)+(q-k)(y-q)=0}.$$

T satisfies it, and the coefficient pair is not both zero because CT = r > 0. If both radius changes are non-zero, its slope is −(p − h)/(q − k), the negative reciprocal of the radius slope. Thus K03 proves perpendicularity. If p = h the radius is vertical and the equation reduces to y = q; if q = k it reduces to x = p. T-K04-04 then proves tangency in every case.

Using (p − h)² + (q − k)² = r², the same equation can be rewritten

$$(p-h)(x-h)+(q-k)(y-k)=r^2.$$

For an origin circle, it is **px + qy = r²**. The on-circle condition is essential; substituting an arbitrary off-circle point does not give a tangent **at that point**.

### Worked example 4 — shifted centre and axis cases

For C(1, 2), r = 5 and T(4, 6), the radius changes are 3 and 4, so the tangent is 3(x − 4) + 4(y − 6) = 0, or **3x + 4y = 36**. The point checks: 12 + 24 = 36. The radius slope is 4/3 and tangent slope −3/4.

![The circle centred at one comma two has radius five and tangent three x plus four y equals thirty-six at four comma six; the radius meets it perpendicularly.](../../diagrams/coordinates/04-tangent-equation.svg)

*Figure 5. The right angle is justified by K03's slope test and T-K04-04. No calculus is needed. Schematic.*

For x² + y² = 25 at T(3, 4), the tangent is **3x + 4y = 25**. At (5, 0) it is **x = 5**, and at (0, 5) it is **y = 5**. Those last cases demonstrate why an undefined slope must not be inserted into a slope-intercept formula.

<a id="two-circle-intersections"></a>
## 7. Subtract two circle equations, then substitute back

### Theorem T-K04-06 — distinct-centre circles reduce to a line/circle system

Expand two circle equations in the same calibrated frame. Each contains x² + y². Subtracting cancels those squares, leaving a linear equation. If the centres differ, at least one remaining x/y coefficient is non-zero, so this is a genuine line containing every common point. Solving that line with either original circle recovers exactly the common points: the subtracted equality then ensures the second circle equation too. The line by itself is only a necessary condition.

### Worked example 5 — a common chord's two endpoints

Solve x² + y² = 25 and (x − 4)² + y² = 9. Subtract the first equation from the second:

$$-8x+16=-16,\quad x=4.$$

Substitute back: 16 + y² = 25 gives y = ±3. Thus the common points are **(4, 3)** and **(4, −3)**. The point (4, 0) lies on the derived line but on neither circle, illustrating why substitution remains necessary.

![Circles centred at zero comma zero and four comma zero with radii five and three meet at four comma three and four comma minus three.](../../diagrams/coordinates/04-two-circles.svg)

*Figure 6. The line x = 4 contains the common points; it is not their entire solution set. The geometry is also consistent with C05's accepted two-circle intersection classification. Schematic.*

If the centres are equal, subtracting leaves only a constant equality. Unequal radii give no common points; equal radii give **the same circle**, with infinitely many common points. A cancellation 0 = 0 does not discard the original circle condition and turn the intersection into the whole plane.

## 8. Exercises

Check positive radii, real roots, point pairing and original equations. [Full solutions](../../solutions/coordinates/04-circle-equations.md) include derivations and all valid cases.

1. Write the circle equation for C(2, −1), r = 3.
2. Read the centre and radius from (x + 4)² + (y − 2)² = 25.
3. Classify (5, −1), (2, 0) and (6, 1) as on/inside/outside Exercise 1's circle.
4. Write the inequality for its closed disk and the strict inequality for its interior.
5. Complete squares in x² + y² − 4x + 2y − 4 = 0. Identify the centre and radius.
6. Repeat for 2x² + 2y² − 8x + 4y − 8 = 0, explaining the first step.
7. Classify x² + y² − 4x + 2y + F = 0 for F = 4, 5 and 9, distinguishing circle, point and empty set.
8. Factor and solve u² − 5u + 6 = 0. Verify both roots.
9. Solve 2u² + u − 1 = 0 with the quadratic formula. What happens if the whole equation is multiplied by −1?
10. Use discriminants to classify the real roots of u² − 4u + 4 = 0, u² + 1 = 0 and u² − 2 = 0; state the roots where real.
11. Solve x² + y² = 25 with y = x + 1 and check the paired points.
12. Solve (x − 2)² + (y + 1)² = 9 with y = 1, retaining exact roots.
13. Intersect that same circle first with x = 5, then with x = 6. Classify each line.
14. For the origin circle of radius 3, compare the lines y = 1, y = 3 and y = 4. Find all common points.
15. Prove the perpendicular-radius tangent test in both directions, using HP² = r² − d² and the uniqueness of a perpendicular foot.
16. Find the tangent to x² + y² = 25 at (3, 4).
17. Find tangents to that circle at (5, 0) and (0, 5), explaining the vertical/horizontal cases.
18. Find the tangent to (x − 1)² + (y − 2)² = 25 at (4, 6), and check its slope and point.
19. Why is “the tangent at (4, 4)” to x² + y² = 25 an invalid request? Explain why the point condition must precede the tangent formula.
20. Solve x² + y² = 25 with (x − 4)² + y² = 9. Check both circle equations for each point.
21. Compare the common-point sets of x² + y² = 25 with x² + y² = 9, and separately with an identical copy of x² + y² = 25.
22. Find the circle through (0, 0), (4, 0), (0, 6) by substituting into x² + y² + Dx + Ey + F = 0. Check its centre using perpendicular bisectors.
23. In Exercise 20, why is x = 4 alone insufficient as the final answer? Give a point satisfying it that fails the original system.
24. **Optional challenge.** Find all tangents from E(0, 13) to x² + y² = 25. For non-vertical candidates put y = mx + 13 and require a zero discriminant after substitution. Check the vertical candidate separately, and find the two contact points exactly.

## 9. Recap and exit check

The distance locus gives a circle equation in both directions. Completing squares identifies its real geometry; quadratic algebra counts and locates intersections. Tangency is exactly one-point contact and is equivalent to a perpendicular radius at contact. Subtracting circle equations supplies a line condition that still needs an original circle equation.

E1. Write the circle equation for centre (−1, 2), radius 4.  
E2. What real locus is x² + y² + 4x − 6y + 13 = 0?  
E3. Classify x = 5 relative to x² + y² = 25 and give its common point(s).  
E4. Find the tangent to x² + y² = 25 at (−3, 4).

[Exit answers](../../solutions/coordinates/04-circle-equations.md#exit-check).

**Next:** [K05 — coordinate proofs and transformation rules](05-coordinate-proofs-and-transformation-rules.md).
