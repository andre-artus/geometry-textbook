# F03 — Figures and classification

[Previous: angles and directions](02-angles-and-directions.md) · [Home](../../README.md) · [Definitions](../../reference/definitions.md) · [Solutions](../../solutions/foundations/03-figures-and-classification.md)

**Place in the book:** Part I, language, objects and reasoning.  
**Prerequisites:** [segments](01-points-lines-segments-rays.md#line-segment), [angles and their measures](02-angles-and-directions.md#angle), [parallel](02-angles-and-directions.md#parallel-lines) and [perpendicular](02-angles-and-directions.md#perpendicular-lines) lines.\
**You will learn to:** recognise polygons, classify triangles and quadrilaterals, interpret geometric markings, and distinguish a circle from its interior.

**CAPS reference:** these ideas develop across several school years. The [cross-reference](../../reference/caps-cross-reference.md#angle-and-shape-vocabulary) records selected vocabulary placements. A complete first-exposure mapping of all shape names, including earlier phases, remains unassigned.

## Diagnostic — choose your route

1. Must a polygon have straight sides and a closed boundary?
2. Can one figure be both a rectangle and a rhombus?
3. Does having all sides equal, by itself, make a polygon regular?

**Answers:** yes; yes, a square; no, its angles must also be equal. If these are familiar, read the precise definitions in Sections 1 and 4, then attempt Exercises 7, 8, 11, 13 and 15. The main task is to justify classifications from properties rather than appearances.

## 1. What counts as a polygon?

A **figure** is a geometric arrangement of points, lines, curves or regions. Here we first study plane figures. A boundary is **closed** when it returns to its starting point without a gap. A **simple** closed boundary does not cross or touch itself elsewhere along its route.

### Polygon

> **Definition — polygon.** A polygon is a plane figure bounded by a simple closed chain of at least three straight segments. Those segments are its **sides**; consecutive sides meet at **vertices**. In this book, consecutive sides must change direction at a vertex: an extra dot on a straight side does not create another side.

We use *polygon* for the figure with its interior, and *boundary* when we mean just its outside chain. Unless stated otherwise, polygons are simple and non-degenerate: they have a genuine interior rather than collapsing onto a line. “Non-degenerate” excludes such collapsed cases.

![A simple convex pentagon and a simple concave pentagon are polygons; an open chain and a crossed bow-tie chain are not polygons under this book's definition.](../../diagrams/foundations/03-polygon-checks.svg)

*Figure 1. Test closure, straight sides and the absence of self-intersection. Schematic, with no measurement scale. The crossed figure is excluded by our simple-polygon convention.*

<a id="convex-concave"></a>
### Convex and concave polygons

A polygon is **convex** when every segment joining two points of the figure stays within the figure, including its boundary. It is **concave** when that condition fails: a segment joining two of its points can pass outside it. The indentation in Figure 1 provides such an example.

### Interior angle

An **interior angle** at a vertex is the angle between its two incident sides measured on the inside of the polygon. At an indentation it can be reflex. The smaller-angle default from [F02](02-angles-and-directions.md#2-our-convention-for-an-unmarked-angle) does not override an explicitly specified *interior* or *reflex* angle.

### Diagonal

A **diagonal** joins two non-adjacent vertices: vertices that are not endpoints of the same side. A diagonal of a concave polygon need not lie entirely inside it.

### Names and notation

| Number of sides | Name |
| --- | --- |
| 3 | Triangle |
| 4 | Quadrilateral |
| 5 | Pentagon |
| 6 | Hexagon |
| 7 | Heptagon |
| 8 | Octagon |
| 9 | Nonagon |
| 10 | Decagon |

In polygon ABCD, the vertices are named in boundary order. The sides are $\overline{AB}$, $\overline{BC}$, $\overline{CD}$ and $\overline{DA}$; its diagonals are $\overline{AC}$ and $\overline{BD}$. The notation $\triangle ABC$ means “triangle A B C”. The number of sides equals the number of vertices in a polygon.

## 2. What the markings tell you

Matching short tick marks across segments assert **equal lengths**. One tick matches one tick; two ticks match two ticks. Different tick patterns do not, by themselves, assert unequal lengths: they record separate equalities. If a problem needs an inequality, it must state or establish it.

Matching angle arcs assert equal angle measures. A right-angle square asserts 90°. Matching arrow marks within sides assert parallelism, as explained in [F02](02-angles-and-directions.md#parallel-lines). A mark records information supplied by the problem; it is not a proof of a general theorem.

Equal lengths, equal angles and parallel sides are different kinds of information. A diagram can suggest all three, but only stated data, markings and justified results can support exact deductions.

<a id="triangle-types"></a>
## 3. Classifying triangles in two ways

> **Definitions — triangle types by side length.** An **equilateral** triangle has three equal side lengths. An **isosceles** triangle has at least two equal side lengths. A **scalene** triangle has three different side lengths.

These definitions are inclusive: every equilateral triangle is also isosceles. When we want exactly two equal side lengths, we say **non-equilateral isosceles** or explicitly say “exactly two”.

![Three triangles illustrate all-equal side marks, a pair of equal sides, and three supplied different side lengths.](../../diagrams/foundations/03-triangle-sides.svg)

*Figure 2. Side classifications use lengths. The first triangle is equilateral and also isosceles. The second has its two equal sides marked; the accompanying data specify that its base has a different length. The third has lengths 4, 5 and 6. Schematic, not for measurement.*

> **Definitions — triangle types by angle.** An **acute triangle** has three acute interior angles. A **right triangle** has a right interior angle. An **obtuse triangle** has an obtuse interior angle.

A triangle can receive a side description and an angle description. For example, given sides 5, 5 and 8 and angles approximately 37°, 37° and 106°, it is **isosceles and obtuse**. Here the measures are supplied; you are not expected to derive angles from side lengths yet.

The definitions do not prove the angle properties of an isosceles or equilateral triangle. Those results are proved from congruence in [C03](../congruence/03-triangle-and-quadrilateral-proofs.md#2-isosceles-results-and-their-converses). The [triangle angle-sum theorem](../angles/03-triangle-angle-theorems.md#2-prove-the-triangle-angle-sum) is established in A03 from parallel-line foundations; it becomes available after that argument, rather than being assumed from a sketch here.

### Worked example 1 — keep the two classifications separate

**Question.** A triangle is given to have side lengths 3, 4 and 5 units, and interior angles approximately 37°, 53° and 90°. Classify it by sides and by angles.

**Solution.** All three side lengths differ, so it is **scalene**. One angle is 90°, so it is **right**. The complete description is a scalene right triangle.

**Check:** neither “scalene” nor “right” says that the other description is impossible. They answer different classification questions. No measurement of the drawing is needed.

<a id="quadrilateral-families"></a>
## 4. Quadrilateral families

A **quadrilateral** is a polygon with four sides. To make the family relationships follow directly from the definitions, we use the following nested definitions.

### Trapezium

> **Definition — trapezium.** A quadrilateral with at least one pair of parallel opposite sides is a trapezium.

The word **trapezoid** is commonly used for this family in other varieties of English. Some books reserve trapezium or trapezoid for **exactly one** parallel pair. Our convention is **at least one**, so parallelograms belong to this family. Check the convention whenever you use another source.

### Parallelogram

> **Definition — parallelogram.** A quadrilateral with both pairs of opposite sides parallel is a parallelogram.

### Rectangle

> **Definition — rectangle.** A parallelogram with four right interior angles is a rectangle.

### Rhombus

> **Definition — rhombus.** A parallelogram with four equal side lengths is a rhombus.

### Square

> **Definition — square.** A rectangle with four equal side lengths is a square.

### Kite

> **Definition — kite.** A quadrilateral whose sides form two pairs of equal adjacent lengths is a kite. More explicitly, its vertices can be named ABCD in boundary order so that $AB=AD$ and $BC=CD$.

Each pair in that kite definition shares a vertex; the two pairs together use all four sides. The lengths of the two pairs are allowed to be equal to each other. Consequently, rhombi and squares are kites under our inclusive convention. Some sources exclude those cases; this book does not.

Common alternative definitions call a rectangle a quadrilateral with four right angles, and a rhombus a quadrilateral with four equal sides. In Euclidean geometry those descriptions are equivalent to our definitions. [C03 proves that they force both pairs of opposite sides to be parallel](../congruence/03-triangle-and-quadrilateral-proofs.md#5-justify-the-common-alternative-definitions). The nested definitions let us reason about membership now without using that later result prematurely.

![A square belongs to the rectangle and rhombus families; rectangles and rhombi are parallelograms; rhombi are also kites; parallelograms are trapezia; all these figures are quadrilaterals.](../../diagrams/foundations/03-quadrilateral-families.svg)

*Figure 3. Each arrow means “every member of the starting family belongs to the destination family”. The arrows run from more specialised families to broader families. The diagram describes definitions, not measured shapes.*

### Worked example 2 — give every justified name

**Question.** A figure is a square. Which of the named quadrilateral families must also contain it?

**Solution.** A square is a rectangle by definition. A rectangle is a parallelogram, so the square has both pairs of opposite sides parallel. It also has four equal sides; hence it is a rhombus. Four equal sides satisfy the kite condition too. A parallelogram has at least one pair of parallel opposite sides, making it a trapezium. All these families consist of quadrilaterals.

**Answer:** square, rectangle, rhombus, parallelogram, kite, trapezium and quadrilateral. It is also a polygon.

**Check:** the category names are not mutually exclusive. “Give the most specific name” and “give all applicable names” are different instructions.

### Worked example 3 — a counterexample to an overstatement

**Question.** Must every rectangle be a square?

**Solution.** Consider a rectangle with adjacent side lengths 5 cm and 3 cm, opposite sides parallel, and all four angles right. It meets the rectangle definition. Its sides are not all equal, so it does not meet the square definition. This one example disproves the claim.

Turning a square until it looks like a “diamond” does not change any of its defining properties. Orientation is not part of these definitions.

<a id="regular-polygon"></a>
## 5. Regularity requires sides and angles

> **Definition — regular polygon.** A polygon is regular if all its side lengths are equal and all its interior angle measures are equal. A polygon that is not regular is irregular.

Having equal sides is not enough. For example, a rhombus with supplied interior angles 60°, 120°, 60° and 120° has equal side lengths but unequal angles. Equal angles alone are also insufficient: a 5 cm by 3 cm rectangle has four right angles but unequal adjacent side lengths. These examples state the needed properties; they do not infer them from a sketch.

### Worked example 4 — use all parts of a definition

**Question.** A hexagon has six equal sides. Have we enough information to call it regular?

**Solution.** No. The definition also requires six equal interior angles. We have established only one of its two requirements. We should say **“regularity is not determined by the given information”**, rather than automatically declaring the hexagon irregular.

**Check:** missing information is not evidence that the missing property fails.

<a id="circle"></a>
## 6. Circles and their parts

> **Definition — circle.** A circle is the set (collection) of all points in a plane at one fixed positive distance from a fixed point called its **centre**.

<a id="circle-parts"></a>
### Parts of a circle

- A **radius** is a segment from the centre to a point on the circle. The word also refers to its length, usually denoted $r$. Every radius length equals the fixed distance in the definition.
- A **chord** is a segment joining two distinct points on the circle.
- A **diameter** is a chord passing through the centre; the word also refers to its length, usually $d$. Its two radius portions give $d=2r$ by length addition.
- An **arc** is a portion of the circle between specified endpoints along a chosen route around it. Two endpoints normally determine two possible arcs; identify the intended one.
- The **circumference** is the total length of the circle's boundary.
- The **disk** is the region consisting of the circle and its interior. A point inside the disk need not be on the circle.

![A circle with centre O shows radius OA, diameter BC through O, and a chord DE that does not pass through the centre.](../../diagrams/foundations/03-circle-parts.svg)

*Figure 4. O is the centre; B, O and C lie on one straight line. OA is a radius, BC a diameter and DE a chord. The blue-tinted region illustrates the disk, including its boundary. Schematic; no measurement scale.*

A circle is not a polygon: its boundary is curved, rather than a finite chain of straight segments. It does not have “infinitely many polygon sides”. That phrase can suggest a useful approximation idea, but it is not our definition of a circle.

### Worked example 5 — distinguish a chord from a diameter

**Question.** In Figure 4, suppose the radius is 4 cm. Find BC. Is every chord necessarily 8 cm long?

**Solution.** BC is a diameter, so its two radius portions have total length $4+4=8\text{ cm}$. A chord only has to join points on the circle; its definition does not require it to pass through the centre. Therefore we cannot assign 8 cm to every chord. Theorems about chord lengths will come later.

## 7. Exercises

Give reasons based on definitions or supplied information. [Full solutions](../../solutions/foundations/03-figures-and-classification.md) include acceptable alternatives and the optional counting argument.

1. For each item, state whether it is a polygon under our convention and why: (a) a simple closed five-segment chain, with a change of direction at every vertex; (b) a circle; (c) an open chain of four segments; (d) a closed chain that crosses itself.
2. Name a polygon with (a) six sides, (b) eight sides, (c) ten sides. How many vertices does each have?
3. In quadrilateral PQRS named in boundary order, list its sides and diagonals.
4. A triangle has side lengths 7, 7 and 7. Give every applicable side classification. Can you deduce its angle classification from the definitions alone at this point in the book?
5. A triangle has side lengths 5, 5 and 8 and supplied angles approximately 37°, 37° and 106°. Classify it by sides and angles.
6. A triangle is stated to have three different side lengths and angles 35°, 55° and 90°. Give both classifications.
7. A square is rotated on the page. List every applicable named quadrilateral family under this book's definitions. Explain why rotation does not change membership.
8. A parallelogram has all sides 4 cm and supplied interior angles 60°, 120°, 60° and 120° in boundary order. Is it (a) a rhombus, (b) a rectangle, (c) a kite, (d) regular? Explain each.
9. A quadrilateral has exactly one pair of parallel opposite sides. Is it a trapezium in this book? Is it a parallelogram? How might a different source's trapezium convention affect the first answer?
10. Give the explicit side-equality condition for kite ABCD, with its vertices in a suitable boundary order. Does that condition forbid four equal side lengths?
11. A hexagon has six equal sides but no angle data. Is it definitely regular, definitely irregular, or undetermined? Give a reason.
12. Two sides carry one tick each; two other sides carry two ticks each. What equalities are supplied? Do the different tick patterns prove the two groups have different lengths?
13. A circle has centre O and radius 6 cm. A and B are distinct points on it. State OA, state the length of any diameter, and explain why AB cannot automatically be assigned that diameter length. Does a point strictly inside the circle belong to the circle or only to the disk?
14. Can a diagonal of a concave polygon go outside the polygon? Use the definition of a diagonal and the indentation in Figure 1 to explain. Does drawing an extra dot halfway along a straight side add a side under our convention?
15. **Optional challenge.** Count the diagonals of a pentagon by listing non-adjacent endpoint pairs. Then generalise: for a polygon with $n$ vertices, $n$ at least 3, explain the formula $n(n-3)/2$. You may use the [endpoint-pair count in F01](01-points-lines-segments-rays.md).

## 8. Recap and exit check

Definitions specify membership. One figure may belong to several families. Markings and given data supply exact facts; missing data do not imply a property is false. A circle is a boundary, while a disk includes the interior.

E1. What two equality conditions make a polygon regular?  
E2. Is every square a rectangle? Is every rectangle a square? Give reasons.  
E3. What extra condition turns a chord into a diameter?  
E4. Is an equilateral triangle isosceles under our definition?

[Check the exit answers](../../solutions/foundations/03-figures-and-classification.md#exit-check). Revisit Section 5 for E1, Section 4 for E2, Section 6 for E3 and Section 3 for E4.

[Next: mathematical statements and reasoning](04-mathematical-statements-and-reasoning.md) · [Notation guide](../../reference/notation.md)
