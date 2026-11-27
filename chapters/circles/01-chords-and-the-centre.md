# O01 — Chords and the centre

[Previous: coordinate proofs](../coordinates/05-coordinate-proofs-and-transformation-rules.md) · [Home](../../README.md) · [Theorems](../../reference/theorems.md) · [Solutions](../../solutions/circles/01-chords-and-the-centre.md)

**Place in the book:** Part VIII, circle geometry.  
**Prerequisites:** [F03's circle vocabulary](../foundations/03-figures-and-classification.md#parts-of-a-circle), [C02's congruence criteria](../congruence/02-triangle-congruence-criteria.md), [C03's isosceles results](../congruence/03-triangle-and-quadrilateral-proofs.md), [C05's perpendicular-bisector locus](../congruence/05-why-constructions-work-and-loci.md#2-equal-distances-from-two-points), and [M02's Pythagoras and roots](../measurement/02-pythagoras-and-its-converse.md).\
**You will learn to:** prove chord-bisector relationships, compare chords by distance from the centre, distinguish arc measure from length, and check converse statements and exceptional cases.

**CAPS reference:** perpendicular-to-chord and perpendicular-bisector circle theorems have an explicit Grade 11 proof treatment. This does not date the first recognition of a chord. See the [scoped source notes](../../reference/caps-cross-reference.md#chords-and-circle-angles).

Suggested sessions: Sections 1–2 for congruence proofs, Sections 3–4 for lengths and comparisons, then Section 5 for arcs. Coordinates are available as a comparison method, but none of this chapter's proofs requires them.

## Diagnostic — choose your route

1. Must a chord pass through the centre?
2. If two right triangles have equal hypotenuses and one equal corresponding leg, which criterion applies?
3. What is the distance from a point to a line when the point lies on the line?

**Answers:** no; RHS; zero. If secure, read the theorem conditions and attempt Exercises 9–22.

<a id="chord-distance"></a>
## 1. What does distance to a chord mean?

A **[chord](../foundations/03-figures-and-classification.md#parts-of-a-circle)** joins two distinct circle points. It includes its endpoints. A **[diameter](../foundations/03-figures-and-classification.md#parts-of-a-circle)** is also a chord; it is a special case that many general arguments must retain.

> **Definition — distance from the centre to a chord.** This is the perpendicular distance from the centre to the line containing the chord. It is zero for a diameter. The theorem below shows that the perpendicular foot is on the chord, at its midpoint, so this is also the shortest distance to the chord segment.

Let O be the centre and A, B distinct circle points. If O is off line AB, draw its unique perpendicular foot M on that line. Do not assume at the start that M lies between A and B; that needs justification.

<a id="perpendicular-chord"></a>
### Theorem T-O01-01 — a perpendicular from the centre bisects the chord

**If O is off line AB and OM ⟂ AB, then AM = BM and M lies between A and B.**

First, M cannot be A or B. For example, if M = A, right triangle OAB would have equal hypotenuse OB and leg OA, contrary to Pythagoras with AB > 0. The other endpoint is similar. Thus OMA and OMB are non-degenerate right triangles. Their hypotenuses OA and OB are equal radii, and OM is common. **[RHS](../congruence/02-triangle-congruence-criteria.md#6-rhs-a-right-angle-condition-removes-a-particular-ssa-ambiguity)** gives OMA ≅ OMB, hence AM = BM. On a line there are exactly two points at a given positive distance from M, one on each side. Since A and B are distinct, they are those two points. Therefore M is the midpoint.

If O lies on AB, AB is a diameter. OA = OB already makes **O itself** the midpoint. Any line through O perpendicular to AB meets the chord there. There is no non-zero segment from O to its own foot, and no triangle OMA to use in this case.

![Equal radii and a common perpendicular leg form two right triangles on either side of the chord midpoint.](../../diagrams/circles/01-perpendicular-chord.svg)

*Figure 1. OM is a constructed perpendicular. Equal half-chord ticks record the conclusion, not an additional premise. Schematic.*

### Worked example 1 — a reason for each step

A circle has radius 10 cm. A perpendicular from its centre meets a chord at M, 6 cm from the centre. Find the whole chord.

The theorem makes M its midpoint. In right triangle OMA, **AM² = OA² − OM² = 100 − 36 = 64**, so AM = 8 cm, taking the positive root. Thus **AB = 2AM = 16 cm**. The radius is the hypotenuse; the whole chord is not a leg of this right triangle.

<a id="chord-bisector-converses"></a>
## 2. Which converse is valid?

### Theorem T-O01-02 — midpoint and perpendicular-bisector forms

**(a) The perpendicular bisector of every chord passes through the centre.** Since OA = OB, the [equal-distance locus theorem](../congruence/05-why-constructions-work-and-loci.md#2-equal-distances-from-two-points) puts O on AB's perpendicular bisector. This includes diameters.

**(b) If M is a chord midpoint and M ≠ O, line OM is perpendicular to the chord.** The perpendicular bisector contains both O and M. Two distinct points determine its line, so that line is OM. Alternatively, SSS gives OMA ≅ OMB; their equal adjacent angles at M total 180°, making each 90°.

**(c) A line through O that bisects a non-diameter chord is its perpendicular bisector.** It passes through the distinct points O and M, so (b) applies.

The words **non-diameter** matter in (c). Every line through O meets a diameter at its midpoint O; most such lines are not perpendicular to that diameter. In (b), the expression “line OM” is undefined if M = O. Part (a) has no such problem: a diameter has a perfectly well-defined perpendicular bisector through O.

![A diameter has midpoint O; both a perpendicular line and a slanted line pass through that midpoint.](../../diagrams/circles/01-diameter-exception.svg)

*Figure 2. Passing through a diameter's midpoint alone does not force a right angle. Both drawn lines meet the diameter at O. Schematic.*

### Worked example 2 — find an unknown centre

Only a circular rim is visible. Mark three distinct points A, B, C on it and construct perpendicular bisectors of AB and AC. Their intersection is O.

Each bisector contains the actual centre by T-O01-02(a). Three distinct points on a circle are non-collinear: a line meets the circle at at most two points, as follows from the chord-midpoint/Pythagoras argument in Section 3. Their bisectors therefore have the unique intersection already established in [C05's circumcentre theorem](../congruence/05-why-constructions-work-and-loci.md#10-equal-distances-from-three-non-collinear-points). With radius OA, this recovers the circle. You do not need chords that look like diameters.

![Two chord perpendicular bisectors meet at the centre of a circle; the original chords need not be parallel or equal.](../../diagrams/circles/01-locate-centre.svg)

*Figure 3. Two different chord bisectors locate the centre. A third supplies a useful physical accuracy check. Schematic.*

<a id="chord-length-distance"></a>
## 3. A single relation connects radius, chord and distance

Write r for the radius, c for the **whole chord length**, d for its distance from O, and h = c/2 for its half-length. Here r > 0, c > 0 and 0 ≤ d < r.

### Theorem T-O01-03 — chord length and centre distance

For a non-diameter, T-O01-01 gives a right triangle with legs d and c/2 and hypotenuse r. Therefore

$$\left(\frac c2\right)^2+d^2=r^2,\qquad c=2\sqrt{r^2-d^2},\qquad d=\sqrt{r^2-\frac{c^2}{4}}.$$

For a diameter d = 0 and c = 2r, so the same equations hold directly without a non-degenerate right triangle. The restrictions are **0 < c ≤ 2r** and **0 ≤ d < r**. A proposed d = r gives just a touching point, not a chord with distinct endpoints. A d > r gives no intersection.

More generally, on any line whose foot from O is M, a circle point X must satisfy MX² = r² − OM², with the zero-foot case read directly along a diameter and X = M checked by its direct centre distance. There are at most two such positions on the line, one at each signed distance from M, or just M when the right side is zero. This also justifies the line-intersection fact used in Worked example 2. The foot need not have been obtained from an existing chord to apply this calculation.

![A radius thirteen and a centre distance five give a half chord twelve and whole chord twenty-four.](../../diagrams/circles/01-chord-length.svg)

*Figure 4. The radius 13 is the hypotenuse of each 5–12–13 triangle. The whole chord is 24, not 12. Lengths in one common unit; schematic.*

### Worked example 3 — recover the radius

A chord is 24 cm long and lies 5 cm from the centre. Then h = 12 cm and **r² = 12² + 5² = 169**, so **r = 13 cm**. The diameter is 26 cm. It is sensible that the 24 cm chord is shorter than this diameter.

<a id="equal-chords-distance"></a>
## 4. Equal chords, and which chord is longer

### Theorem T-O01-04 — equal chords and equal distances

**Within one circle, or in circles of equal radius, two chords have equal lengths if and only if they have equal distances from their respective centres.**

With a common r, the relation h² + d² = r² shows that equal h gives equal d², and equal d gives equal h². Both lengths are non-negative, so equality of their squares gives equality of the lengths. This proves **both implications**, including diameter cases.

There is also a useful congruence proof for two non-diameter chords AB and CD. If AB = CD, their halves AM = CN and radii OA = OC match, so RHS gives OMA ≅ ONC and OM = ON. Conversely, if OM = ON, equal hypotenuses and these equal legs give RHS, so AM = CN and AB = CD. Diameters must still be handled separately.

**Ordering:** for fixed r, if 0 ≤ d₁ < d₂ < r, then r² − d₁² > r² − d₂². Positive square roots preserve this order, hence **c₁ > c₂**. The chord nearer the centre is longer. In particular, a diameter is a longest chord. Subscripts 1 and 2 merely identify the two measurements; they do not mean powers.

![Two horizontal chords at different distances from the same centre show that the nearer chord is longer.](../../diagrams/circles/01-compare-chords.svg)

*Figure 5. In radius 13, distances 5 and 12 produce chord lengths 24 and 10. The conclusion depends on a common radius. Schematic.*

### Worked example 4 — test a missing hypothesis

In circles of radii 5 cm and 13 cm, place chords 3 cm from their respective centres. Their lengths are **2√(25 − 9) = 8 cm** and **2√(169 − 9) = 8√10 cm**. Equal centre distances have not produced equal chords. “In the same circle or congruent circles” is part of the theorem, not decoration.

<a id="minor-major-arcs"></a>
## 5. Chords and the arcs between their endpoints

> **Definitions — minor arc, major arc and arc degree measure.** For non-diametrical endpoints A and B, the shorter connecting arc is the **minor arc** and the longer is the **major arc**. The degree measure of a specified arc is the measure of the central turn sweeping along that arc. Minor arcs have measure less than 180°; major arcs greater than 180°. Diametrically opposite endpoints give two semicircular arcs, each of measure 180°, with neither called minor or major here.

Arc degree measure is an **angle**, not an arc length. Radius 3 cm and radius 30 cm circles can both have a 60° arc, with different lengths. The relation to length was derived in [M03](../measurement/03-measuring-circles.md#4-arcs-and-sectors).

Use $\widehat{AXB}$, read “arc A through X to B”, when X is a third circle point selecting the route. A two-letter arc name needs an explicit minor/major or other route convention. The ordinary non-reflex angle ∠AOB gives the minor-arc measure, except that diametrical endpoints give 180°. For the major arc, use the **reflex** central reading instead.

### Theorem T-O01-05 — equal chords and equal minor central angles

**In one circle or equal-radius circles, non-diameter chords have equal lengths if and only if their minor central angles are equal.** Join each pair of endpoints to its centre. The two radius–radius–chord triangles are non-degenerate. Equal chords give **SSS**, hence equal included central angles. Equal central angles give **SAS**, hence equal chords. Thus their minor arcs have equal degree measures; their major arcs do too, by subtraction from 360°.

Diameters have the common central reading 180° and length 2r directly. No triangle with a diameter and the centre is non-degenerate. A diameter cannot share its length with a non-diameter by T-O01-03, so the equivalence extends when the 180° case is stated separately.

![A chord bounds a minor arc and a major arc; a marked point on the major arc selects it unambiguously.](../../diagrams/circles/01-arcs-and-central-angles.svg)

*Figure 6. Minor arc AB measures 120°; arc AXB measures 240°. Both have the same endpoints and chord. Schematic.*

### Worked example 5 — link equal chords to angle information

AB = CD in the same circle. The minor central angle AOB is 74°. Then the minor central angle COD is **74°**, and the major arc from C to D measures **360° − 74° = 286°**. Equal chords do not make a minor arc equal to a major arc. The route must match.

## 6. Exercises

Give the applicable theorem and check its hypotheses. Exercises 1–8 practise lengths; 9–21 include converse and proof work. Exercise 22 is optional. [Full solutions](../../solutions/circles/01-chords-and-the-centre.md) show the reasoning.

1. Radius 17 cm, centre-to-chord perpendicular distance 8 cm. Find the half-chord and whole chord.
2. A chord of length 16 cm lies 6 cm from the centre. Find the radius and diameter.
3. Radius 10 cm, chord length 12 cm. Find the centre distance.
4. Radius 7 cm, chord distance 3 cm. Give the exact chord length and an approximation to two decimal places.
5. For radius 5 cm, classify line distances d = 0, 4, 5, 6 cm: diameter chord, non-diameter chord, one touching point, or no intersection. Find the chord lengths when they exist.
6. Two chords of one radius-13 circle have distances 5 and 12 cm. Find their lengths and identify the longer chord.
7. Two equal chords in a radius-10 circle each have length 16 cm. Find their distances. Must the chord lines be parallel?
8. A circle has a 14 cm chord whose midpoint is 24 cm from its centre. Find the radius.
9. AB is a non-diameter chord with midpoint M. OA = OB = 15 cm and AM = 9 cm. Find OM and explain why the angle at M is right.
10. Prove that a chord's perpendicular bisector passes through the centre, including when the chord is a diameter.
11. **Error analysis.** “Every line from the centre that bisects a chord is perpendicular to it.” Give a counterexample and repair the statement.
12. A circle has radius 8 cm. Can it have chords of lengths (a) 16 cm, (b) 17 cm, (c) 0 cm? Use the book's chord definition.
13. Is equal chord length enough to conclude equal centre distances in circles of different radii? Use a length-8 chord in circles of radii 5 and 10 cm.
14. **Prove** the nearer-chord ordering for a fixed radius, including the diameter case.
15. Explain why “distance to a chord” can be measured to its complete line without changing the shortest distance to the chord segment.
16. Equal chords AB and CD are in one circle; minor angle AOB is 112°. Find minor angle COD and both major-arc measures.
17. A minor arc AB measures 85°. Find its major-arc degree measure. Is its minor-arc length necessarily 85 cm?
18. **Prove** equal minor central angles imply equal chords in equal-radius circles. Why is the 180° case separate?
19. Explain why the bisectors of two distinct parallel chords cannot locate the centre as a unique intersection. What additional chord would work?
20. Two distinct chords of the same circle have the same midpoint M. Prove that M must be the centre and both chords are diameters.
21. A 10 cm chord and a 24 cm chord lie in the same circle, respectively 12 cm and 5 cm from O. Check that the two data sets give a consistent radius.
22. **Optional challenge — two parallel chords.** A radius-13 circle has parallel chords of lengths 24 cm and 10 cm. Find all possible distances between their lines. Explain why there are two possibilities.

## 7. Recap and exit check

A perpendicular from the centre bisects a chord; a chord's perpendicular bisector contains the centre. Joining the centre to a chord midpoint specifies a perpendicular line only when the two points differ. For a fixed radius, **(c/2)² + d² = r²** governs both equality and order. A chord's two arcs must be distinguished before using angle information.

E1. Radius 15 cm, chord distance 9 cm: find the chord.  
E2. What is wrong with naming the line OM when a diameter has midpoint M = O?  
E3. Equal chords in equal-radius circles have what relationship between centre distances?  
E4. Minor arc AB measures 140°. What does its major arc measure?

Check the [exit answers](../../solutions/circles/01-chords-and-the-centre.md#exit-check) before continuing.

[Next: angles subtended by arcs and chords](02-angles-subtended-by-arcs-and-chords.md) · [Revise perpendicular-bisector loci](../congruence/05-why-constructions-work-and-loci.md#2-equal-distances-from-two-points)
