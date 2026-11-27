# F05 — Length and perimeter

[Previous: mathematical reasoning](04-mathematical-statements-and-reasoning.md) · [Home](../../README.md) · [Notation](../../reference/notation.md) · [Solutions](../../solutions/foundations/05-length-and-perimeter.md)

**Place in the book:** Part I, language, objects and reasoning.  
**Prerequisites:** [segments and length notation](01-points-lines-segments-rays.md#line-segment), [polygon boundaries](03-figures-and-classification.md#polygon), the [reasoning distinctions in F04](04-mathematical-statements-and-reasoning.md), ordinary arithmetic and decimals. The brief decimal refresher below supplies the notation used here.\
**You will learn to:** read a ruler, convert length units, distinguish exact data from measurements, and calculate and justify perimeters, including composite boundaries.  
**You will need:** paper, a ruler marked in millimetres and, optionally, a measuring tape.

**CAPS reference:** informal perimeter comparison is identified with Grade 3; measurement and recording in standard units with Grade 4. See the [scoped source notes](../../reference/caps-cross-reference.md#length-perimeter-and-area). The book develops formulas according to its own topic sequence.

## Diagnostic — choose your route

1. A segment starts at a ruler reading of 2.3 cm and ends at 8.7 cm. What is its length?
2. Convert 1.25 m to centimetres.
3. Does calculating the distance around a polygon require its diagonal lengths?

**Answers:** 6.4 cm; 125 cm; no—trace and add its boundary sides. If these are secure, review the measurement assumptions in Sections 1 and 4, then work Examples 4–5 and Exercises 8, 10, 12, 15 and 16.

<a id="length"></a>
## 1. A length needs a unit

> **Definition — length.** The length of a segment is the distance between its endpoints, measured relative to a chosen unit.

The segment $\overline{AB}$ is an object. Its length $AB$ might be 6.4 cm. The number alone is incomplete unless the unit has already been fixed: 6.4 mm and 6.4 m are very different distances.

### Length addition

**Accepted measurement rule — length addition.** If B lies between A and C on one straight segment, then $AC=AB+BC$. Adjacent pieces add without overlap or a gap. Consequently $BC=AC-AB$ when the other two lengths are known. This is part of the elementary length model, not a conclusion obtained by measuring one picture.

Length is unchanged when an object is moved or turned without distortion. A drawing can be resized independently of the stated mathematical length; numerical data and a usable scale, rather than screen size, determine the problem's measurements.

<a id="decimal-notation"></a>
### Decimal refresher

The decimal point separates whole units from fractional units. Thus 1.25 m means one metre and twenty-five hundredths of a metre. Some schools use a decimal comma: **1,25 m means the same quantity**. This book uses a decimal point and spaces for large-number grouping, such as 1 000 m.

Keep place values aligned when adding or subtracting: $8.70-2.30=6.40$. Zeros at the end of a decimal do not change its value; in a measurement report they can indicate a deliberately stated precision.

<a id="metric-length"></a>
## 2. Metric length units

| Unit | Abbreviation | Exact relationship |
| --- | --- | --- |
| Millimetre | mm | 10 mm = 1 cm |
| Centimetre | cm | 100 cm = 1 m |
| Metre | m | 1 000 mm = 1 m |
| Kilometre | km | 1 000 m = 1 km |

To express a fixed length in a **smaller unit**, more units are needed, so the numerical value increases. To use a **larger unit**, fewer are needed. Explain the conversion factor rather than treating a decimal-point move as an unexplained rule.

For example, $2.4\text{ m}=2.4\times100\text{ cm}=240\text{ cm}$. Conversely, $350\text{ mm}=350\div10\text{ cm}=35\text{ cm}$.

Convert to a common unit **before** adding or subtracting quantities. You may change the unit of a final answer afterwards.

<a id="ruler"></a>
## 3. Read positions; subtract to find a length

![A segment starts at the 2.3 cm tick and finishes at the 8.7 cm tick of a ruler, giving a length of 6.4 cm.](../../diagrams/foundations/05-ruler-readings.svg)

*Figure 1. The ruler labels supply a scale within the image. Read those positions; do not measure the image with a physical ruler. Resizing the entire picture preserves the relationship between its segment and its labelled ticks.*

### Worked example 1 — the start is not zero

**Question.** Find the segment length in Figure 1.

**Solution.** Subtract its starting position from its ending position:

$$AB=8.7\text{ cm}-2.3\text{ cm}=6.4\text{ cm}.$$

**Reason:** the interval from 0 to 8.7 consists of the interval from 0 to 2.3 followed by the required segment. Use [length addition](#length-addition) and subtract the first interval. The answer is not 8.7 cm; that is the endpoint's ruler position.

On paper, align one endpoint with the zero mark, not necessarily the physical edge of the ruler. Keep the ruler along the segment and read from directly above to reduce viewing error. If the zero end is damaged, use two undamaged readings and subtract them.

<a id="measurement-precision"></a>
### Exact data and measured data

“The problem gives $AB=6.4\text{ cm}$ exactly” is different from “a ruler reading rounds to 6.4 cm”. An idealised geometry question may supply exact lengths even though its drawing is schematic.

A ruler's **resolution** is the size of its smallest marked interval, often 1 mm. **Accuracy** concerns how close a result is to the actual length; alignment, calibration and reading errors affect it. Record a precision the method supports. A ruler marked in millimetres does not justify writing a hand measurement as 64.000 mm.

If rounding were the **only** error, a value reported as 64 mm to the nearest millimetre would be within half a millimetre of 64 mm. Real measurement errors can be larger, so that rounding observation is not a guarantee about an actual ruler measurement.

We use $\approx$ for “approximately equals”: for example, a measured $AB\approx6.4\text{ cm}$. Estimate the size before calculating, and round a computed approximation at the end rather than repeatedly rounding intermediate results.

### Worked example 2 — combine lengths in different units

**Question.** Two consecutive straight pieces have lengths 1.25 m and 38 cm. Find their total length in centimetres and metres.

**Solution.** Convert $1.25\text{ m}=125\text{ cm}$. Then add $125+38=163\text{ cm}$. Converting back gives **1.63 m**.

**Check:** the second piece is 0.38 m, so $1.25+0.38=1.63$. Adding 1.25 and 38 directly would combine numerical readings in different units.

<a id="perimeter"></a>
## 4. Perimeter follows the boundary

> **Definition — perimeter.** The perimeter of a simple closed plane figure is the total length of its boundary, counted once around.

For a [polygon](03-figures-and-classification.md#polygon), add every boundary side exactly once. A diagonal lies between vertices but is not a boundary side, so it is not included. Perimeter is a **length**, with units such as cm, m or km.

For a region with a hole, distinguish the **outer perimeter** from the **total boundary length**, which includes the hole's boundary. [F06](06-area-and-square-units.md#5-a-region-can-have-a-hole) gives an example. State which boundary a practical task requires.

<a id="rectangle-measurement"></a>
### An explicit starting fact about rectangles

For the measurement chapters, we accept the elementary Euclidean fact that **opposite sides of a rectangle have equal lengths**. Thus a rectangle with adjacent side lengths $l$ and $w$ has boundary lengths $l,w,l,w$. Here $l$ is lower-case L, standing for length, and $w$ stands for width; both are positive lengths. The longer side need not be named first.

This equal-opposite-side fact is not part of the [nested rectangle definition](03-figures-and-classification.md#rectangle). Its independent geometric proof is supplied using congruence in [C03](../congruence/03-triangle-and-quadrilateral-proofs.md#theorem-t-c03-03--parallelogram-opposite-sides-and-angles-are-equal-adjacent-angles-are-supplementary). Stating it as accepted at this earlier point keeps the dependency visible; the following arithmetic derivation does not pretend to prove that geometric fact.

<a id="rectangle-perimeter"></a>
### Result T-F05-01 — perimeter of a rectangle

From the perimeter definition and the accepted side-length fact,

$$P=l+w+l+w=2l+2w=2(l+w).$$

The letter $P$ names the perimeter. Parentheses mean add $l+w$ first, then multiply by 2. Multiplication distributes over addition, so $2(l+w)$ and $2l+2w$ are equivalent expressions.

A [square](03-figures-and-classification.md#square) is a rectangle with all four side lengths equal. If its side length is $s$, its perimeter is $P=4s$.

### Worked example 3 — calculate and reverse the formula

**Question.** (a) Find the perimeter of a 7.5 cm by 4 cm rectangle. (b) A second rectangle has perimeter 28 cm and length 9 cm. Find its width.

**Solution.** (a) $P=2(7.5+4)\text{ cm}=23\text{ cm}$. (b) The two 9 cm sides account for 18 cm. The remaining $(28-18)\text{ cm}=10\text{ cm}$ is split equally between the two widths, so each width is **5 cm**.

**Check:** $9+5+9+5=28$. The width calculation uses subtraction and equal sharing; you do not need a new formula to memorise.

<a id="composite-boundary"></a>
## 5. Trace a composite boundary before calculating

A **composite figure** is formed by combining simpler figures or by removing parts from them. Its new boundary must be identified; adding perimeters of all component pieces can count internal joins that are not on the outside.

![An 8 cm by 6 cm rectangle has either a 3 cm by 2 cm corner removed or a 3 cm wide, 2 cm deep notch removed from its top edge.](../../diagrams/foundations/05-composite-boundaries.svg)

*Figure 2. Both figures come from an 8 cm by 6 cm rectangle. In the left figure the cut reaches a corner; in the right it is a notch with two vertical sides. All corners shown are right angles. The dimensions are exact supplied data; the drawings are schematic.*

### Worked example 4 — a corner cut

**Question.** Find the left figure's perimeter in Figure 2. Its boundary vertices are A, B, C, D, E and F, in that order. The missing corner is 3 cm wide and 2 cm deep.

**Solution.** The top remaining width is $AB=8-3=5\text{ cm}$. The right remaining height is $DE=6-2=4\text{ cm}$. Trace the boundary:

$$P=AB+BC+CD+DE+EF+FA=(5+2+3+4+8+6)\text{ cm}=28\text{ cm}.$$

**A second argument:** the original perimeter is $2(8+6)=28\text{ cm}$. The cut removes a 3 cm horizontal piece and a 2 cm vertical piece, then adds boundary pieces of those same lengths. The perimeter therefore stays 28 cm. This statement is about an axis-aligned rectangular **corner cut**, not every possible removal.

**Check:** the unseen top-right corner of the original rectangle is not part of the remaining boundary. Do not include both old and new edges.

### Worked example 5 — a notch and a practical opening

**Question.** (a) Find the right figure's perimeter in Figure 2. (b) A different rectangular garden is 12 m by 8 m. A 2 m gate occupies part of its boundary. How much fencing is needed for the rest?

**Solution.** (a) The notch replaces 3 cm of the old top edge with a route of $2+3+2=7\text{ cm}$. The increase is $7-3=4\text{ cm}$. The perimeter is **32 cm**. (b) The garden's complete perimeter is $2(12+8)=40\text{ m}$. The gate fills 2 m of that boundary, so **38 m of fencing** is needed, ignoring posts, overlaps and waste.

**Check:** a notch introduces two additional depth segments. A gate does not change the mathematical boundary of the garden; it changes which part needs fencing.

## 6. Reasoning: perimeter does not determine the sides

An 8 cm by 2 cm rectangle and a 6 cm by 4 cm rectangle both have perimeter 20 cm. They have different side lengths. This is a [counterexample](../../reference/reasoning-and-proof.md#counterexamples) to the claim that a rectangle's perimeter determines its dimensions uniquely.

Similarly, a longer longest side does not guarantee a greater perimeter: an 8 cm by 1 cm rectangle has perimeter 18 cm, while a 5 cm square has perimeter 20 cm. Compare the entire boundary rather than one selected side.

## 7. Exercises

Treat supplied lengths as exact unless the question concerns an actual measurement. [Full solutions](../../solutions/foundations/05-length-and-perimeter.md) include reasoning and practical checks.

1. Choose a sensible metric unit for (a) the thickness of a coin, (b) the length of a book, (c) the length of a room, (d) the road distance between towns. Other choices are possible; explain yours.
2. Convert (a) 3.6 m to cm, (b) 485 mm to cm, (c) 2.75 km to m, (d) 0.08 m to mm.
3. A damaged ruler shows a segment starting at 11 mm and ending at 68 mm. Find its length in mm and cm. Why is 68 mm not the length?
4. Measure a straight segment that you draw on paper, using millimetre marks. Record its length in mm and cm, with a stated reading precision. Explain why adding three decimal zeros would not improve the measurement.
5. Three consecutive pieces have lengths 1.2 m, 45 cm and 80 mm. Find their total in cm and m.
6. A triangle has side lengths 5 cm, 7 cm and 8 cm. Find its perimeter. Does this require knowing its angle measures?
7. Find the perimeter of (a) a rectangle 9.5 cm by 3 cm, (b) a square of side 2.4 m, (c) a regular pentagon of side 6 cm.
8. A rectangle has perimeter 34 cm and one side 11 cm. Find the other side. State which accepted rectangle fact you use.
9. A rectangle is 2 m long and 75 cm wide. Find its perimeter in metres. Explain why $2(2+75)$ does not give the answer in metres.
10. For the left figure in Figure 2, list all six boundary lengths in order and verify the perimeter. Explain why the original missing corner edges must not be added.
11. For the right figure in Figure 2, explain why the notch adds twice its depth to the original perimeter. Does that change depend on the notch's width, provided it is a genuine top-edge rectangular notch that does not reach another outer edge?
12. A rectangular field is 18 m by 11 m. A 3 m opening requires no fence. Find (a) the field's complete perimeter and (b) the fence length needed, ignoring posts and waste.
13. Does a rectangle with a longer longest side always have a larger perimeter? Give a numerical counterexample with units.
14. A hand measurement is reported as 64 mm to the nearest mm. Under the model that rounding is the only error, what is the greatest possible distance from 64 mm? Why does this not guarantee the accuracy of a real ruler measurement?
15. An internal line divides a rectangle into two smaller rectangles. Should that line be counted in the original rectangle's perimeter? Explain why adding the two smaller perimeters normally overcounts the outside boundary.
16. **Optional challenge.** A rectangle is 10 cm by 7 cm. Remove a rectangular corner 4 cm wide and 3 cm deep. Find the remaining perimeter in two ways. Then compare with a top-edge notch of the same width and depth, leaving material on both sides and below it. Explain any difference without using area formulas.

## 8. Recap and exit check

A ruler gives endpoint positions; their difference gives a length. Use common units before calculating. Perimeter counts the actual boundary once; diagonals and internal joins do not belong to it. Distinguish exact problem data from measured approximations.

E1. Convert 0.65 m to cm.  
E2. Readings are 1.8 cm and 7.1 cm. Find the interval length.  
E3. Find the perimeter of a 6 cm by 4 cm rectangle.  
E4. A rectangular notch 1.5 cm deep is cut into the interior of one straight edge, leaving the rest of the figure connected. How much does the perimeter increase?

[Check the exit answers](../../solutions/foundations/05-length-and-perimeter.md#exit-check). Revisit Sections 2–3 for E1–E2 and Sections 4–5 for E3–E4.

[Next: area and square units](06-area-and-square-units.md) · [Definitions index](../../reference/definitions.md)
