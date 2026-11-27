# X01 — Isometries: translation, reflection and rotation

[Previous: length, area and volume scale](../similarity/04-length-area-and-volume-scale.md) · [Home](../../README.md) · [Theorems](../../reference/theorems.md) · [Solutions](../../solutions/transformations/01-isometries.md)

**Place in the book:** Part VI, transformations and symmetry.  
**Prerequisites:** [C01's rigid motions and correspondence](../congruence/01-congruence-and-correspondence.md), [C05's perpendicular feet and equal-distance loci](../congruence/05-why-constructions-work-and-loci.md), [F02's turns and directions](../foundations/02-angles-and-directions.md), and [M02](../measurement/02-pythagoras-and-its-converse.md) for one displacement-length check. The optional centroid connection uses [S03](../similarity/03-midpoints-medians-and-right-triangles.md#2-why-the-medians-meet).\
**You will learn to:** give a complete motion rule, construct image points, distinguish fixed points from moving points, and justify which geometric relationships survive a rigid motion.

**CAPS reference:** Grade 7 specifies translations, reflections and rotations on squared paper. This dates that specified treatment, not first informal recognition in earlier grades. The book's pointwise proofs and motion-identification arguments are not assigned first-introduction grades. See the [source notes](../../reference/caps-cross-reference.md#elementary-motions-and-their-compositions).

## Diagnostic — choose your route

1. Does “rotate 60°” specify a unique motion of the plane?
2. If P lies on a mirror line, is its reflection a different point?
3. Does preserving one side length prove that a whole figure moved rigidly?

**Answers:** no, a centre and sense are also needed; no, P stays fixed; no, the rule must preserve all point-to-point distances. If familiar, read the precise rules and fixed-point proofs, then attempt Exercises 8–20.

<a id="transformation-image"></a>
## 1. A rule acts on points

> **Definitions — transformation, image and preimage.** A plane transformation is a rule assigning exactly one image point to every point of the plane. Write **f(P) = P′**, read “f of P equals P prime”. P′ is the image of P; P is a preimage of P′. A general rule need not have a unique preimage, but all the rigid motions studied here do.

The letter f names the rule. It is not a length or a multiplier. P′ is a point, and PP′ is a length. Moving a labelled figure means applying **the same rule to every point**, not independently placing three convenient vertices.

### Isometry

> **Definition — isometry.** In this book an isometry is a bijective transformation of the plane preserving all distances: if P′ = f(P) and Q′ = f(Q), then **P′Q′ = PQ** for every P and Q. Bijective means that each point is the image of exactly one point. Translations, reflections, rotations and their finite combinations are the rigid motions used in C01.

The equality concerns distances **between two points and their two images**. It does not assert PP′ = QQ′: a rotation generally moves points near its centre less far than points farther away.

We continue to use [accepted foundation E-R1](../congruence/01-congruence-and-correspondence.md#accepted-movement-foundation-e-r1) for distance/angle preservation, existence of the elementary motions and their inverses. This chapter makes their rules systematic; it does not claim to derive E-R1 from a few measured drawings.

<a id="translation-rule"></a>
## 2. Translation: one displacement for the whole plane

A **[translation](../congruence/01-congruence-and-correspondence.md#1-moving-a-figure-without-changing-its-geometry)** is specified by a distance and direction, or by one prescribed pair **A ↦ B**. The symbol ↦ reads “maps to”. For A ≠ B, every point P moves the distance AB in the direction from A to B. If A = B, the translation leaves every point where it is; no direction is needed.

For P off line AB, construct P′ by completing parallelogram **A–B–P′–P**: draw through P the parallel to AB and through B the parallel to AP. Their intersection is P′. Opposite sides then give PP′ = AB in the correct direction. For P on AB, mark the same directed distance along that line. These cases cover the whole plane.

![A prescribed translation A to B carries P to P prime, completing parallelogram A B P prime P.](../../diagrams/transformations/01-translation.svg)

*Figure 1. All corresponding joining segments have the same length and direction. Matching parallel marks and arrowheads have different roles: parallelism versus the motion's sense. Schematic.*

### Worked example 1 — displacement is not distance travelled along a route

A translation moves every point 6 cm to the right and 2 cm up in the page's perpendicular directions. The direct distance PP′ is **√(6² + 2²) = 2√10 cm**, by M02. It is not 8 cm: adding the two legs gives the length of a bent route, not the straight joining segment. A point initially 4 cm from another remains 4 cm from that point's image.

<a id="reflection-rule"></a>
## 3. Reflection: one specified mirror line

Write **Sℓ** for reflection in line ℓ; in typeset formulas we use $S_\ell$. The subscript identifies the mirror, not a number to multiply.

For P on ℓ, set P′ = P. For P off ℓ, construct its unique perpendicular foot H on ℓ. On the opposite side of ℓ along PH, mark P′ with **HP′ = HP**. Thus ℓ is the perpendicular bisector of PP′, exactly as in [C01's reflection description](../congruence/01-congruence-and-correspondence.md#1-moving-a-figure-without-changing-its-geometry). C04–C05 justify the perpendicular and copied-length construction.

![A triangle and its mirror image lie on opposite sides of line ell; joining segments meet the mirror perpendicularly at their midpoints.](../../diagrams/transformations/01-reflection.svg)

*Figure 2. Every pair uses the same mirror line. A point on ℓ would have only one location, carrying both its original and image labels. Schematic.*

### Worked example 2 — find a possible mirror, then check it

If A ≠ A′, the only possible mirror carrying A to A′ is the **[perpendicular bisector](../congruence/01-congruence-and-correspondence.md#bisecting-a-segment-and-its-perpendicular-bisector)** of AA′. Construct it, then check that it also bisects BB′ and CC′ perpendicularly for the other supplied pairs. One successful pair alone does not validate an entire figure match. If A = A′, any mirror through A fixes A; that pair alone does not identify a unique line.

<a id="handedness"></a>
### Handedness of a labelled triangle

> **Definition — handedness of a labelled triangle.** The clockwise or counterclockwise sense of traversing its three non-collinear vertices in the stated order is its handedness.

Reflection reverses that traversal: it exchanges the two sides of the mirror. Translation and rotation carry the traversal without reversing it. Handedness concerns the ordered labels; an unlabelled symmetric shape can conceal the reversal. Distances, angle sizes and area remain unchanged. [X02's ray-bearing calculation](02-composing-transformations.md#5-two-intersecting-mirrors-produce-a-rotation) will express reflection's turn reversal algebraically.

<a id="rotation-rule"></a>
## 4. Rotation: centre, turn size and sense

Specify a centre O, a turn size and clockwise (**CW**) or counterclockwise (**CCW**) sense. O stays fixed. For P ≠ O, draw the image ray by turning OP as prescribed, then mark P′ on it with **OP′ = OP**. The ray and radius uniquely locate P′. We write, for example, **R(O, 60° CCW)**; in formulas $R_{O,60^\circ\,\mathrm{CCW}}$.

The turn describes a motion even when the usual smaller angle ∠POP′ does not record its sense. A 270° CCW rotation has the same final image as 90° CW. Rotations differing by a whole 360° turn have the same final point rule. A half-turn is 180° in either sense.

![A point rotates sixty degrees counterclockwise about O, retaining its radius; the centre O stays fixed.](../../diagrams/transformations/01-rotation.svg)

*Figure 3. The curved arrow specifies the turn; equal-radius marks specify the length condition. Both are needed. Schematic.*

For a practical drawing use a protractor. An exact straightedge-and-compass drawing needs an angle supplied by rays or justified by one of [C04's constructions](../congruence/04-straightedge-and-compass-constructions.md). An arbitrary protractor reading is not automatically an exact compass construction.

### Worked example 3 — locate a centre without assuming it

Suppose supplied pairs A ↦ A′ and B ↦ B′, with **A ≠ A′ and B ≠ B′**, are to arise from one rotation. Because OA = OA′ and OB = OB′, the centre must lie on both perpendicular bisectors, by [C05's equal-distance locus](../congruence/05-why-constructions-work-and-loci.md#2-equal-distances-from-two-points). If those bisectors meet, their intersection is the only candidate. Check that both pairs require the **same turn and sense** before claiming that the rotation works. Different bisectors could be parallel, and coincident bisectors would not locate a unique candidate.

![For a half-turn, the perpendicular bisectors of A A prime and B B prime meet at the common midpoint O.](../../diagrams/transformations/01-rotation-centre.svg)

*Figure 4. Here both pairs pass the additional half-turn check: O is the midpoint of each joining segment. The centre is not chosen by visual averaging. Schematic.*

<a id="fixed-point"></a>
## 5. Fixed points and the identity

> **Definitions — fixed point and identity.** P is a fixed point of f if **f(P) = P**. The identity transformation, written **I**, fixes every point: I(P) = P.

### Theorem T-X01-01 — fixed points of the elementary motions

| Motion | Fixed points | Reason |
| --- | --- | --- |
| Non-zero translation | None | Every P moves a positive distance. |
| Reflection in ℓ | Exactly the points of ℓ | Points off ℓ move to the opposite side; points on it stay. |
| Rotation through a turn not equal to a whole number of full turns | Exactly its centre O | For P ≠ O, the image ray differs from OP. |
| Zero translation or whole-turn rotation | Every point | Both give I. |

A half-turn therefore fixes its centre, not every point. A full turn may involve movement during a physical animation, but its final transformation is I. The identity can be described in many ways and has no unique rotation centre.

![Three panels contrast a translation with no fixed points, a reflection fixing its mirror line and a non-trivial rotation fixing just its centre.](../../diagrams/transformations/01-fixed-points.svg)

*Figure 5. Fixed points are properties of the entire point rule, not just the particular triangle drawn. Schematic.*

<a id="isometry-invariants"></a>
## 6. What an isometry carries with it

### Theorem T-X01-02 — lines, betweenness, midpoints and parallels

Suppose P–Q–R on a line. Then PQ + QR = PR. The isometry preserves those three lengths. If the three images were non-collinear, [C05's strict triangle inequality](../congruence/05-why-constructions-work-and-loci.md#5-existence-and-uniqueness-for-triangle-constructions) would instead give P′Q′ + Q′R′ > P′R′, a contradiction. They are collinear, and length addition forces Q′ to lie between P′ and R′. Applying the same reasoning to the inverse proves that the whole segment and line map **onto** their corresponding segment and line, not merely into them.

If Q is a midpoint, its equal half-lengths remain equal and it stays between the endpoints, so Q′ is the midpoint. Two distinct parallel lines have no intersection. If their image lines met, the inverse image of that intersection would belong to both originals. Thus the image lines are also distinct and parallel. These arguments use bijectivity, not just a picture of one short segment.

Angle measures and perpendicularity are preserved by E-R1 for our elementary motions and their combinations. Polygon perimeter is a sum of preserved lengths; area is invariant by [F06's accepted area model](../foundations/06-area-and-square-units.md#accepted-properties-of-elementary-area). A triangle's **[median](../congruence/03-triangle-and-quadrilateral-proofs.md#median-of-a-triangle)** therefore maps to a median, and its **[altitude](../measurement/01-area-by-rearrangement.md#1-choose-a-base-then-find-its-perpendicular-height)** to an altitude. Absolute position is generally changed.

**Optional connection to S03:** the **[centroid](../similarity/03-midpoints-medians-and-right-triangles.md#2-why-the-medians-meet)** maps to the image triangle's centroid, because the three median images meet at its image. Exercise 20 develops the uniqueness argument.

### Worked example 4 — name the relevant invariant

A right triangle has perpendicular legs 3 cm and 4 cm. After any of these motions its legs are still 3 cm and 4 cm and their included angle is still 90°. Its hypotenuse is still 5 cm, perimeter **12 cm**, and area **6 cm²**. A reflected clockwise label order can become counterclockwise without changing those measurements.

## 7. Exercises

Describe a rule for every point, and distinguish a candidate motion from a verified one. [Full solutions](../../solutions/transformations/01-isometries.md) include constructions and proofs.

1. Explain why “rotate 60°” is incomplete. Supply two different complete motions satisfying those words.
2. A translation takes A to a distinct B. Describe how to construct P′ when P is off AB and when P lies on AB.
3. A translation moves every point 6 cm right and 2 cm up. Find PP′ exactly. Why is 8 cm not the answer?
4. Under a translation, can different points have different joining lengths PP′? Contrast a rotation whose centre is one of the points.
5. A point lies 3 cm from mirror ℓ. Find its reflected point's distance from ℓ and the joining length PP′.
6. Explain the reflection rule for a point on the mirror. Must P and P′ have different locations?
7. Given A ≠ A′, construct the only possible mirror carrying A to A′. What must be checked for B ↦ B′ as well?
8. If A = A′ under a reflection, is the mirror uniquely determined? Describe all possible mirrors for this one pair.
9. A point P is 5 cm from O. It is rotated 60° CCW about O. Find OP′ and describe the construction. Is ∠POP′ alone enough to state the motion's sense?
10. Replace 60° CCW by 270° CCW in Exercise 9. Give an equivalent shorter clockwise turn and the usual smaller angle POP′.
11. For a half-turn about O, show that O is the midpoint of PP′ for every P ≠ O.
12. Two proposed rotation pairs have distinct, parallel perpendicular bisectors. Can one rotation produce both pairs? Explain the necessary locus condition.
13. Two bisectors meet at O. Is that alone enough to verify the proposed rotation? State the remaining checks.
14. List the fixed points of a non-zero translation, a reflection, a half-turn and a full-turn rotation.
15. Prove that an isometry maps the midpoint of a segment to the midpoint of its image. Include the betweenness requirement.
16. Prove that parallel lines map to parallel lines, explaining the use of the inverse.
17. A right triangle has legs 3 cm and 4 cm. After reflection find its hypotenuse, perimeter and area. What can change about its labelled traversal?
18. A rule doubles every point-to-point distance. Is it an isometry? Relate your answer to the positive dilation in S01.
19. A learner sees a triangle and its image with one matching side length and concludes “translation”. Explain two separate gaps in this argument.
20. **Optional challenge.** Prove that a median and an altitude map to a median and an altitude of the image triangle. Deduce the centroid's image from [S03's uniqueness theorem](../similarity/03-midpoints-medians-and-right-triangles.md#2-why-the-medians-meet). State which steps use length, betweenness, line incidence or perpendicularity.

## 8. Recap and exit check

A translation needs a displacement, a reflection a mirror line, and a rotation a centre, turn size and sense. Their point rules handle on-mirror and at-centre cases explicitly. The identity fixes everything; the other fixed-point sets distinguish elementary motions. Isometries preserve the relationships needed to carry a whole geometric argument to its image.

E1. What is fixed by reflection in ℓ?  
E2. What is the direct displacement length for a translation 3 cm right and 4 cm up?  
E3. A rotation is 300° CCW. Give an equivalent clockwise turn.  
E4. If M is the midpoint of AB and f is one of the rigid motions, what is f(M) relative to f(A) and f(B)?

[Exit answers](../../solutions/transformations/01-isometries.md#exit-check) · [Next: composing transformations](02-composing-transformations.md)
