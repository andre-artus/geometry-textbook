# O02 — Angles subtended by arcs and chords

[Previous: chords and the centre](01-chords-and-the-centre.md) · [Home](../../README.md) · [Theorems](../../reference/theorems.md) · [Solutions](../../solutions/circles/02-angles-subtended-by-arcs-and-chords.md)

**Place in the book:** Part VIII, circle geometry.  
**Prerequisites:** [O01's chords and specified arcs](01-chords-and-the-centre.md), [A03's triangle angle theorems](../angles/03-triangle-angle-theorems.md), [C03's isosceles theorem](../congruence/03-triangle-and-quadrilateral-proofs.md), and [S03's hypotenuse-midpoint result](../similarity/03-midpoints-medians-and-right-triangles.md#5-the-hypotenuse-midpoint) for the semicircle converse. [K02–K03](../coordinates/03-slope-lines-and-intersections.md) support the coordinate comparison in Worked example 5 and Exercise 21.\
**You will learn to:** identify the arc intercepted by an angle, prove the centre–circumference relationship in all positions, prove the interior intersecting-chord angle formula, use same-segment and semicircle results, and distinguish a theorem from a test that needs its converse.

**CAPS reference:** centre/circumference and same-side chord-angle theorems have an explicit Grade 11 proof treatment. Our intercepted-arc formulation includes reflex central readings. See the [scoped source notes](../../reference/caps-cross-reference.md#chords-and-circle-angles).

Suggested sessions: Section 1 for the language, Sections 2–3 for the proof and arc choices, then Sections 4–6 for consequences, interior intersections and mixed applications. Read the proof even if the numerical rule is familiar.

## Diagnostic — choose your route

1. An angle is named ∠APB. Which letter names its vertex?
2. Two arcs share endpoints and have total degree measure 360°. One measures 130°. What does the other measure?
3. In an isosceles triangle with vertex angle 100°, find each base angle.

**Answers:** P; 230°; 40°. If secure, concentrate on the positional cases, then attempt Exercises 9–28.

<a id="inscribed-angle"></a>
## 1. Name the endpoints, vertex and arc

> **Definitions — inscribed angle and intercepted arc.** For three distinct circle points A, P, B, the ordinary interior angle ∠APB is an **inscribed angle**, also called an angle at the circumference. Its arms follow chords PA and PB. Its **intercepted arc** is the arc from A to B that does **not** contain P.

The points are non-collinear, since a line meets a circle at at most two points, as established in [O01](01-chords-and-the-centre.md#3-a-single-relation-connects-radius-chord-and-distance). Thus **0° < ∠APB < 180°**. The intercepted arc may be minor, major or semicircular.

We say the chord or arc **subtends** this angle at P: its endpoints determine the two arms from P. Always identify the vertex. Chord AB subtends ∠APB, not ∠PAB. An angle at O is a **[central angle](../measurement/03-measuring-circles.md#4-arcs-and-sectors)**, rather than an inscribed angle.

![One chord determines a minor arc and a major arc; the inscribed angle uses the arc not containing its vertex.](../../diagrams/circles/02-intercepted-arcs.svg)

*Figure 1. With P on the major arc, the intercepted minor arc has measure 120°. With Q on the minor arc, the intercepted major arc has measure 240°. The angles at P and Q will differ. Schematic.*

Write α (alpha) for the intercepted arc's degree measure and β (beta) for the inscribed angle's measure. These letters describe numbers measured in degrees. For an α > 180°, the corresponding angle at O is the **reflex** central angle. Plain ∠AOB normally means the non-reflex reading, so attach the word “reflex” or specify the arc whenever necessary.


<a id="arc-measure-notation"></a>
### Central, inscribed and inside: distinguish the vertex

Write $m\angle APB$ for the **measure** of the angle, and $m\widehat{AB}$ for the **degree measure of a specified arc**. Read the hat as “arc”; $m$ means “measure”. Two letters alone can be ambiguous because A and B bound two arcs. Add “minor”, “major”, “the arc not containing P”, or a third point: $\widehat{ACB}$ is the arc from A to B **through C**. Arc degree measure is an angle measure, not the arc length in centimetres. The relation to length is explained in [M03](../measurement/03-measuring-circles.md#4-arcs-and-sectors).

A **[central angle](../measurement/03-measuring-circles.md#4-arcs-and-sectors)** has its vertex at O and arms along radii. The degree measure of its chosen arc is **defined by the central turn following that arc**. Thus a central turn along a 72° arc measures 72°; a turn following the other arc measures 288°. No halving is involved. Ordinary non-reflex $\angle AOB$ selects the reading at most 180°, so a larger specified turn must be called reflex.

An **[inscribed angle](#1-name-the-endpoints-vertex-and-arc)** has its vertex P **on the circle**, with distinct endpoints A and B. Its intercepted arc excludes P. The claim that its measure is **half** the arc measure requires proof; Section 2 supplies it. For the same 72° minor arc, a vertex on the other arc gives 36°. A vertex on that 72° arc instead intercepts 288° and gives 144°.

An angle with vertex **strictly inside** the circle, away from O in general, is not an inscribed angle. When its arms are parts of intersecting chords, it uses **two opposite intercepted arcs**, as proved in [Section 6](#6-two-chords-intersect-strictly-inside-the-circle). A central angle is a special inside case, but it has the simpler direct arc convention above. An angle with vertex **outside** the circle uses a different formula, developed after tangents in [O04](04-tangents.md#6-two-secants-meet-outside-the-circle). These positions are hypotheses, not interchangeable labels.

<a id="centre-circumference"></a>
## 2. Why the angle at the circumference is half the intercepted arc

### Theorem T-O02-01 — centre–circumference theorem

**Let A, P, B be three distinct points on a circle with centre O. If the arc AB not containing P has degree measure α, then ∠APB = α/2.** Equivalently, the central turn along that same intercepted arc is twice the angle at P.

The words **same intercepted arc** specify the central reading. The theorem does not say that the smaller central angle is always twice the angle at P.

### A diameter supplies the first case

Draw the diameter from P through O to its other endpoint D. For any circle point X other than P or D, triangle POX is isosceles because OP = OX. Let its non-reflex central angle POX be θ. Its two base angles are each **(180° − θ)/2**. Since ray PD follows ray PO,

$$\angle XPD=\frac{180^\circ-\theta}{2}.$$

Within the semicircle from P to D containing X, arc PX has measure θ and the remaining arc XD has measure **180° − θ**. That XD arc does not contain P. We have therefore proved the theorem when one chord arm is the diameter PD. If X = D, the angle and the residual arc are both zero; this is a bookkeeping boundary case, not an inscribed triangle with repeated vertices.

Now apply this observation to A and B. Every point other than P, D lies on one of the two open semicircles determined by diameter PD. There are three possibilities.

![Three circle diagrams show a diameter inside an inscribed angle, outside it, or along one arm.](../../diagrams/circles/02-proof-cases.svg)

*Figure 2. The auxiliary diameter covers all positions: add the two small angles, subtract them, or use the diameter-arm case directly. O is respectively inside the angle, outside it, or on one arm. Schematic.*

**Case 1 — A and B are on opposite sides of line PD.** Ray PD lies inside ∠APB. The intercepted arc AB passes through D. If u = ∠APD and v = ∠DPB, its two arc pieces AD and DB have measures 2u and 2v by the diameter observation. Angle and arc addition give

$$\beta=u+v,\qquad \alpha=2u+2v=2\beta.$$

This includes an intercepted arc greater than 180°; u and v are each acute but their sum can exceed 90°.

**Case 2 — A and B lie on the same side of line PD.** Their intercepted arc is the arc between them within that semicircle; it does not pass through D or P. The angle ∠APB is the difference of the two angles between PA/PB and PD. Likewise, its arc is the difference of the two arcs from A/B to D. For example, if u = ∠APD > v = ∠BPD, then

$$\beta=u-v,\qquad \alpha=2u-2v=2\beta.$$

If v > u, exchange the names in this calculation. Since distinct A and B give distinct rays from P, equality cannot occur here. This is the case in which O lies outside the angle; adding would give the wrong answer.

**Case 3 — D is A or B.** One arm is the diameter ray, so the initial isosceles calculation proves the claim directly. These cases exhaust the positions, completing the proof. We used triangle angles, equal radii and addition/subtraction, without cyclic-quadrilateral or tangent theorems.

### Worked example 1 — use the full arc instruction

Minor arc AB measures 126°. For P on the major arc, the intercepted arc is minor, so **∠APB = 126°/2 = 63°**. For Q on the minor arc, the intercepted arc is major, so **∠AQB = (360° − 126°)/2 = 117°**.

The central rays are the same in both problems. The required central reading changes from 126° to its reflex reading 234° when the vertex changes sides.

<a id="reflex-central-choice"></a>
## 3. Make reflex readings visible

Suppose ∠APB = 120°. Its intercepted arc measures **240°**. The smaller central angle AOB measures **360° − 240° = 120°**, not 240°. The equality of the smaller central angle and this particular inscribed angle is a coincidence of these numbers, not a replacement rule.

![An obtuse inscribed angle of one hundred twenty degrees intercepts a major arc of two hundred forty degrees.](../../diagrams/circles/02-reflex-central.svg)

*Figure 3. The central turn paired with the 120° inscribed angle is the marked reflex 240° turn. The ordinary central reading is 120°. Schematic.*

### Worked example 2 — a subtraction proof you can check

In Case 2 of Figure 2, ∠APD = 60° and ∠BPD = 30°. The rays PA and PB lie on the same side of PD. Therefore **∠APB = 60° − 30° = 30°**. The arcs AD and BD not containing P measure 120° and 60°, so their difference is the intercepted 60° arc AB. Half of 60° is 30°, agreeing with the direct angle subtraction.

An instruction to “draw a line to the centre, then add the two angles” is incomplete. You must first decide which rays and arc pieces lie between which others.

<a id="same-segment"></a>
## 4. Angles in the same segment

> **Definition — circular segment.** A chord divides its disk into two regions, each bounded by that chord and one connecting arc. Each is a circular segment, including its boundary. This curved region is different from a line segment. For angles “in the same segment”, their distinct vertices lie on the same open arc of the chord, with the chord endpoints excluded.

### Theorem T-O02-02 — same-segment theorem

**If A, B, P, Q are distinct points of one circle, and P and Q lie on the same side of line AB, then ∠APB = ∠AQB.**

Their vertices lie on the same open arc AB, so both angles intercept the other arc. T-O02-01 makes each half of its degree measure. Therefore they are equal. The shorter reason is “angles in the same segment”, but the circle, common chord endpoints and vertex-side condition must all be known.

![Vertices P and Q on the same open arc see chord AB under equal angles; a vertex R on the other arc sees a different angle.](../../diagrams/circles/02-same-segment.svg)

*Figure 4. P and Q give equal 70° angles. R, on the opposite arc, gives 110°. A common chord alone is insufficient for equality. Schematic.*

**Opposite sides:** if P and R lie on opposite open arcs, their intercepted arcs together make the full circle. Thus their angles total **360°/2 = 180°**. This follows from the arc theorem directly. [O03](03-cyclic-quadrilaterals.md) develops it as the opposite-angle theorem for cyclic quadrilaterals, with converse tests.

### Worked example 3 — solve and validate an angle equation

P and Q are on the same open arc AB of a known circle. Let ∠APB = (3x + 7)° and ∠AQB = (5x − 19)°. Same-segment equality gives **3x + 7 = 5x − 19**, so **x = 13** and each angle is **46°**. Both measures lie strictly between 0° and 180°. Their common intercepted arc measures **92°**.

Without the information that all four points lie on the circle, the same-segment theorem cannot supply the equation. If instead one is trying to prove that four points are on a circle, a suitable **converse** is needed. [O03 proves that converse separately](03-cyclic-quadrilaterals.md#3-prove-the-angle-tests-before-using-them); using this forward theorem to establish its own circle hypothesis would assume the conclusion.

<a id="semicircle-angle"></a>
## 5. A diameter gives a right angle — and conversely

### Theorem T-O02-03 — angle in a semicircle and its converse

**Forward:** if AB is a diameter and P is any other point on its circle, then **∠APB = 90°**. The intercepted arc AB is a semicircle, so T-O02-01 gives 180°/2. It does not matter on which semicircle P lies.

**Converse:** if APB is a non-degenerate triangle with **∠APB = 90°**, then P lies on the circle with diameter AB. Let M be the midpoint of AB. The [right-triangle midpoint result T-S03-05](../similarity/03-midpoints-medians-and-right-triangles.md#5-the-hypotenuse-midpoint) gives **MP = MA = MB = AB/2**. Hence A, P, B all lie on the circle centred at M with radius AB/2, and AB is a diameter. Recall why that earlier result holds: completing a rectangle gives equal diagonals that bisect each other. Its proof did not use circle-angle theorems, so this dependency is not circular.

Together these statements identify a locus: **the points P with ∠APB = 90° are exactly the circle with diameter AB, excluding A and B**. At either endpoint the angle has an undefined arm, so the endpoints must be excluded.

![A diameter AB supports a right angle at P, with a right triangle whose legs are six and eight and hypotenuse ten.](../../diagrams/circles/02-semicircle.svg)

*Figure 5. Knowing AB is a diameter supplies the right angle before Pythagoras is used. Conversely, a given right angle locates P on this diameter circle. Schematic.*

### Worked example 4 — combine angle and length results

AB is a diameter of length 10 cm and P is on its circle with AP = 6 cm. The angle at P is right, so **PB² = 10² − 6² = 64**, and **PB = 8 cm**. The centre M satisfies **MP = 5 cm**. MP is the median to the hypotenuse; it need not be perpendicular to AB.

### Worked example 5 — find both possible positions

Fix AB = 10 cm. Find P with ∠APB = 90° and AP = 6 cm. The converse places P on the diameter circle, while AP = 6 places P on the circle centred at A with radius 6 cm. There are **two solutions**, reflected across AB. To see existence without guessing from a sketch, take A(0, 0), B(10, 0). The equations AP² = 36 and PB² = 64 give **x = 3.6 and y = ±4.8**. Both points satisfy the lengths and the right-angle condition, by the converse of Pythagoras. Coordinates are a comparison method here; the geometric two-circle construction gives the same pair.

![Two reflected right-triangle vertices satisfy the same endpoint and length conditions.](../../diagrams/circles/02-right-angle-locus.svg)

*Figure 6. P and Q are the two intersections. Specifying one side of AB would retain one of them. Equal horizontal and vertical scales; schematic.*


<a id="interior-chord-angle"></a>
## 6. Two chords intersect strictly inside the circle

> **Definition — interior chord-intersection angle.** Two distinct chords AB and CD cross at P strictly inside the disk. The four endpoints are distinct and alternate around the circle. For the angle $\angle APC$, the intercepted arcs are the arc AC between its arms and the opposite arc BD between the arms of its vertically opposite angle. Specify them as the arcs AC and BD containing none of the other two endpoints.

Here the boundary order is **A, C, B, D**, or its reverse; the segment orders are **A–P–B** and **C–P–D**. These orders select the angle and its arcs. Since CD crosses AB at an interior point, C and D are on opposite sides of line AB and hence on opposite open arcs AB; this explains the alternating endpoint order. The orders do not say that P is the centre.

### Theorem T-O02-04 — interior angle is half the sum of opposite intercepted arcs

Let those specified arc measures be $\alpha=m\widehat{AC}$ and $\beta=m\widehat{BD}$. Then

$$m\angle APC=\frac{\alpha+\beta}{2}.$$

This is the **arithmetic mean of the two arc measures**. The adjacent angle uses the other two arcs, CB and DA. Do not choose the arcs AB and CD simply because those are the chord names.

**Proof:** join A to D. In triangle APD, ray PC continues side DP beyond P. Thus $\angle APC$ is the [exterior angle of that triangle](../angles/03-triangle-angle-theorems.md#theorem-t-a03-02--a-triangle-exterior-angle-equals-the-sum-of-its-remote-interior-angles):

$$m\angle APC=m\angle PAD+m\angle ADP.$$

Since ray AP follows ray AB, $\angle PAD=\angle BAD$. This inscribed angle intercepts arc BD not containing A, of measure $\beta$. Since ray DP follows ray DC, $\angle ADP=\angle ADC$, which intercepts arc AC not containing D, of measure $\alpha$. The proved [inscribed-angle theorem](#2-why-the-angle-at-the-circumference-is-half-the-intercepted-arc) therefore gives

$$m\angle APC=\frac{\beta}{2}+\frac{\alpha}{2}=\frac{\alpha+\beta}{2}.$$

All three vertices of triangle APD are distinct and non-collinear because the two chord lines are distinct. No tangent or product theorem has been used.

![Two chords intersect inside a circle; the selected angle is half the sum of the two opposite intercepted arcs.](../../diagrams/circles/02-interior-chord-angle.svg)

*Figure 7. The opposite intercepted arcs AC and BD measure 90° and 100°. The chosen angle is 95°, its vertical opposite also 95°, and each adjacent angle 85°. Dashed AD is the auxiliary chord used in the proof. The circle uses one planar scale.*

### Worked example 6 — use both opposite arcs

Suppose arc AC measures 80° and arc BD measures 140°. Then **$m\angle APC=(80^\circ+140^\circ)/2=110^\circ$**. The remaining two arcs total $360^\circ-220^\circ=140^\circ$, so their adjacent angle is $140^\circ/2=70^\circ$. This also follows from the linear pair $180^\circ-110^\circ$. Agreement checks the arc choice.

The result is not “half of whichever nearby arc looks relevant”. If P happens to be O, both chords are diameters and the two opposite arcs have equal measure $\alpha$. The formula reduces to $(\alpha+\alpha)/2=\alpha$, consistent with the central-angle convention.

## 7. Exercises

Identify the intercepted arc before calculating. Exercises 1–8 are direct applications; 9–21 include proofs and error analysis. Exercises 22 and 28 are optional; 23–28 consolidate central, inscribed and interior arc-angle choices. [Full solutions](../../solutions/circles/02-angles-subtended-by-arcs-and-chords.md) include reasons.

1. Minor arc AB measures 98° and P lies on the major arc. Find ∠APB.
2. The minor central angle AOB is 142°. Find ∠APB for P on the major arc and ∠AQB for Q on the minor arc.
3. An inscribed angle ∠APB is 124°. Find its intercepted-arc measure and the measure of the other arc AB. Which arc contains P?
4. P is on the major arc AB. Its intercepted central angle measures (5x + 12)° and ∠APB measures (2x + 9)°. Find x, both measures and the remaining arc measure.
5. P and Q are on the same open arc AB of a circle. Their angles are (3x + 7)° and (5x − 19)°. Find x, the angles and the intercepted arc.
6. ∠APB = 38°. Q lies on the same open arc AB as P, while R lies on the other arc. All five named points lie on one circle and are distinct. Find ∠AQB and ∠ARB.
7. AB is a diameter of length 26 cm. P is on its circle and AP = 10 cm. Find ∠APB, PB and the distance from P to the centre.
8. In a non-degenerate triangle APB, AP = 9 cm, PB = 12 cm and AB = 15 cm. Prove P lies on the circle with diameter AB, and give its radius.
9. **Explain** why a chord does not determine just one inscribed-angle measure if no side for the vertex is specified. Use a minor-arc measure of 100°.
10. With diameter PD, A and B lie on opposite sides of line PD. Given ∠APD = 36° and ∠DPB = 54°, find ∠APB and its intercepted arc. What follows about AB?
11. With diameter PD, A and B lie on the same side of line PD. Given ∠APD = 67° and ∠BPD = 22°, find ∠APB and its intercepted arc.
12. A = D in the auxiliary-diameter proof. If the non-reflex central angle POB is 84°, find ∠APB and its intercepted arc. Explain why a subtraction of two non-zero angles is unnecessary.
13. **Error analysis.** “The smaller central angle AOB is 80°, so every inscribed angle on chord AB is 40°.” Repair the statement and find the other possible measure.
14. **Prove** the same-segment theorem from the intercepted-arc theorem. State all the placement hypotheses.
15. **Prove** the right-angle locus in Section 5 by giving both inclusions and explaining the endpoint exclusions.
16. A circle of diameter AB passes through P. If ∠PAB = 31°, find ∠PBA. If its radius is 6 cm, what is AB?
17. A non-degenerate triangle has ∠APB = 90° and AB = 18 cm. M is the midpoint of AB. Find MP. Does this make PM an altitude?
18. **Error analysis.** A learner wants to prove A, B, P, Q lie on a circle and writes “∠APB = ∠AQB, angles in the same segment; therefore the points lie on one circle.” Explain the gap. What direction of implication is required?
19. An inscribed angle is 90° in a known circle. Prove that its opposite chord is a diameter, using arc degree measure.
20. Equal chords AB and CD are in one circle. P lies on the major arc AB; Q lies on the major arc CD. Prove ∠APB = ∠CQD for non-diameter chords. What happens if both chords are diameters?
21. A and B are fixed 10 cm apart. Find every P with ∠APB = 90° and AP = 8 cm, using coordinates A(0, 0), B(10, 0). Explain the number of solutions and what happens if “P above AB” is added.
22. **Optional challenge — same angle, different radii.** Two equal-length non-diameter chords lie in circles of different radii. A vertex on each major arc gives the same inscribed angle. Prove that the radii must in fact be equal, contradicting the proposed arrangement. Use isosceles triangle base angles and a congruence criterion, without trigonometry.


23. A minor arc AB measures 72°. Find the central turn along it, the reflex turn along the other arc, an inscribed angle with vertex on the major arc, and an inscribed angle with vertex on the minor arc. Explain why arc degree measure is not arc length.
24. An inscribed angle measures 129°. Find its intercepted arc and the smaller central angle with the same endpoints. Which central reading is twice the inscribed angle?
25. In the configuration of Section 6, arcs AC and BD measure 90° and 100°. Find $\angle APC$, its vertically opposite angle and both adjacent angles.
26. Chords AB and CD cross at P inside the circle, in orders A–P–B and C–P–D. The specified opposite arc AC measures 70° and $\angle APC=112^\circ$. Find opposite arc BD and the combined measure of the other two arcs. Find the adjacent angle.
27. **Error analysis.** An interior chord-intersection angle uses opposite arcs 80° and 140°. A learner calculates $(140-80)/2=30^\circ$. Explain the mistaken rule, and give the correct angle and its adjacent angle.
28. **Optional compatibility proof.** Suppose the two chords in T-O02-04 are diameters, so P = O. Use vertically opposite central angles to explain why the opposite intercepted arcs are equal. Show that the interior formula agrees with the central convention in this special case.

## 8. Recap and exit check

An inscribed angle is half the arc **not containing its vertex**. The auxiliary diameter proves the theorem by addition, subtraction or a single isosceles calculation. Same-segment equality needs one circle, common endpoints and vertices on the same side of the chord. A diameter gives a right angle; the independently proved hypotenuse-midpoint theorem establishes the converse. At a strict interior chord intersection, use half the sum of the two opposite intercepted arcs.

E1. Intercepted arc: 250°. Find the inscribed angle and the smaller central reading.

E2. Interior chords give opposite intercepted arcs of 50° and 64°. Find the angle between their selected arms.

E3. A right triangle has hypotenuse 14 cm. What radius does its circumcircle have?

E4. Why can the same-segment theorem not itself prove that four previously unrelated points lie on one circle?

Check the [exit answers](../../solutions/circles/02-angles-subtended-by-arcs-and-chords.md#exit-check).

[Next: cyclic quadrilaterals](03-cyclic-quadrilaterals.md). [Revise triangle angles](../angles/03-triangle-angle-theorems.md).
