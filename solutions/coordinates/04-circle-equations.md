# K04 — Full solutions

[Chapter](../../chapters/coordinates/04-circle-equations.md) · [Home](../../README.md)

1. **(x − 2)² + (y + 1)² = 9**. The right side is radius squared.
2. Centre **(−4, 2)**; radius **5**, the positive root of 25.
3. Squared centre distances are **9, 1, 20**, respectively. Compare with r² = 9: **on, inside, outside**.
4. Disk: **(x − 2)² + (y + 1)² ≤ 9**. Interior: replace ≤ with **<**. Equality gives only the boundary circle.
5. Rewrite x² − 4x = (x − 2)² − 4 and y² + 2y = (y + 1)² − 1. Thus **(x − 2)² + (y + 1)² = 9**, centre **(2, −1)**, radius **3**.
6. First divide every term by **2**, obtaining Exercise 5's equation. The same centre **(2, −1)** and radius **3** follow; multiplying an equation by a non-zero constant does not change its solution set.
7. Completion gives **(x − 2)² + (y + 1)² = 5 − F**. For F = 4: circle centre **(2, −1)**, radius **1**. For F = 5: the single point **(2, −1)**. For F = 9: **empty real set**, since the right side is −4. Neither latter case is a positive-radius circle.
8. (u − 2)(u − 3) = 0 gives **u = 2 or 3**. Checks: 4 − 10 + 6 = 0 and 9 − 15 + 6 = 0.
9. a = 2, b = 1, c = −1; Δ = 1 + 8 = 9. Thus u = (−1 ± 3)/4, giving **1/2 and −1**. Negating the whole equation gives a = −2, b = −1, c = 1 and the same roots; the sign choices simply exchange their listing order.
10. First Δ = 16 − 16 = **0**, one root **u = 2**. Second Δ = **−4**, no real roots. Third Δ = **8**, two roots **u = ±√2**. Root counts refer to distinct real values, not to whether the same value can be written twice.
11. Substitute y = x + 1: 2x² + 2x − 24 = 0, hence (x + 4)(x − 3) = 0. Points **(−4, −3)** and **(3, 4)** each have squared radius 25 and satisfy the line equation. Keep the derived pairs together.
12. (x − 2)² + 4 = 9 gives x = **2 ± √5**. Common points **(2 − √5, 1)** and **(2 + √5, 1)**. Each has squared centre distance 5 + 4 = 9.
13. For x = 5, 9 + (y + 1)² = 9 gives only **(5, −1)**, so the line is **tangent**. For x = 6, 16 + (y + 1)² = 9 has no real solution, so the line is **disjoint**.
14. y = 1 gives x² = 8, hence **(±2√2, 1)**: a **secant**. y = 3 gives **(0, 3)** only: a **tangent**. y = 4 gives x² = −7: **no real point**, a disjoint line. The centre-to-line distances 1, 3, 4 confirm the classification against r = 3.
15. Let H be the unique foot from C to the line and d = CH. When C, H, P form a non-degenerate right triangle, Pythagoras gives CP² = d² + HP². At P = H it holds directly with HP = 0, and at C = H it holds with d = 0 and CP = HP. Thus circle points require HP² = r² − d². A positive right side gives two opposite-ray points, zero gives only H, negative none. A tangent therefore has d = r and contact H, so its contact radius is perpendicular. Conversely a line perpendicular to CT at circle point T has foot H = T and distance d = r, hence exactly one contact. This proves both directions without a later circle-angle theorem.
16. The origin-centred tangent formula gives **3x + 4y = 25**. It passes through (3, 4), and its slope −3/4 is perpendicular to the radius slope 4/3.
17. At (5, 0), a horizontal radius requires a vertical tangent: **x = 5**. At (0, 5), a vertical radius requires a horizontal tangent: **y = 5**. Each line has centre distance 5 and one circle point.
18. Radius changes are 3 and 4. The tangent is 3(x − 4) + 4(y − 6) = 0, or **3x + 4y = 36**. Substituting (4, 6) gives 36; the slopes 4/3 and −3/4 multiply to −1. The point is on the circle since 3² + 4² = 25.
19. (4, 4) gives 16 + 16 = **32**, not 25, so it is **not on the circle**. A tangent at a point has that point as its contact; the formula assumes that membership. Tangents through an external point are a different problem, as Exercise 24 illustrates.
20. Subtract the first equation from the second: −8x + 16 = −16, so **x = 4**. Then y² = 9 gives **(4, 3)** and **(4, −3)**. Checks: first squared radius is 16 + 9 = 25; second is 0 + 9 = 9, for either sign.
21. Unequal concentric radii give **no common point**, because squared radius cannot equal both 25 and 9. Identical equations give **the entire radius-5 circle** as their common set, with infinitely many points. Cancellation to 0 = 0 retains that original constraint.
22. The origin gives F = 0. Point (4, 0) gives 16 + 4D = 0, so D = −4. Point (0, 6) gives 36 + 6E = 0, so E = −6. Equation **x² + y² − 4x − 6y = 0**, or **(x − 2)² + (y − 3)² = 13**. Centre **(2, 3)**, radius **√13**. The perpendicular bisectors of the horizontal side from (0, 0) to (4, 0) and vertical side to (0, 6) are x = 2 and y = 3, whose intersection is that centre, agreeing with C05.
23. x = 4 is a necessary line condition after subtraction, but it allows points with the wrong radius. For example **(4, 0)** has squared radii **16 and 0**, rather than 25 and 9. Substituting back selects just the two valid y values ±3.
24. A non-vertical line through E has y = mx + 13. Substitution gives (1 + m²)x² + 26mx + 144 = 0. Its discriminant is 676m² − 576(1 + m²) = **100m² − 576**. For one contact set it to zero: **m = ±12/5**. Thus the two tangent lines are **y = (12/5)x + 13** and **y = −(12/5)x + 13**. The repeated root x = −13m/(1 + m²) gives contact **(−60/13, 25/13)** for the positive slope, and **(60/13, 25/13)** for the negative. Each has squared radius (3600 + 625)/169 = 25, and each line equation checks. The vertical candidate **x = 0** meets the circle at (0, ±5), so it is a secant. All lines through E are thereby covered, giving exactly the two tangents.

<a id="exit-check"></a>
## Exit check

E1. **(x + 1)² + (y − 2)² = 16**.  
E2. **The single point (−2, 3)**, since completion gives zero on the right.  
E3. **Tangent at (5, 0)**.  
E4. **−3x + 4y = 25**.
