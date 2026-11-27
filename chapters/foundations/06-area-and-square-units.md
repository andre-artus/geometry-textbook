# F06 — Area and square units

[Previous: length and perimeter](05-length-and-perimeter.md) · [Home](../../README.md) · [Definitions](../../reference/definitions.md) · [Solutions](../../solutions/foundations/06-area-and-square-units.md)

**Place in the book:** Part I, language, objects and reasoning.  
**Prerequisites:** [rectangle and square definitions](03-figures-and-classification.md#rectangle), [length units](05-length-and-perimeter.md#2-metric-length-units), [perimeter](05-length-and-perimeter.md#4-perimeter-follows-the-boundary), multiplication, division and simple fractions.\
**You will learn to:** interpret square units, explain rectangle and square area formulas, convert area units, find composite areas, and distinguish area information from perimeter information.

**CAPS reference:** the official notes distinguish Grade 3 tiling from Grade 4 square-grid counting and a Grade 6 investigation of the rectangle area relationship. See the [source notes](../../reference/caps-cross-reference.md#length-perimeter-and-area). This book develops the relationship into a usable formula here.

## Diagnostic — choose your route

1. Does 1 cm² mean a segment 1 cm long, or the area of a square with side 1 cm?
2. Find the area of a 6 cm by 4 cm rectangle.
3. Does equal perimeter guarantee equal area?

**Answers:** the square's area; 24 cm²; no. If these are secure, read the area assumptions and the scope of the grid proof in Sections 1–2, then attempt Exercises 5, 6, 9, 10, 13 and 16.

<a id="area"></a>
## 1. Area measures covered region

> **Definition — area.** Area measures how much of a plane a region occupies, relative to a chosen unit of area.

[Perimeter](05-length-and-perimeter.md#4-perimeter-follows-the-boundary) measures the boundary's length. Area measures the region it encloses. A region's boundary by itself contributes no area in our elementary measurement model, although that boundary can have a positive length.

<a id="square-unit"></a>
### Unit square and square unit

> **Definition — unit square and square unit.** After choosing a length unit, a unit square is a square with each side one length unit. Its area is one square unit. A square with side 1 cm has area **1 square centimetre**, written **1 cm²**.

The raised 2 records the two length dimensions in the area unit: $\text{cm}^2=\text{cm}\times\text{cm}$. It does not mean “twice a centimetre”. Similarly, 1 m² is the area of a square with side 1 m, not the area of a square with perimeter 1 m.

<a id="area-foundations"></a>
### Accepted properties of elementary area

We accept the following measurement properties for the ordinary regions in this book:

1. A unit square has area one square unit, and areas are non-negative.
2. Pieces that fit exactly on one another have equal areas. Moving, turning or reflecting a piece without distortion preserves its area.
3. If a region is divided into finitely many pieces whose interiors do not overlap, its area is the sum of their areas. Shared edges add no area.

These properties explain why counting tiles, rearranging pieces and subtracting cut-outs are legitimate. The grid argument below establishes the rectangle formula for lengths that fit a common finite subdivision. Its extension to arbitrary real lengths is stated separately rather than hidden in a picture.

For curved or irregular boundaries, counting complete squares gives a lower estimate. Counting every grid square touched by the region gives an upper estimate. Estimating partial squares can improve a practical approximation, but a curved piece is not automatically exactly half a square merely because it looks close to half.

<a id="rectangle-area"></a>
## 2. Why the rectangle formula works

![A 4 cm by 3 cm rectangle contains twelve unit squares; a 2.5 cm by 1.5 cm rectangle contains fifteen half-centimetre squares.](../../diagrams/foundations/06-unit-square-grids.svg)

*Figure 1. The left rectangle has 4 columns and 3 rows of 1 cm squares. The right has 5 columns and 3 rows of squares with side 0.5 cm. These are labelled mathematical grids; their physical size on the screen is not a centimetre scale.*

### Worked example 1 — count rows and columns

**Question.** Find the left rectangle's area.

**Solution.** Each of its 3 rows contains 4 unit squares. There are $3\times4=12$ non-overlapping unit squares, covering the rectangle exactly. By the [area properties](#accepted-properties-of-elementary-area), its area is **12 cm²**.

The four sides supply the grid directions; the accepted [rectangle measurement fact](05-length-and-perimeter.md#an-explicit-starting-fact-about-rectangles) gives equal opposite lengths. Counting columns and rows explains multiplication: it does not mean walking around the boundary.

<a id="rectangle-area-proof"></a>
### Result T-F06-01 — rectangle area from a finite grid

**Statement:** a rectangle with adjacent lengths $l$ and $w$, each an integer or fractional multiple of one common length unit, has area

$$A=l\times w.$$

Here multiplication includes the units: $4\text{ cm}\times3\text{ cm}=12\text{ cm}^2$. The letter $A$ represents area; it is not a point label in this formula.

**Grid proof:** for whole-number side lengths in the chosen unit, draw the equal-unit grid. The number of squares is the number in each row multiplied by the number of rows, giving the product of the side readings.

For fractional lengths, subdivide the length unit into a common number $q$ of equal parts. This divides a unit square into $q\times q=q^2$ identical smaller squares. Each has area $1/q^2$ square units. If the rectangle is $a$ small steps by $b$ small steps, its area is $ab/q^2$ square units. Its side readings in the original unit are $a/q$ and $b/q$, whose product is also $ab/q^2$. Thus the same formula holds. Here $a,b,q$ are positive whole numbers; $q^2$ means $q\times q$.

Every terminating decimal is such a fraction, so this covers all the exact decimal examples in this chapter. For lengths that do not fit a finite common subdivision, the general formula is obtained by approximation together with a continuity property of area. We accept that extension here; the finite grid argument alone is not a formal proof of it.

For a [square](03-figures-and-classification.md#square), both adjacent lengths equal $s$, so $A=s\times s=s^2$. Read $s^2$ as “s squared”. This formula follows because a square is a rectangle with equal sides.

### Worked example 2 — a fractional unit square

**Question.** Find the area of the 2.5 cm by 1.5 cm rectangle on the right of Figure 1.

**Solution by subdivision.** Each small square has side 0.5 cm. Four such squares fit into a 1 cm square, so each has area **0.25 cm²**. The rectangle contains 15 of them: $15\times0.25=3.75$, giving **3.75 cm²**.

**Check by the formula:** $A=2.5\text{ cm}\times1.5\text{ cm}=3.75\text{ cm}^2$. Counting 15 small squares does not give 15 cm², because they are not 1 cm squares.

<a id="area-units"></a>
## 3. Area conversions square the length factor

One metre contains 100 centimetres along each side. Therefore a 1 m by 1 m square contains 100 rows of 100 one-centimetre squares:

$$1\text{ m}^2=100\text{ cm}\times100\text{ cm}=10\,000\text{ cm}^2.$$

Similarly,

$$1\text{ cm}^2=100\text{ mm}^2,\qquad 1\text{ km}^2=1\,000\,000\text{ m}^2.$$

The length conversion acts in **both** perpendicular directions. Multiplying by 100 converts m to cm; multiplying by $100^2=10\,000$ converts m² to cm². You cannot use one conversion factor for both kinds of measurement.

### Worked example 3 — different units in the dimensions

**Question.** A rectangle is 2 m long and 35 cm wide. Find its area in m² and cm².

**Solution.** Convert $35\text{ cm}=0.35\text{ m}$. Then $A=2\text{ m}\times0.35\text{ m}=0.7\text{ m}^2$.

**Independent check:** in centimetres the dimensions are 200 cm and 35 cm, giving $A=200\times35\text{ cm}^2=7\,000\text{ cm}^2$. The conversion $0.7\times10\,000=7\,000$ agrees.

**Error to avoid:** $2\times35=70$ is not an area in m² or cm². Its original unit product would be m·cm; converting both lengths first makes the required standard square unit clear.

<a id="composite-area"></a>
## 4. Composite regions: add pieces or subtract a cut-out

The [composite-boundary diagram in F05](../../diagrams/foundations/05-composite-boundaries.svg) shows an 8 cm by 6 cm rectangle with a 3 cm by 2 cm corner removed. Its area can be found in two independent ways.

![The same L-shaped region is partitioned into rectangles 8 by 4 and 5 by 2, or obtained from an 8 by 6 rectangle by removing a 3 by 2 corner.](../../diagrams/foundations/06-composite-area.svg)

*Figure 2. The dashed line in the left view is an internal partition, not an extra perimeter edge. The right view outlines the original rectangle and its removed corner. Supplied dimensions in cm; schematic rather than a measurement scale.*

### Worked example 4 — two methods for the same area

**Partition method:** the lower rectangle is 8 cm by 4 cm and the upper-left rectangle is 5 cm by 2 cm. Their interiors do not overlap, so

$$A=(8\times4+5\times2)\text{ cm}^2=42\text{ cm}^2.$$

**Subtraction method:** the original area is $8\times6=48$ square centimetres; the removed corner is $3\times2=6$ square centimetres. Hence

$$A=(48-6)\text{ cm}^2=42\text{ cm}^2.$$

**Why subtraction works:** the original rectangle is exactly the remaining region plus the removed corner, with no overlap in their interiors. Additivity gives $48=A+6$, so subtract 6.

**Check:** the result is smaller than 48 cm². Both methods account for every part once. Multiplying the overall 8 cm and 6 cm dimensions without subtracting the cut-out would fill an absent region.

<a id="frame"></a>
## 5. A region can have a hole

![A rectangular frame has outside dimensions 8 cm by 6 cm and a centred rectangular opening 6 cm by 4 cm.](../../diagrams/foundations/06-rectangular-frame.svg)

*Figure 3. Shading is the material in the frame; the central white rectangle is an opening. Both rectangles have right corners. Exact supplied dimensions in cm; schematic.*

### Worked example 5 — area, outer perimeter and total boundary

**Question.** Find the frame's material area, outer perimeter and total boundary length.

**Area:** subtract the opening: $(8\times6-6\times4)\text{ cm}^2=24\text{ cm}^2$.

**Outer perimeter:** $2(8+6)\text{ cm}=28\text{ cm}$.

**Total boundary length:** include the opening's $2(6+4)=20\text{ cm}$ boundary as well, giving $(28+20)\text{ cm}=48\text{ cm}$.

**Check:** the frame's area uses square units; the two boundary questions use length units. A cutting or edging task may require both boundaries even though an outside-fencing task would use only the outer one.

<a id="area-versus-perimeter"></a>
## 6. Area and perimeter do not determine each other

![Rectangles 6 by 4 and 8 by 2 have the same perimeter of 20 cm but areas 24 and 16 square centimetres.](../../diagrams/foundations/06-equal-perimeter.svg)

*Figure 4. All corners are right. The dimensions are exact data. Shapes use a common drawing scale to aid comparison, but the labelled lengths supply the calculations; screen measurement is unnecessary.*

### Worked example 6 — compare two different claims

**Claim 1: “Equal perimeters force equal areas.”** The rectangles in Figure 4 both have perimeter 20 cm, but areas 24 cm² and 16 cm². They are a counterexample, so the claim is false.

**Claim 2: “Equal areas force equal perimeters.”** A 6 cm by 4 cm rectangle and an 8 cm by 3 cm rectangle both have area 24 cm². Their perimeters are 20 cm and 22 cm, respectively. This claim is false too.

These are different implications, so each needs its own test or argument. The [converse discussion in F04](04-mathematical-statements-and-reasoning.md#converse) explains the logical distinction.

Do not equate a perimeter with an area just because their numerical readings happen to agree. A 4 cm square has numerical readings 16 for both, but **16 cm and 16 cm² measure different kinds of quantity**.

## 7. Exercises

Show the chosen formula or decomposition and include units. [Full solutions](../../solutions/foundations/06-area-and-square-units.md) explain the methods and checks.

1. Choose length units or square units, as appropriate, for (a) a tabletop's covered surface, (b) the tabletop's boundary, (c) a field's covered region, (d) one edge of a tile. Explain why the two kinds of unit differ.
2. A region consists exactly of 12 whole 1 cm squares and six non-overlapping half-squares. Find its area. Would the same calculation be exact for six curved boundary pieces that only look about half a square each?
3. A rectangle contains 15 squares, each with side 0.5 cm. Find its area in cm². Explain why 15 cm² is wrong.
4. Find the area of (a) a 7 cm by 4 cm rectangle, (b) a 3.2 m by 1.5 m rectangle, (c) a square of side 2.4 m.
5. A rectangle is 2 m by 35 cm. Find its area in m² and cm², showing a common-unit calculation.
6. Convert (a) 3.5 m² to cm², (b) 420 cm² to mm², (c) 2 500 cm² to m². Explain the squared conversion factor in one of your answers.
7. A rectangle has area 54 cm² and one side length 9 cm. Find the other side length. Check with multiplication and state its unit.
8. Find the L-shaped region's area in Figure 2 by both addition and subtraction. Explain why its internal partition is counted in neither the outside perimeter nor as extra area.
9. The corner cut and top-edge notch in [F05's Figure 2](../../diagrams/foundations/05-composite-boundaries.svg) both remove a 3 cm by 2 cm rectangle from an 8 cm by 6 cm rectangle. Find each remaining area and each perimeter. What claim about equal areas do these figures disprove?
10. A rectangular frame has outside dimensions 10 cm by 8 cm and an opening 8 cm by 6 cm. Find (a) material area, (b) outer perimeter, (c) total boundary length.
11. A 9 cm by 5 cm rectangle is divided into a 9 cm by 2 cm rectangle and a 9 cm by 3 cm rectangle. Verify that the two areas add to the original area. Compare the sum of their perimeters with the original perimeter; explain the difference.
12. Calculate the area and perimeter of a 6 cm by 4 cm rectangle and an 8 cm by 2 cm rectangle. Which measurement agrees, and which differs?
13. Calculate the area and perimeter of a 6 cm by 4 cm rectangle and an 8 cm by 3 cm rectangle. Which converse claim from Section 6 do these test?
14. A 3 cm by 2 cm rectangle becomes a 6 cm by 4 cm rectangle, doubling both lengths. Compare the area multiplier and perimeter multiplier. Explain each using the formulas, without assuming a general similarity theorem.
15. A floor is 2.4 m by 1.8 m. Square tiles have side 30 cm. Assume no gaps, overlaps or waste. Find the number of tiles by area, then verify that whole tiles can actually fit in rows and columns. Why is the layout check useful?
16. **Optional challenge — a finite optimisation proof.** List all unordered pairs of positive whole-number side lengths, in cm, for rectangles with perimeter 24 cm. Calculate their areas and identify the largest. Explain why the list is complete. Does this finite list, by itself, prove the same maximum statement for arbitrary real side lengths?

## 8. Recap and exit check

Area counts covered square units. The rectangle formula follows from rows and columns and subdivision; composite areas follow from non-overlapping pieces. Square-unit conversion factors are the squares of the corresponding length factors. Area and perimeter provide different information.

E1. Convert 1.2 m² to cm².  
E2. Find the area of a 3.5 cm by 2 cm rectangle.  
E3. Do the rectangles 8 cm by 2 cm and 6 cm by 4 cm have equal areas, equal perimeters, both or neither?  
E4. Find the area remaining when a 3 cm by 2 cm corner is removed from an 8 cm by 6 cm rectangle.

[Check the exit answers](../../solutions/foundations/06-area-and-square-units.md#exit-check). Revisit Sections 2–3 for E1–E2, Section 6 for E3 and Section 4 for E4.

[Next: angles at a point and on a line](../angles/01-angles-at-a-point-and-on-a-line.md). This begins Part II's deductive angle relationships. See the [topic roadmap](../../CURRICULUM.md) or review [mathematical reasoning](04-mathematical-statements-and-reasoning.md) before continuing.
