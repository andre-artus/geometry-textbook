# C04 — Straightedge-and-compass constructions

[Previous: triangle and quadrilateral proofs](03-triangle-and-quadrilateral-proofs.md) · [Home](../../README.md) · [Solutions](../../solutions/congruence/04-straightedge-and-compass-constructions.md)

**Place in the book:** Part III, congruence, constructions and geometric proof.  
**Prerequisites:** [C03's triangle and quadrilateral results](03-triangle-and-quadrilateral-proofs.md), [circle vocabulary](../foundations/03-figures-and-classification.md#parts-of-a-circle), and [length and measurement](../foundations/05-length-and-perimeter.md).\
**You will learn to:** carry out exact geometric procedures, retain the marks that explain them, check admissible data, and distinguish a construction from a measurement sketch.

**CAPS reference:** Grade 8 includes bisectors, perpendiculars and constructing 30°, 45°, 60° and their multiples without a protractor. This dates the specified treatment, not first experience with drawing instruments. See the [construction notes](../../reference/caps-cross-reference.md#construction-procedures-and-their-justification). The book's exact tool model and proofs are stated separately.

## Diagnostic — choose your route

1. Does measuring 45° with a protractor establish an exact angle-bisector construction?
2. What two conditions define a perpendicular bisector of AB?
3. Does SSS guarantee a triangle with lengths 2, 3 and 8?

**Answers:** no; perpendicular to AB and through its midpoint; no—SSS compares existing non-degenerate triangles. If these are familiar, read the tool model and existence foundations, then try Exercises 9–18. Work with actual instruments as well as following the diagrams.

<a id="construction-tools"></a>
## 1. The permitted tools and the intended result

> **Definitions — straightedge-and-compass construction.** A straightedge draws the line through two known distinct points; its graduations are not used for measurement. A compass draws a circle with a known centre and a radius equal to an available segment length. A construction is a finite procedure using those operations and intersections of the lines and circles obtained.

We allow a compass opening to be retained and transferred to a new centre. If a problem supplies a numerical length such as 6 cm, first prepare that input segment with a ruler. The subsequent geometric steps use its length; they do not discover the exact location of a new point by reading ruler graduations. A given angle is likewise supplied as a geometric angle to copy, or as a special angle whose construction has been justified.

The mathematical model uses ideal lines, circles and intersections. A pencil drawing has thickness and instrument error. A successful practical construction approximates the model; its proof explains the exact model. Measuring the finished drawing is a useful error check, not the proof.

Keep light construction arcs, label centres and intersections, and distinguish given data from conclusions. A circle arc is enough if it retains every intersection the procedure needs. Extend a line when required: a straightedge line is not restricted to the visible segment between the original points.

<a id="construction-foundations"></a>
## 2. State the existence facts we use

The congruence criteria establish sufficient matching data for existing triangles. They do not, on their own, prove that circles or forward rays meet. In addition to [C01's placement facts](01-congruence-and-correspondence.md#elementary-placement-facts-used-in-congruence-proofs) and the Euclidean parallel-line foundations, we explicitly accept these elementary existence facts here.

> **Accepted foundation E-CX1 — two circles with distinct centres.** Let their positive radii be r and s and the positive centre separation be d. There are two intersection points, one on each side of the centre line, precisely when the difference between the radii is less than d and d is less than their sum. There is one intersection on the centre line when d equals their sum or their positive difference. Otherwise there are no intersections.

The “difference between the radii” means the larger minus the smaller, always non-negative. Equal radii have difference zero. Coincident centres are excluded from this statement; identical circles have every point in common, not two intersections.

> **Accepted foundation E-CX2 — a sufficiently large circle cuts a line.** A circle whose centre is off a line meets it in two distinct points when its radius is sufficiently large. A circle centred on a line meets it once in each direction from its centre, at its radius distance.

> **Accepted foundation E-CX3 — meeting angle rays.** At the ends of a positive base segment AB, choose rays in the same half-plane making positive interior openings α and β from AB and BA. If α + β is less than 180°, the forward rays meet in that half-plane.

These are accepted parts of our elementary Euclidean model, not theorems claimed to follow from one diagram. [C05](05-why-constructions-work-and-loci.md) will distinguish their existence role from the uniqueness supplied by congruence. We do not require Pythagoras or later circle-angle theorems for this batch.

<a id="copy-length-angle"></a>
## 3. Copy a length and an angle

**Copy a segment length.** Given segment AB, new point O and a chosen ray from O, set the compass to AB. Its circle centred at O meets the ray at one point D. Then OD = AB by the circle definition and C01's ray-placement fact.

**Copy an ordinary angle, strictly between 0° and 180°.** Let its vertex be V.

1. Draw a circle centred at V with any positive radius. Its intersections with the two arms are A and B.
2. At the new vertex O, draw a circle with that same radius. Let D be its intersection with the chosen starting ray.
3. Set the compass to AB and draw an arc centred at D, meeting the circle centred at O at E on the chosen side of line OD.
4. Draw ray OE. The copied angle is DOE.

The two circles in step 3 have two intersections because the source triangle VAB is non-degenerate and the same three lengths are being reproduced. This uses E-CX1; [C05's SSS argument](05-why-constructions-work-and-loci.md#3-prove-the-copied-angle-and-angle-bisector) proves the angle equality. Choose the half-plane before selecting E, or you may copy the angle on the unintended side.

![An angle is copied by preserving the two equal radii from its vertex and the chord joining their intersections with the arms.](../../diagrams/congruence/04-copy-angle.svg)

*Figure 1. VA = VB = OD = OE, and chord AB is copied as DE. Construction circles and arcs carry length information; their shape on the page does not establish the angle equality. Schematic.*

<a id="perpendicular-bisector-construction"></a>
## 4. Construct a segment's perpendicular bisector

Given distinct A and B:

1. Use **the same radius** at A and B, greater than half AB. Choosing radius AB always works.
2. Draw the two circles or sufficient arcs. Name their intersections X and Y, on opposite sides of AB.
3. Draw line XY. Name its intersection with AB as M.

Line XY is the **[perpendicular bisector](01-congruence-and-correspondence.md#bisecting-a-segment-and-its-perpendicular-bisector)**, and M is the midpoint. The equal compass openings give XA = XB and YA = YB; [C05 proves why those equalities force the required line](05-why-constructions-work-and-loci.md#2-equal-distances-from-two-points).

![Equal-radius circles centred at A and B meet above and below AB at X and Y; their join crosses AB at midpoint M.](../../diagrams/congruence/04-perpendicular-bisector.svg)

*Figure 2. The circle radii are equal and longer than half AB. Midpoint and perpendicularity are conclusions. The right-angle mark indicates the completed result. Schematic.*

**Failure check.** A radius equal to half AB produces only one intersection, M; it cannot supply distinct X/Y for a line. A smaller radius produces none. Unequal radii do not give both equal-distance conditions, even if their circles happen to meet twice.

<a id="perpendicular-constructions"></a>
## 5. Perpendiculars and a parallel through a point

**Perpendicular at P on a line.** Draw a circle centred at P meeting the line at A/B in opposite directions. Then PA = PB and P is the midpoint of AB. Construct AB's perpendicular bisector as above. It passes through P and is the required perpendicular.

**Perpendicular from P off a line.** Draw a circle centred at P large enough to meet the line at distinct A/B. Draw circles centred at A and B with radius AP = BP. They meet at P and a second point Q. Draw PQ. It is the perpendicular bisector of AB, hence perpendicular to the given line. Its intersection H with the line is the perpendicular foot.

### Perpendicular foot

> **Definition — perpendicular foot.** The foot from a point to a line is the point where the perpendicular through that point meets the line. For a point already on the line, the foot is the point itself.

![One construction makes a perpendicular at a point on a line; another joins two equidistant points to make a perpendicular from an external point.](../../diagrams/congruence/04-perpendiculars.svg)

*Figure 3. In the left panel P is the known midpoint of AB. In the right, PA = PB and QA = QB come from circle radii; P/Q lie on opposite sides of AB. Right angles show completed results. Schematic.*

**Parallel through an external point P.** Construct a perpendicular from P to the given line. At P construct a perpendicular to that new line. The original line and the final line are distinct and perpendicular to one transversal, so they are parallel by [T-A02-05](../angles/02-parallel-lines-and-transversals.md#corollary-t-a02-05--two-distinct-coplanar-lines-perpendicular-to-the-same-transversal-are-parallel). The external-point condition keeps the final line distinct from the original.

<a id="angle-bisector-construction"></a>
## 6. Bisect an angle; obtain special angles

For an angle with vertex V and opening strictly between 0° and 180°:

1. A circle centred at V meets the two arms at A and B, so VA = VB.
2. Draw circles centred at A and B, **both with radius VA**. One intersection is V; name the other X.
3. Draw ray VX. It is the internal **[angle bisector](../angles/01-angles-at-a-point-and-on-a-line.md#angle-bisector)**.

Using exactly this radius makes the instruction “the other intersection” unambiguous. [C05 proves](05-why-constructions-work-and-loci.md#theorem-t-c05-03--c04s-ray-vx-is-the-internal-angle-bisector) both the equal-angle result and why VX is the internal ray.

![Equal radii VA and VB locate A and B on an angle's arms. Equal circles centred at A and B meet at V and X, and ray VX bisects the angle.](../../diagrams/congruence/04-angle-bisector.svg)

*Figure 4. VA = VB = AX = BX. X is the intersection distinct from V. The ray from V through X divides the intended interior angle. Schematic.*

**60°:** construct an equilateral triangle on AB using circles centred at A/B with radius AB. Its angles are 60° by [T-C03-01](03-triangle-and-quadrilateral-proofs.md#2-isosceles-results-and-their-converses).\
**30°:** bisect that 60° angle.  
**90°:** use a perpendicular construction.  
**45°:** bisect a right angle.

Copy and place these angles consecutively when a required multiple or sum is needed. For example, 120° is two successive 60° openings, or the supplement of 60°. A construction for these angles does not establish a procedure for every arbitrarily requested numerical angle.

<a id="triangle-constructions"></a>
## 7. Construct triangles and check the inputs

### Worked example 1 — SSS with lengths 7, 5 and 4 cm

Draw AB = 7 cm. Draw a circle centred at A with radius 5 cm and one centred at B with radius 4 cm. Their radius difference is 1 cm and their sum is 9 cm. Since **1 < 7 < 9**, E-CX1 gives two intersections, one on each side of AB. Choose C on the specified side and join AC/BC. Then AC = 5 cm and BC = 4 cm.

The two choices are reflected copies and therefore congruent. Specifying the side chooses one location; SSS establishes uniqueness up to congruence, rather than uniqueness of position in the plane.

![Circles of radii 5 and 4 on a base of length 7 meet at two reflected positions for the third vertex of an SSS triangle.](../../diagrams/congruence/04-sss-existence.svg)

*Figure 5. Exact input lengths in centimetres. The off-base intersections give two congruent triangles. A flat intersection would not give a non-degenerate triangle. Schematic.*

> **Triangle existence check.** Three positive lengths form a non-degenerate triangle precisely when each is less than the sum of the other two. Equivalently, the largest must be **strictly less** than the sum of the remaining two. This is the strict triangle inequality; [C05 states exactly how it follows from E-CX1](05-why-constructions-work-and-loci.md#5-existence-and-uniqueness-for-triangle-constructions).

Thus 2, 3, 5 gives a flat boundary case; 2, 3, 6 gives no triangle. Congruence criteria cannot repair inadmissible input data.

### Worked example 2 — SAS and ASA

**SAS:** to construct AB = 6 cm, AC = 4 cm and angle BAC = 60°, draw AB, construct the 60° ray at A on the required side, and locate C at radius 4 cm on that ray. Join BC. The positive side lengths and angle strictly between 0°/180° give a non-degenerate triangle. SAS establishes uniqueness under the correspondence.

**ASA:** given AB = 6 cm and supplied angles A = 50°, B = 65°, copy those angles from rays AB and BA into the same half-plane. Their sum is 115°, so E-CX3 gives their intersection C; join the sides. The remaining angle is 65° by the triangle sum, and ASA establishes uniqueness up to congruence. Copy the supplied angles; a numerical label alone is not a straightedge-and-compass procedure for producing an arbitrary angle.

### Worked example 3 — RHS without Pythagoras

Given hypotenuse AC = 5 cm and leg AB = 3 cm, draw AB and construct the perpendicular at B. A circle centred at A with radius 5 cm meets that line at two points, one on each side of AB; select C on the requested side. The resulting right triangle has the prescribed hypotenuse and leg. One can ensure these intersections exist by first constructing the SSS isosceles triangle with sides 5, 5 and base 6: its apex-to-base-midpoint perpendicular has exactly this arrangement after placement. No missing leg needs to be calculated.

A non-degenerate right triangle requires the proposed hypotenuse to be **longer than** the given positive leg. Equality would put C at B; a shorter proposed hypotenuse cannot reach the perpendicular line. [C05 justifies the condition using the same doubled-base construction](05-why-constructions-work-and-loci.md#5-existence-and-uniqueness-for-triangle-constructions).

<a id="rectangle-construction"></a>
## 8. Construct a rectangle with prescribed adjacent sides

For a 6 cm by 4 cm rectangle:

1. Draw AB = 6 cm and erect perpendiculars at A and B.
2. On the chosen side of AB, mark D on A's perpendicular with AD = 4 cm.
3. At D construct the perpendicular to AD; let it meet B's perpendicular at C.
4. Join the boundary A–B–C–D–A.

The line through D is parallel to AB by the common-perpendicular result. The two initial perpendiculars are parallel to each other; the line through D meets B's perpendicular. [C05 proves rectangle membership and the resulting side lengths](05-why-constructions-work-and-loci.md#6-prove-the-rectangle-procedure). Equal inputs 6 cm and 6 cm would give a square.

![A rectangle is built from a base AB, perpendiculars at A and B, and a perpendicular through D meeting the second line at C.](../../diagrams/congruence/04-rectangle-construction.svg)

*Figure 6. AB = 6 cm and AD = 4 cm are inputs. Perpendicular constructions create the other sides. Opposite-side lengths are consequences, not extra ruler measurements. Schematic.*

## 9. Exercises

Keep and label construction arcs. Give the radius or angle data used at each step. Measurements of your drawing may check accuracy but do not replace the requested reasons. [Full solutions](../../solutions/congruence/04-straightedge-and-compass-constructions.md) describe the procedures and checks; C05 supplies their general proofs.

1. Explain the difference between a straightedge and a ruler used to read lengths. How is a supplied 7 cm input segment prepared without changing the later construction rules?
2. Copy a supplied segment AB onto a chosen ray from O. State why the selected point is unique on that ray.
3. Copy a supplied 70° angle to a new vertex on a specified side of a starting line. List the three side equalities that will support SSS. Must you construct 70° from scratch?
4. Construct the perpendicular bisector of AB = 8 cm using radius 8 cm. Which compass equalities are available before any right-angle conclusion?
5. Repeat the circle-intersection check for AB = 8 cm using equal radii (a) 3 cm, (b) 4 cm, (c) 5 cm. Which supplies two points for the bisector line?
6. Construct a perpendicular at a given point P on a line. Explain how you obtain a segment whose midpoint is already P.
7. Construct a perpendicular from P off a line. Explain why P is already one intersection of the two equal circles centred at A/B.
8. Construct a parallel to a given line through an external point. Name the theorem that justifies the double-perpendicular procedure.
9. Bisect a supplied 110° angle using the stated common radius VA. Identify the second circle intersection and calculate the resulting angle measures.
10. Give construction chains for 30°, 45°, 60°, 90° and 120°. Identify where the equal-angle or equilateral theorem enters.
11. Construct an SSS triangle with AB = 7 cm, AC = 5 cm and BC = 4 cm. Check existence and describe the two possible third-vertex positions.
12. Decide whether each positive side list admits a non-degenerate triangle: (a) 3, 4, 6; (b) 3, 4, 7; (c) 3, 4, 8; (d) 5, 5, 2. Explain the strict comparison.
13. Construct the SAS triangle with AB = 6 cm, AC = 4 cm and angle A = 60°. What changes if the chosen opening is 180°?
14. Construct an ASA triangle from base AB = 6 cm and supplied angles A = 50°, B = 65°. Find C. Explain why base angles 100° and 85° cannot describe such a triangle.
15. Construct a right triangle with hypotenuse 5 cm and one leg 3 cm, without calculating the other leg. Why are proposed hypotenuse/leg pairs 3/3 and 2/3 inadmissible?
16. Construct a 6 cm by 4 cm rectangle using perpendiculars. Which side lengths are inputs, and which follow later from the rectangle theorem? How would you obtain a square?
17. **Error analysis.** A learner uses radius 5 cm at A and 6 cm at B to bisect AB = 8 cm. The circles meet twice. Why does that fact alone not validate the bisector claim?
18. **Optional challenge.** Audit the instruction “draw the circles, join their intersections, and measure 90°”. Rewrite it as a construction specification that names the inputs, gives a sufficient radius choice, states the intended output and separates the later proof from a practical check.

## 10. Recap and exit check

Exact constructions transfer lengths and angles through lines, circles and specified intersections. Keep the equalities visible. Check that intersections exist, choose the intended branch and distinguish position from congruence. The existence foundations are explicit; C05 proves the claimed outputs.

E1. What must be true of equal circle radii to get two intersections when their centres are A/B?  
E2. What radius does this chapter use at A/B in its angle-bisector procedure?  
E3. Can lengths 4, 6 and 10 form a non-degenerate triangle?  
E4. Does a protractor reading of 90° prove a general perpendicular-construction theorem?

[Check the exit answers](../../solutions/congruence/04-straightedge-and-compass-constructions.md#exit-check).

[Next: why constructions work; loci](05-why-constructions-work-and-loci.md) · [Definitions index](../../reference/definitions.md)
