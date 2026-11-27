# C01 — Congruence and correspondence

[Previous: polygon angles](../angles/04-quadrilateral-and-polygon-angles.md) · [Home](../../README.md) · [Notation](../../reference/notation.md) · [Solutions](../../solutions/congruence/01-congruence-and-correspondence.md)

**Place in the book:** Part III, congruence, constructions and geometric proof.  
**Prerequisites:** [figure classifications](../foundations/03-figures-and-classification.md), [reasoning and implication](../foundations/04-mathematical-statements-and-reasoning.md), and [triangle angle sums](../angles/03-triangle-angle-theorems.md#2-prove-the-triangle-angle-sum).\
**You will learn to:** distinguish congruence from equal measurements, describe elementary rigid motions, read a vertex correspondence and extract only the conclusions that a justified congruence permits.

**CAPS reference:** recognition of congruent figures is specified in Grade 7, with minimum triangle conditions investigated in Grade 9. These are different treatments; see the [source notes](../../reference/caps-cross-reference.md#congruence-and-trianglequadrilateral-properties).

## Diagnostic — choose your route

1. Must congruent figures have the same position or orientation?
2. In $\triangle ABC\cong\triangle QRP$, which point corresponds to B?
3. Do two rectangles with the same area have to be congruent?

**Answers:** no; R; no—a 4 by 3 rectangle and a 6 by 2 rectangle have equal areas but different side lengths. If these distinctions are familiar, review the movement foundations and the correspondence rule, then attempt Exercises 6, 10, 12, 15 and 16.

<a id="rigid-motion"></a>
## 1. Moving a figure without changing its geometry

> **Definition — rigid motion.** A rigid motion moves the points of the plane without changing distances. The elementary motions used here are translations, rotations and reflections; finite combinations are also allowed.

- A **translation** moves every point the same distance in the same direction.
- A **rotation** turns every point through the same angle about a fixed centre, with a specified clockwise or counterclockwise sense.
- A **reflection** produces a mirror image across a specified line. Points on that line stay fixed. For any other point P and its image P′, the mirror line meets segment PP′ at a right angle and divides it into equal lengths.

The prime in **P′**, read “P prime”, marks an image point, not a derivative or a length unit.

### Midpoint

> **Definition — midpoint.** The midpoint of a segment is the point on it dividing its length into two equal parts. If M is the midpoint of AB, then A, M, B are collinear with M between A and B, and $AM=MB=AB/2$.

Thus a mirror line passes through the midpoint of the joining segment PP′. Reflection can reverse the clockwise order of vertices. That reversal does not stretch the figure and does not prevent congruence.

<a id="perpendicular-bisector"></a>
### Bisecting a segment and its perpendicular bisector

> **Definitions — bisect; perpendicular bisector.** To bisect a segment is to divide it at its midpoint. A perpendicular bisector of a segment is a line through that midpoint perpendicular to the segment. Thus the mirror line is the perpendicular bisector of PP′ when P is off the mirror. An [angle bisector](../angles/01-angles-at-a-point-and-on-a-line.md#angle-bisector) instead divides an angle into equal measures.

<a id="rigid-motion-foundation"></a>
### Accepted movement foundation E-R1

For our elementary Euclidean geometry, we accept that translations, rotations and reflections preserve distances and angle measures. Each can be undone: reverse a translation, reverse a rotation, or reflect again in the same line. A finite sequence of these motions is permitted. The [area model in F06](../foundations/06-area-and-square-units.md#accepted-properties-of-elementary-area) also preserves area under such movements.

A systematic treatment is now supplied in [X01](../transformations/01-isometries.md) and [X02](../transformations/02-composing-transformations.md), after the intervening geometry. These basic movement facts are explicit starting facts here, rather than conclusions drawn from moving one paper cut-out.

<a id="placement-facts"></a>
### Elementary placement facts used in congruence proofs

We also use the elementary geometry of placing rays and segments:

- Equal-length segments can be brought into coincidence with specified endpoints matched, by a translation and rotation. A reflection in their common line can then put a third vertex on a chosen side.
- Given a starting ray, an angle strictly between 0° and 180° and a specified side of its line, there is one ray making that opening on that side.
- A positive distance along a chosen ray determines one point. Two distinct lines cannot have two different intersection points, because [two points determine one line](../foundations/01-points-lines-segments-rays.md#line).

We accept the placement facts here; they are not a straightedge-and-compass construction procedure. Construction procedures and proofs come in [C04](04-straightedge-and-compass-constructions.md)–[C05](05-why-constructions-work-and-loci.md).

<a id="congruence"></a>
## 2. Congruence concerns the entire figure

> **Definition — congruent figures.** Two plane figures are congruent if a translation, rotation, reflection or finite combination of these motions maps one exactly onto the other.

Write **$F\cong G$**, read “F is congruent to G”. The figures have the same shape and size in this precise sense. A changed location, orientation or handedness is allowed. An enlargement with changed lengths is not a rigid motion and does not establish congruence.

![An L-shaped figure and its reflected image have the same labelled long-edge length; an enlarged copy has a different long-edge length.](../../diagrams/congruence/01-rigid-motions.svg)

*Figure 1. The original and its reflection fit under a mirror motion; the larger copy has doubled lengths. Labels state the unit lengths; the drawing is schematic and is not a physical measuring scale.*

### Invariant

> **Definition — invariant.** An invariant is a property unchanged by a specified class of transformations.

Under rigid motions, side lengths and angle measures are invariant. Polygon perimeter is invariant because it sums preserved side lengths; area is invariant by the stated area model. Absolute position is not invariant.

Equal perimeter alone or equal area alone does not prove congruence. Those measurements give only part of the information about a figure. [F06](../foundations/06-area-and-square-units.md#6-area-and-perimeter-do-not-determine-each-other) already provides counterexamples to several such inferences.

## 3. Congruence can be reversed and combined

<a id="congruence-relation"></a>
### Theorem T-C01-01 — congruence is reflexive, symmetric and transitive

These words describe three simple properties:

- **Reflexive:** $F\cong F$. Leave the figure where it is, or use a zero translation.
- **Symmetric:** if $F\cong G$, then $G\cong F$. Undo the sequence of motions that matched F to G.
- **Transitive:** if $F\cong G$ and $G\cong H$, then $F\cong H$. Perform the first matching sequence, followed by the second.

The proofs use the congruence definition and E-R1's allowed inverse and combined movements. They do not assume that every measurement match is a rigid-motion match.

<a id="correspondence"></a>
## 4. The order of the vertices is mathematical information

> **Definition — correspondence.** A correspondence specifies which point or part of one figure is matched to which point or part of another. A congruence statement for labelled triangles records the matching vertex by vertex.

For example,

$$\triangle ABC\cong\triangle PQR$$

means **A corresponds to P, B to Q, C to R**. Write $A\leftrightarrow P$ to record a matching pair; here the double arrow means correspondence, rather than logical “if and only if”.

| Parts of ABC | Matching parts of PQR |
| --- | --- |
| Side AB | Side PQ |
| Side BC | Side QR |
| Side CA | Side RP |
| Angle BAC, at A | Angle QPR, at P |
| Angle ABC, at B | Angle PQR, at Q |
| Angle ACB, at C | Angle PRQ, at R |

In the side rows the equality statements use lengths: $AB=PQ$, for example. In the angle rows they use measures: $m\angle BAC=m\angle QPR$. The triangles themselves use the congruence symbol. Keep these different kinds of statement distinct.

![Two copies of a scalene triangle have corresponding vertices A with P, B with Q, C with R, despite a reflection and rotation. Their side data are 4, 6 and 5 units.](../../diagrams/congruence/01-triangle-correspondence.svg)

*Figure 2. The congruence and correspondence are given: ABC matches PQR. Side labels and ticks reinforce that match; appearance or page position does not determine it. Supplied lengths in a common unit; schematic.*

<a id="corresponding-parts"></a>
### The corresponding-parts principle

Once a congruence with the stated correspondence is established, E-R1 gives equality of matching lengths and angle measures. In a proof, write **“corresponding parts of the congruent triangles”** and identify the triangles and order.

This is a conclusion **after** congruence. If an equality is the result you are trying to prove, using that same equality as an unproved premise in the congruence argument would be circular.

### Worked example 1 — unpack an unfamiliar order

**Question.** Given $\triangle ABC\cong\triangle QRP$, with $AB=7$, $BC=9$ and $CA=5$ in centimetres, find QR, RP and PQ.

**Solution.** The order says A ↔ Q, B ↔ R, C ↔ P. Therefore **QR = 7 cm, RP = 9 cm, PQ = 5 cm**.

**Check:** follow each endpoint of a side. AB maps to QR because A maps to Q and B maps to R. Matching alphabetically or choosing the nearest side on the page could give a different, unsupported order.

### Worked example 2 — angles follow the same correspondence

**Question.** In a separate example with the same correspondence ABC ≅ QRP, A has angle 42° and B has angle 63°. Find the angles at Q, R and P. The side lengths from Worked example 1 are not part of these new givens.

**Solution.** The angle at Q is 42° and the angle at R is 63° by corresponding parts. The third angle at C is $(180-42-63)^\circ=75^\circ$ by the triangle sum, so the angle at P is **75°**.

**Check:** the order of the vertices, not the order of the numerical values, selects the matching angles.

## 5. Candidate matching is not yet a congruence proof

### Worked example 3 — find a possible correspondence from lengths

**Question.** Existing triangles ABC and UVW have side data $AB=4$, $BC=6$, $CA=5$ and $UV=6$, $VW=4$, $WU=5$, in one unit. Find the candidate vertex matching. Has this chapter yet proved a criterion allowing the side data to establish congruence?

**Solution.** A adjoins lengths 4 and 5, so it matches W. B adjoins 4 and 6, so it matches V. C adjoins 5 and 6, so it matches U. The candidate statement is **$\triangle ABC\cong\triangle WVU$**.

The mapping is consistent with all three side pairs. [C02 proves SSS](02-triangle-congruence-criteria.md#4-sss-three-corresponding-side-pairs), the criterion that turns those side data into a congruence conclusion. This chapter distinguishes identifying that match from establishing a sufficient criterion.

### Worked example 4 — an invariant is not a complete test

**Question.** A 4 cm by 3 cm rectangle and a 6 cm by 2 cm rectangle each have area 12 cm². Must they be congruent?

**Solution.** No. Their perimeters are 14 cm and 16 cm. A rigid motion would preserve perimeter, so these figures cannot be congruent. The equal area supplies one invariant, not an exact whole-figure match.

## 6. Exercises

Where a congruence is given, use its stated order. Where only measurements are given, distinguish a candidate match from a criterion not yet justified. [Full solutions](../../solutions/congruence/01-congruence-and-correspondence.md) explain the distinction.

1. Describe the information needed to specify a translation, a rotation and a reflection.
2. What is P′ in a reflection? Describe its relationship with P and the mirror line when P is not on the mirror.
3. A segment AB has length 9 cm and M is its midpoint. Find AM and MB, and state the required collinearity/order.
4. Must a reflected figure have the same clockwise vertex order as its original? Does that prevent congruence?
5. In Figure 1, which displayed copy is related to the original by a rigid motion? Why does the larger copy fail?
6. From $\triangle ABC\cong\triangle QRP$, list all three vertex pairs and all three side pairs.
7. Given $\triangle KLM\cong\triangle XYZ$, with $KL=8\text{ cm}$ and $LM=11\text{ cm}$, find XY and YZ. Which side matches MK?
8. Given $\triangle ABC\cong\triangle PQR$, find the angle at R when the angles at A and B are 51° and 74°. State both reasons used.
9. If the matching pairs are A ↔ Z, B ↔ X, C ↔ Y, write the congruence statement beginning with triangle ABC. Rewrite it beginning with triangle BCA, preserving the same matching.
10. Existing triangles have the side data of Worked example 3. Identify the candidate correspondence and explain what extra theorem C02 will supply.
11. Two figures have equal areas. Does this alone prove congruence? Give a numerical rectangle counterexample.
12. Two rectangles have perimeter 20 cm: one is 8 cm by 2 cm, the other 6 cm by 4 cm. Prove they cannot be congruent, using an invariant.
13. Explain the symmetric property of congruence by undoing a rotation followed by a reflection. In what order should the operations be undone?
14. A proof says, “We need AB = DE. Assume AB = DE, conclude the triangles congruent, then use corresponding parts to prove AB = DE.” Identify the gap.
15. If $\triangle ABC\cong\triangle PQR$, does it automatically follow that $\triangle ABC\cong\triangle PRQ$? Explain with AB = 4 cm and AC = 5 cm.
16. **Optional challenge.** Suppose $\triangle ABC\cong\triangle QRP$ and $\triangle QRP\cong\triangle XYZ$. Trace the combined vertex correspondence and justify $\triangle ABC\cong\triangle XYZ$. If AB = 4 cm and AC = 5 cm, may you instead swap Y and Z in that final statement without additional justification?

## 7. Recap and exit check

Congruence is an exact whole-figure match under rigid motions. Reflections are allowed. Write vertex correspondence before extracting parts, and establish congruence before using its corresponding-parts conclusion. An invariant can rule congruence out without being sufficient to prove it.

E1. In $\triangle ABC\cong\triangle RQP$, which side matches AC?  
E2. Does an enlargement changing side lengths preserve congruence?  
E3. A reflection maps P to P′ off the mirror. What does the mirror do to segment PP′?  
E4. Name the property allowing two established congruences to be combined.

[Check the exit answers](../../solutions/congruence/01-congruence-and-correspondence.md#exit-check).

[Next: triangle congruence criteria](02-triangle-congruence-criteria.md) · [Definitions index](../../reference/definitions.md)
