# X02 — Composing transformations

[Previous: isometries](01-isometries.md) · [Home](../../README.md) · [Theorems](../../reference/theorems.md) · [Solutions](../../solutions/transformations/02-composing-transformations.md)

**Place in the book:** Part VI, transformations and symmetry.  
**Prerequisites:** [X01's point rules, fixed points and invariants](01-isometries.md), [C05's equal-distance locus](../congruence/05-why-constructions-work-and-loci.md#equidistant-locus), and ordinary arithmetic. A short signed-number/turn bridge is included below.  
**You will learn to:** track composition order, undo a sequence, combine reflections, distinguish fixed points from invariant sets, and verify a whole isometry using three non-collinear point pairs.

**CAPS reference:** the [source notes](../../reference/caps-cross-reference.md#transformations-treatment) date specified elementary-motion work separately from this chapter's composition proofs. No first-introduction grade has been verified here for inverse-order algebra, glide reflections or the three-point theorem.

## Diagnostic — choose your route

1. Must “reflect, then translate” give the same result as “translate, then reflect”?
2. How do you undo putting on socks and then shoes?
3. If a half-turn sends a segment onto itself, must it fix both endpoints?

**Answers:** no; shoes off first, then socks; no, the endpoints can exchange. If familiar, learn the composition notation, then attempt Exercises 5–20 alongside the proofs.

<a id="composition"></a>
## 1. One output becomes the next input

> **Definition — composition.** To compose f followed by g, first find f(P), then apply g to that point. Write **g ∘ f**, read “g composed with f”, with
>
> $$(g\circ f)(P)=g(f(P)).$$

**The rightmost rule acts first.** The symbol ∘ is neither multiplication nor a point. Label intermediate images P₁ = f(P) and final images P₂ = g(P₁). Calling both “P′” can hide the order.

<a id="commuting"></a>
> **Definition — commuting transformations.** f and g commute when **g ∘ f = f ∘ g**. Equality means the two rules agree at every point, not just at one convenient test point.

### Worked example 1 — order changes the answer

Fix O and let T translate 3 units right in the page. Let R be a 90° CCW rotation about O. Start A at 4 units right of O.

- **R ∘ T:** T first takes A to 7 units right of O; R then takes it to **7 units above O**.
- **T ∘ R:** R first takes A to 4 units above O; T then takes it to **3 units right and 4 units above O**.

These final points differ, so R ∘ T ≠ T ∘ R. One counterexample point is enough to disprove equality of two whole-plane rules.

![Two panels track a translation and a quarter-turn in opposite orders, giving different final points from the same starting position relative to O.](../../diagrams/transformations/02-order-matters.svg)

*Figure 1. Both panels use the same relative starting point, unit scale and motion rules. The panel origins are separate copies of O. Schematic.*

<a id="inverse"></a>
## 2. Undoing a sequence

> **Definition — inverse transformation.** For a bijection f, its inverse **f⁻¹** takes each image back to its unique original point. Thus f⁻¹ ∘ f = I and f ∘ f⁻¹ = I. The superscript −1 means “inverse rule”, not a reciprocal length or a negative distance.

### Theorem T-X02-01 — compositions and their inverses

Composing two isometries gives another isometry: f(P) and f(Q) are still PQ apart, and applying g to those points preserves that distance again. Unique preimages exist by undoing g and then f. Hence

$$(g\circ f)^{-1}=f^{-1}\circ g^{-1}.$$

Indeed, from g(f(P)), g⁻¹ returns f(P), then f⁻¹ returns P. Starting with any final point also verifies the reverse identity. **Reverse the order as well as inverting the individual steps.**

![A forward chain applies f then g; the return chain applies inverse g then inverse f.](../../diagrams/transformations/02-inverse-order.svg)

*Figure 2. Function notation nests in the opposite reading order from the chronological list of actions. The arrows display both.*

Translations undo by the same distance in the opposite direction. Rotations undo by the same turn in the opposite sense. A reflection undoes itself: Sℓ ∘ Sℓ = I. We write **f² = f ∘ f** for repeating a rule twice; this is not a squared point.

<a id="involution"></a>
> **Definition — involution.** An invertible rule equal to its own inverse, equivalently satisfying f² = I, is an involution. Reflections and half-turns are examples; so is I under the convention used here.

### Worked example 2 — trace the inverse

To undo “reflect in ℓ, then rotate 70° CW about O”, first rotate **70° CCW about O**, then reflect in **the same ℓ**. Reflecting first would in general undo a different sequence. As a separate same-line example, translations 5 cm right then 2 cm left combine to 3 cm right; the inverse is 3 cm left.

<a id="same-centre-rotations"></a>
### Theorem T-X02-02 — rotations about one centre add their turns

For P ≠ O, each rotation preserves OP and turns its ray. Two CCW rotations about **the same O** turn that ray by the sum of their turns; O stays fixed. Remove full 360° turns to describe the same final rule. Thus 150° CCW followed by 240° CCW gives 390° CCW, equivalent to **30° CCW about O**. CW turns subtract from CCW turns. This statement does not allow two arbitrary rotation centres to be replaced by one without further argument.

<a id="signed-displacements-turns"></a>
## 3. A short bridge: signed positions and turns

For the next proofs, mark a zero on a straight ruler and choose one direction as positive. Positions on the other side are negative: −2 is two units before zero. Moving from position s to position s + a adds a displacement a; positive a goes in the chosen direction, negative a in the opposite direction. For example, −2 + 6 = 4. Negating reverses the sign; doing it twice gives **−(−s) = s**. The midpoint of positions u and v has position **(u + v)/2**: positions equally far on its two sides have the form d − x and d + x, whose average is d. This is a one-dimensional ruler argument; full plane coordinates come later.

For turn bookkeeping, use CCW turns as positive and CW turns as negative. A bearing α means the turn from a chosen reference ray to a ray. Bearings differing by 360° describe the same ray: −20° and 340° have the same final direction. These signs record sense, not a negative ordinary angle size. [Later trigonometry](../../CURRICULUM.md) will extend directed-angle language systematically.

<a id="parallel-reflections"></a>
## 4. Two parallel mirrors produce a translation

### Theorem T-X02-03 — parallel-reflection composition

Let ℓ and m be **distinct parallel lines**, separated by perpendicular distance d > 0. Reflect first in ℓ, then in m. The result **Sₘ ∘ Sℓ is a translation of distance 2d perpendicular to the mirrors, from ℓ toward m**.

For any P, its perpendicular line to the mirrors meets them at H and K. Both reflected images stay on this line. Put zero at H and positive direction toward K, so K has ruler position d. If P has position s, its first reflection has position −s because H is the midpoint of the joining segment. The second reflection has position **2d − (−s) = s + 2d**, because K is the second midpoint. This applies for every real s, including points on either mirror. The common ruler direction is perpendicular to the parallels, so every point has the same displacement 2d in the stated sense.

![Two parallel mirrors three units apart carry a point of signed position minus two first to two then to four, a net displacement of six units.](../../diagrams/transformations/02-parallel-mirrors.svg)

*Figure 3. The sample s = −2 illustrates the formula, but the proof covers all positions. Reflecting in the reverse order reverses the translation. Schematic.*

If the mirrors coincide, two reflections give I; the distinct-line theorem's direction is then unnecessary. Two reflections across distinct parallel lines do **not** return every point to its start.

<a id="intersecting-reflections"></a>
## 5. Two intersecting mirrors produce a rotation

### Theorem T-X02-04 — intersecting-reflection composition

Let distinct lines ℓ and m meet at O. Choose a reference ray on ℓ, and the next ray of m reached by a CCW turn **θ with 0° < θ < 180°**. Reflect first in ℓ and then in m. The result is a rotation about O through **2θ CCW**, with full turns removed if needed.

Both reflections preserve distance from O. For P ≠ O, let α be the bearing of OP from the reference ray. Reflection in ℓ changes that bearing to −α. Reflection in the line whose bearing is θ changes any bearing β to **2θ − β**: its two ray directions are equally far on opposite sides of the mirror, so their average bearing is θ, allowing whole-turn adjustments. Thus the second image has bearing

$$2\theta-(-\alpha)=\alpha+2\theta.$$

Every radius therefore turns by the same 2θ, and O itself stays fixed. Choosing opposite rays for a line changes a bearing by 180°, hence a doubled turn by 360°, leaving the final point rule unchanged.

![Two panels show reflections in mirrors thirty degrees apart in opposite orders, producing sixty-degree counterclockwise and clockwise rotations about their intersection.](../../diagrams/transformations/02-intersecting-mirrors.svg)

*Figure 4. Mirror order determines the rotation sense. A non-reflex angle label alone does not provide that order. Schematic.*

### Worked example 3 — order, doubling and an exception

For θ = 30°, Sₘ ∘ Sℓ gives **60° CCW** and the reverse order gives **60° CW**. If the mirrors are perpendicular, either order gives a half-turn: 180° CCW and 180° CW have the same final rule. Thus order sometimes makes no difference, but that exception does not justify assuming it never matters. For θ = 120° in the stated ordered-ray convention, the result is 240° CCW, equivalent to 120° CW.

<a id="invariant-set"></a>
## 6. A fixed point is different from an invariant set

> **Definition — invariant set.** A set S is invariant under f when **f(S) = S**, meaning the set of all its image points is exactly S again. The individual points may exchange places. The set is fixed pointwise only when f(P) = P for every P in it.

A half-turn about the midpoint M of segment AB exchanges A and B and sends the segment onto itself. The segment is invariant, but **only M is fixed**. A circle whose centre lies on a mirror is invariant under that reflection; just its two intersections with the mirror are fixed. A quarter-turn about a square's centre cycles its vertices, so the vertex set is invariant although no vertex is fixed.

![A half-turn leaves a segment invariant while swapping its endpoints; a reflection leaves a circle invariant while exchanging off-mirror points.](../../diagrams/transformations/02-fixed-versus-invariant.svg)

*Figure 5. Equality of the original and image sets says where the collection ends up, not where each labelled point ends up. Schematic.*

The word invariant also applies to **[properties](../congruence/01-congruence-and-correspondence.md#invariant)** such as perimeter under all isometries. That is a different use from one particular set mapping onto itself.

<a id="glide-reflection"></a>
## 7. A reflection combined with a slide along its mirror

> **Definition — glide reflection.** Reflect in a line ℓ, then translate a non-zero distance **parallel to ℓ**. The resulting composition is a glide reflection. The non-zero and parallel conditions are part of this definition.

### Theorem T-X02-05 — the two steps commute; a glide has no fixed point

Let P have perpendicular foot H on ℓ. Reflection preserves H and reverses P's perpendicular side at the same distance. A translation along ℓ carries H to H′ on ℓ and the perpendicular through H to the perpendicular through H′, preserving that perpendicular distance. Doing the two operations in either order therefore locates the same final point: the same foot H′, opposite perpendicular side and same distance. This also covers P on ℓ, where that distance is zero. Thus **Sℓ ∘ T = T ∘ Sℓ** for this parallel translation.

The final foot H′ differs from H by the non-zero slide. A fixed point would have the same unique foot as before, so **no point can be fixed**. This explains why a glide is not a single reflection, which fixes a whole line. Repeating the glide twice gives just the translation twice: commute the middle steps and cancel the two identical reflections. The resulting slide has twice the original distance and direction.

![A triangle is reflected in a horizontal mirror then slid to the right; its perpendicular feet move along the mirror by the same non-zero slide.](../../diagrams/transformations/02-glide-reflection.svg)

*Figure 6. The intermediate reflected triangle is shown separately. The feet H and H′ explain the no-fixed-point proof. Schematic.*

<a id="three-point-determination"></a>
## 8. When three point pairs determine the whole isometry

### Theorem T-X02-06 — agreement on three non-collinear points

**Two known isometries agreeing on three non-collinear points A, B, C agree everywhere.** Their common images A′, B′, C′ are non-collinear by X01 and its inverse.

For any X, let its two proposed images be U and V. Distance preservation gives A′U = AX = A′V, and similarly equal distances from B′ and C′. If U ≠ V, [C05's equal-distance locus](../congruence/05-why-constructions-work-and-loci.md#equidistant-locus) places A′, B′ and C′ all on the perpendicular bisector of UV. That contradicts their non-collinearity. Therefore U = V for every X.

The hypotheses matter. Two isometries can agree on a whole line yet differ elsewhere: identity and reflection in that line do so. Also, checking three point pairs cannot prove that an **arbitrary, unverified rule** is an isometry. The theorem compares rules already known to preserve all distances and be bijective.

## 9. Exercises

Write the chronological actions as well as the formula. [Full solutions](../../solutions/transformations/02-composing-transformations.md) track intermediate images and proof assumptions.

1. Read g ∘ f in chronological order and write its value at P. What does the rightmost symbol do?
2. Use Worked example 1 to find (R ∘ T)(A) and (T ∘ R)(A). Explain why one different point proves the two rules unequal.
3. Undo “translate 4 cm right, then reflect in ℓ”. Give the chronological inverse sequence and its composition formula, naming the translation T.
4. Explain why (g ∘ f)⁻¹ = f⁻¹ ∘ g⁻¹. Verify the recovery of an arbitrary P.
5. Which are involutions: a reflection, a half-turn, a 90° rotation, a non-zero translation and I? Explain each answer.
6. Combine rotations about the same O through 150° CCW and then 240° CCW. Can this calculation be reused without change if the centres differ?
7. A 60° CCW rotation about O is repeated six times. What is the final rule? Which points are fixed by the final rule, compared with one step?
8. In the signed-ruler proof let d = 3 cm and s = −2 cm. Find both image positions and the net displacement. Repeat for s = 10 cm.
9. Distinct parallel mirrors are 4 cm apart. Describe the compositions in both orders and their fixed points.
10. What happens when the two mirrors in Exercise 9 coincide? Why does the distinct-line translation theorem state d > 0?
11. Intersecting mirrors have ordered angle θ = 35° as in Section 5. Give the composite and the reverse-order composite.
12. Repeat Exercise 11 for θ = 90°. Explain why these two reflections commute in this special case.
13. Use the ordered-ray convention with θ = 120°. Give the resulting CCW rotation and an equivalent shorter CW description.
14. A half-turn acts on segment AB about its midpoint. Identify its invariant segment, its fixed points and the endpoint images. Does “invariant” mean “fixed pointwise”?
15. Reflection in a diameter line acts on a circle. How many circle points are fixed? Is the circle invariant? Justify both statements.
16. A glide reflects in ℓ and slides 5 cm along ℓ. Does it have a fixed point? What does repeating it twice produce? State the inverse motion.
17. Explain geometrically why reflection and a translation parallel to its mirror commute. Why does this not establish commutativity for every translation direction?
18. Identity and reflection in ℓ agree on three distinct points of ℓ. Why is this no counterexample to T-X02-06?
19. Two known isometries fix the same three non-collinear points. Must they be the same rule? What stronger conclusion follows for each rule individually?
20. **Optional challenge.** Reproduce the three-point theorem using C05's perpendicular-bisector locus. Then give a rule that fixes A, B and C but moves just one other point to show why three tests alone cannot establish that an arbitrary rule is an isometry.

## 10. Recap and exit check

Composition order is part of a transformation rule. Inverses undo the last step first. Parallel mirror pairs produce translations; intersecting pairs produce rotations with twice the ordered angle. An invariant set can contain moving points. A glide's non-zero parallel slide eliminates fixed points. Three non-collinear point agreements determine a known isometry, with both hypotheses essential.

E1. Which acts first in Sℓ ∘ T?  
E2. Parallel mirrors are 2.5 cm apart. What is the composite translation distance?  
E3. Reflect first in ℓ, then in m, where the ordered CCW angle is 40°. State the rotation.  
E4. A square's vertex set is invariant under a 90° rotation about its centre. Is any vertex fixed?

[Exit answers](../../solutions/transformations/02-composing-transformations.md#exit-check).

**Next planned batch:** X03–X04, similarity transformations, symmetry, patterns and tessellations. These chapters have not yet been written; see the [roadmap](../../CURRICULUM.md).
