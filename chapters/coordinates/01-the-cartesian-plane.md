# K01 — The Cartesian plane

[Previous: symmetry, patterns and tessellations](../transformations/04-symmetry-patterns-and-tessellations.md) · [Home](../../README.md) · [Theorems](../../reference/theorems.md) · [Solutions](../../solutions/coordinates/01-the-cartesian-plane.md)

**Place in the book:** Part VII, coordinates and analytic geometry.  
**Prerequisites:** [F01's points and lines](../foundations/01-points-lines-segments-rays.md), [F05's units and ruler positions](../foundations/05-length-and-perimeter.md), [F06's rectangle measures](../foundations/06-area-and-square-units.md), and [C05's unique perpendicular feet](../congruence/05-why-constructions-work-and-loci.md). The signed-number bridge below is self-contained; [X02](../transformations/02-composing-transformations.md#3-a-short-bridge-signed-positions-and-turns) already used its one-dimensional idea.\
**You will learn to:** locate points with ordered pairs, interpret signs and quadrants, connect coordinates to perpendicular distances, and check a drawing's unit scales before drawing geometric conclusions.

**CAPS reference:** plotting/reading ordered pairs and quadrants is specified in the Grade 8 coordinate-transformation treatment; this is not a claim that every earlier graph or grid activity begins there. See the [scoped source notes](../../reference/caps-cross-reference.md#coordinates-distance-and-midpoint).

## Diagnostic — choose your route

1. Which is farther left on a number line: −5 or −2?
2. Do (2, 5) and (5, 2) normally name the same point?
3. Is a point on an axis inside one of the four quadrants?

**Answers:** −5; no, order matters; no. If secure, read the coordinate conventions and scale discussion, then attempt Exercises 8–20.

<a id="signed-numbers"></a>
## 1. Signed positions, differences and absolute value

Choose a zero and a positive direction on a straight ruler. Positions in the other direction are negative. The **integers** are …, −3, −2, −1, 0, 1, 2, 3, …; fractions and decimals also have signed positions. A negative coordinate records direction from zero, not a negative segment length.

On the usual horizontal number line, values increase to the right. Thus **−5 < −2 < 0 < 3**. To add a positive number, move right; to add a negative number, move left. Subtracting reverses the number being subtracted:

$$-3+7=4,\qquad 2-(-5)=2+5=7,\qquad -2-3=-5.$$

Here −5 can mean a signed position; the minus in 2 − (−5) is the subtraction operation. Parentheses keep those roles visible. Negating twice restores a value: −(−s) = s.

### Absolute value

> **Definition — absolute value.** The absolute value |s| is the non-negative distance of the number s from zero. Thus |−5| = 5, |5| = 5 and |0| = 0. The vertical bars here denote absolute value, not parallel lines.

Moving from position a to position b has **signed change b − a**, but the segment length is **|b − a|**. From −4 to 3 the change and distance are both 7; in reverse, the change is −7 and the distance is still 7. The distance formula on a ruler follows by length addition when the endpoints straddle zero, or subtraction when they are on one side.

![A signed ruler marks minus four and three, with opposite directed changes of plus seven and minus seven but the same seven-unit distance.](../../diagrams/coordinates/01-signed-number-line.svg)

*Figure 1. Direction belongs to a change of position; length remains non-negative. The drawn ticks use one common unit. Schematic.*

For later square calculations, recall that a negative times a negative is positive: (−3)² = (−3)(−3) = 9. Without parentheses, −3² means −(3²) = −9. Square the entire signed difference when a formula asks for (b − a)².

<a id="cartesian-plane"></a>
## 2. Two calibrated perpendicular rulers

> **Definitions — Cartesian axes and origin.** Choose two perpendicular lines meeting at O. They are the x-axis and y-axis; O is the origin. In our standard drawings, positive x points right and positive y points up. Both axes measure lengths in one common unit, with zero at O.

The drawn axes continue indefinitely; the page shows only part of each. A grid supplies useful parallels, but its printed lines are not extra geometric objects required for a point to exist. We use the ideal real-length rulers from the earlier measurement and placement model: every real coordinate has a unique signed position, including values between the displayed ticks.

<a id="ordered-pair"></a>
### Ordered pairs and coordinates

> **Definitions — ordered pair and coordinates.** A point P is written **P(x, y)**. Its first coordinate x is the signed horizontal position of its perpendicular projection onto the x-axis; its second coordinate y is the signed vertical position of its projection onto the y-axis. The ordered pair (x, y) records those values in that order. The names **abscissa** and **ordinate** mean the first and second coordinates, respectively.

The coordinates are numerical values in the declared unit. If one unit is a metre, P(−3, 2) means 3 m left and 2 m up from O. It does not mean that OP = −3 m or OP = 2 m.

This book separates coordinates with a comma and uses a decimal point: **P(1.5, −0.5)**. South African texts often use a semicolon, **P(1.5; −0.5)**, especially when decimal commas are used. Both pair conventions represent the same two entries when clearly stated. O is **(0, 0)**; the letter O names a point, while 0 is a number.

### Theorem T-K01-01 — one point for each ordered pair

Given real numbers a and b, mark a on the x-axis and b on the y-axis. Through the first mark draw a line parallel to the y-axis, and through the second a line parallel to the x-axis. They are perpendicular, so they meet in one point P. That point has coordinates (a, b). When a or b is zero, one of these lines is an axis itself; the construction still works.

Conversely, each point has unique perpendicular feet on the two axes by [C05](../congruence/05-why-constructions-work-and-loci.md#4-prove-the-perpendicular-procedures-and-uniqueness-of-a-foot). Its two signed ruler readings are therefore unique. If two points had the same pair, both would lie at the same intersection of the same two lines, so they would be one point. Thus the coordinate description is both an existence rule and a uniqueness rule, not just a naming convention for a finite grid.

![A Cartesian grid marks points in all four quadrants, points on each axis and the origin, with perpendicular guides for P at three comma two.](../../diagrams/coordinates/01-cartesian-plane.svg)

*Figure 2. The two perpendicular projections locate P(3, 2). Axis labels use mathematical italic x and y; ordinary letters identify points. Equal unit spacing is used on both axes. Schematic.*

<a id="quadrants"></a>
## 3. Quadrants and axis cases

> **Definition — quadrants.** The axes divide the rest of the plane into four open regions, numbered I, II, III, IV counterclockwise from the upper-right region. Points on the axes belong to no quadrant.

| Region | x sign | y sign | Example |
| --- | --- | --- | --- |
| I | + | + | (3, 2) |
| II | − | + | (−3, 2) |
| III | − | − | (−3, −2) |
| IV | + | − | (3, −2) |
| x-axis | Any real x | 0 | (−4, 0) |
| y-axis | 0 | Any real y | (0, 3) |

The origin belongs to **both axes** and to **no quadrant**. A point with only one zero coordinate is on just one axis. Zero is neither positive nor negative.

### Worked example 1 — signs identify a region, not an exact point

P(−3, 2) lies in quadrant II. Knowing only “quadrant II” would not locate P: (−1, 5) and (−100, 0.1) also lie there. To plot P, begin at O, go 3 units left and 2 units up, then mark the endpoint. This route constructs the pair; it does not claim that the bent route measures OP.

### Worked example 2 — include fractional positions

Plot A(1.5, −0.5), B(−2.5, 1.25) and C(0, −1.5). A is in IV, B in II and C on the negative y-axis. The half- and quarter-unit positions are legitimate even if the boldest grid lines mark only whole units. Swapping the coordinates of A gives (−0.5, 1.5), a different point in II.

![Fractional coordinate points are located between the whole-unit grid lines; one lies on the negative y-axis.](../../diagrams/coordinates/01-fractional-points.svg)

*Figure 3. Fractional labels, perpendicular guides and axis ticks supply the data. Display size does not turn the picture into a physical ruler. Schematic.*

<a id="axis-distances"></a>
## 4. Horizontal, vertical and perpendicular distances

### Theorem T-K01-02 — distances parallel to the axes

If A(a, b) and B(c, b), both lie on the horizontal line at y = b. Their signed horizontal change is c − a and **AB = |c − a|**, by the signed ruler rule. If A(a, b) and C(a, d), their vertical distance is **AC = |d − b|**. The formulas include zero distance when the two points coincide.

For P(x, y), its perpendicular foot on the y-axis is (0, y), so its distance from that axis is **|x|**. Its foot on the x-axis is (x, 0), so that distance is **|y|**. These are distances from lines, not generally the distance from the origin; the next chapter derives that diagonal distance.

### Worked example 3 — coordinates determine a rectangle

Take A(−3, −2), B(2, −2), C(2, 1), D(−3, 1) in boundary order. AB and CD are horizontal, while BC and DA are vertical, so the corners are right angles. Its width is |2 − (−3)| = **5 units**, height |1 − (−2)| = **3 units**, perimeter **16 units**, and area **15 square units**. Negative coordinate entries have not produced negative side lengths.

![An axis-parallel rectangle with vertices minus three comma minus two, two comma minus two, two comma one and minus three comma one has width five and height three.](../../diagrams/coordinates/01-axis-parallel-rectangle.svg)

*Figure 4. Boundary order identifies its four sides. A diagonal is not an extra side in the perimeter. Equal display scales are used. Schematic.*

<a id="coordinate-conditions"></a>
## 5. A coordinate condition describes a whole set

The condition **x = −2** allows every real y, so its points form the vertical line through (−2, 0). The condition **y = 3** allows every real x, forming the horizontal line through (0, 3). Meeting both conditions leaves exactly **(−2, 3)**. These are elementary examples of a **[locus](../congruence/05-why-constructions-work-and-loci.md#7-a-locus-is-the-complete-set-of-solutions)**, a set specified by a condition. General line equations come in K03.

<a id="coordinate-graph"></a>
### Graph of a coordinate condition

> **Definition — graph of a coordinate condition.** Its graph is the complete set of points whose coordinates satisfy the condition.

Plotting five points with x = −2 does not reduce the full graph to those five points; the condition supplies the unplotted points too.

<a id="axis-scales"></a>
## 6. Choose a frame and read the scales

The physical unit is part of the coordinate model. A graph may display that same metre with different screen spacings horizontally and vertically. Such a display can still encode points correctly, but it distorts geometric shapes and angles. Numerical labels determine positions; apparent lengths and slopes alone cannot supply geometric measurements.

### Worked example 4 — two displays of one point

Suppose each horizontal small square represents 2 m, while each vertical square represents 1 m. A point two squares right and three squares up from O is **P(4, 3)** in metres. Counting squares as if both scales were 1 would incorrectly give (2, 3). A display with equal metre spacing represents that same point with a different apparent diagonal direction.

![Two differently scaled displays represent the same point four comma three; the second uses two metres per horizontal cell and one metre per vertical cell.](../../diagrams/coordinates/01-display-scales.svg)

*Figure 5. Both panels encode P(4, 3) in metres. The right panel deliberately stretches the geometry; its square display cells represent unequal physical lengths. Schematic.*

Coordinates also depend on the chosen origin. If a new origin lies 2 units right and 1 unit up from the old one, with unchanged axis directions and units, a point formerly at (5, 4) has new coordinates **(3, 3)**. The point has not moved; its description changed. Later coordinate proofs will choose origins and axes to simplify work while retaining all stated geometric conditions.

## 7. Exercises

State the axis unit, label the axes and preserve pair order. [Full solutions](../../solutions/coordinates/01-the-cartesian-plane.md) give calculations and reasons.

1. Arrange −4, 2, −1.5 and 0 in increasing order and place them on a number line.
2. Calculate −3 + 7, 2 − (−5), and −2 − 3. Explain the direction represented by each result.
3. Find |−7| and |2 − (−3)|. Why are these not negative lengths?
4. Plot A(3, −2), B(−2, 3), C(0, −4), D(−4, 0). State each quadrant or axis.
5. Plot (1, 4) and (4, 1). Explain why reversing the entries changes the point.
6. A point has x < 0 and y = 0. Is it in quadrant III? Describe its actual location.
7. State the quadrants of (−3, −4), (2, 5), (−1, 6) and (4, −2).
8. Plot A(1.5, −0.5), B(−2.5, 1.25), C(0, −1.5), marking the fractional positions explicitly.
9. Find the perpendicular distances of P(−3, 2) from each axis. Do either of those numbers by itself give OP?
10. Find the distance between A(−4, 1) and B(3, 1). Give the signed change in each travel direction as well.
11. Find the distance between A(2, −3) and B(2, 5). State which coordinate stays constant.
12. Describe all points with x = −2, all points with y = 3, and all points satisfying both.
13. Which axes contain O(0, 0)? Which quadrant contains it? Explain the zero-sign issue.
14. For Worked example 3's rectangle, calculate width, height, perimeter and area using coordinate differences.
15. An axis-parallel rectangle has consecutive vertices A(−2, −1), B(4, −1), C(4, 3). Find its fourth vertex D.
16. A display uses 2 m per horizontal cell and 1 m per vertical cell. What coordinates in metres describe a point two cells right and three up? Can its apparent diagonal angle be read as the physical geometric angle?
17. A point has old coordinates (5, 4). The new origin is 2 units right and 1 up, with unchanged directions/units. Find the new coordinates and explain why the point did not move.
18. Does (1/3, −2/3) locate a point even on a drawing showing only whole-unit grid lines? Describe how to locate it exactly by dividing unit intervals.
19. Prove that every real ordered pair locates one point and that no two distinct points can have the same pair. Include the zero-coordinate cases.
20. **Optional challenge.** Prove the horizontal distance formula |c − a| using length addition/subtraction in the cases of two positive positions, two negative positions and positions on opposite sides of zero. Explain why reversing the endpoints changes the signed difference but not the distance.

## 8. Recap and exit check

Coordinates give two signed positions in a chosen perpendicular frame. Their order, unit and axis scales matter. Zero coordinates put points on axes, outside all quadrants. Absolute differences give horizontal/vertical lengths; diagonal distance will need Pythagoras.

E1. In which quadrant is (−2, 3)?  
E2. Where is (0, −5)?  
E3. Find the distance between (−2, 1) and (4, 1).  
E4. Write (1.5, −0.5) using a semicolon separator without changing its coordinates.

[Exit answers](../../solutions/coordinates/01-the-cartesian-plane.md#exit-check) · [Next: distance and midpoint](02-distance-and-midpoint.md)
