# X02 — Full solutions

[Chapter](../../chapters/transformations/02-composing-transformations.md) · [Home](../../README.md)

1. **f first, then g**. The image is (g ∘ f)(P) = **g(f(P))**. The rightmost rule supplies the intermediate point for the next rule.
2. R ∘ T sends A first to 7 units right, then **7 units above O**. T ∘ R sends it first 4 units above O, then **3 units right and 4 units above O**. Equal rules must agree at every point, so this one differing image disproves equality.
3. First **reflect in the same ℓ**, then **translate 4 cm left**. If the original is Sℓ ∘ T, the inverse is **T⁻¹ ∘ Sℓ**. The reflection is its own inverse; the chronological list reads in the reverse order to the written composition.
4. Starting with g(f(P)), apply g⁻¹ to recover f(P), then f⁻¹ to recover **P**. Every final point is covered since both rules are bijections. Thus the inverse is **f⁻¹ ∘ g⁻¹**, not generally g⁻¹ ∘ f⁻¹.
5. **Reflection, half-turn and I are involutions**: their squares are I. A 90° rotation squared is a half-turn, which moves every off-centre point, so it is not an involution. A non-zero translation squared moves every point twice the positive distance in the same direction, so it is not an involution.
6. Total 150° + 240° = 390°, equivalent to **30° CCW about O**. No: the proof turns rays about one common centre. With different centres, neither a common radius nor simple addition about that centre has been established.
7. Six turns give 360°, hence **I**, fixing **every point**. One 60° step fixes **only O**. Fixed points belong to the final point rule, not to the intermediate path.
8. With s = −2 and d = 3, first position **2 cm**, second **4 cm**, net **+6 cm**. With s = 10, first **−10 cm**, second **16 cm**, again net **+6 cm**. The formula s + 2d works on either side of the mirrors, including cases where intermediate positions change sign.
9. First ℓ then m gives an **8 cm translation perpendicular from ℓ toward m**. Reversing gives 8 cm in the opposite direction. Both are non-zero translations and have **no fixed points**.
10. Two reflections in the same mirror give **I**, fixing every point. The d > 0 condition makes the lines distinct and supplies a direction from one to the other; no such direction is needed for the coincident-line identity.
11. Sₘ ∘ Sℓ is a **70° CCW rotation about their intersection O**. The reverse is **70° CW about O**. Double the ordered angle; preserve the declared mirror order.
12. Both orders give a **180° half-turn about O**. The two opposite senses yield the same final rule at half a revolution, so the reflections commute in this perpendicular case.
13. The result is **240° CCW about O**, equivalent to **120° CW about O**. The θ in this problem is the stated ordered-ray turn, not automatically the smallest angle between the unoriented lines.
14. **Segment AB is invariant**; A ↦ B, B ↦ A. **Only the midpoint M is fixed** by the whole-plane half-turn. Points elsewhere on AB move to their opposite positions. Invariance of a set does not mean every point is fixed.
15. **Two circle points are fixed**, the intersections with the diameter line, since exactly the mirror points are fixed. The centre stays fixed, and reflection preserves each radius, so every circle point maps to a circle point. The inverse reflection gives equality onto the whole circle. Thus **the circle is invariant**.
16. The glide has **no fixed points**: the unique perpendicular foot moves 5 cm along ℓ. Repeating it twice cancels the two reflections and gives a **10 cm translation along ℓ in the original slide direction**. Its inverse reflects in ℓ and slides **5 cm in the opposite direction**; the two parallel steps commute, so either chronological order is valid here.
17. For any P, reflection keeps its foot H on ℓ and reverses its perpendicular side at equal distance. Translation along ℓ moves H to H′ and preserves that perpendicular distance. Both orders therefore give the point over H′ on the opposite side, at that same distance; on-line points have distance zero. A translation across the mirror changes perpendicular position, so this argument no longer applies. For a counterexample, take P on ℓ and translate 1 cm perpendicularly to one side: translating then reflecting ends on the other side, while reflecting then translating stays on the first side.
18. Those three points are **collinear**. T-X02-06 requires three non-collinear points, precisely to exclude a common line of agreements between different isometries.
19. **Yes.** Both agree on those three points, so the theorem makes them the same everywhere. In fact each agrees with **I** on the three non-collinear points, so each must be **I**. Having a shared triple of fixed points is stronger than merely having three shared image pairs.
20. Let common non-collinear images be A′, B′, C′. If some X had distinct images U, V under the two isometries, distance preservation would give A′U = A′V, B′U = B′V and C′U = C′V. C05 would place all three anchors on the perpendicular bisector of UV, a contradiction. Hence the rules agree on every X. For the cautionary example, choose distinct D, E outside {A, B, C}. Define a rule fixing every point except **D ↦ E**, while E still maps to E. It fixes the three test points but collapses distance DE to zero and has two preimages of E, so it is **not an isometry**. The theorem cannot be applied before its hypotheses are known.

<a id="exit-check"></a>
## Exit check

E1. **T first**, then reflection in ℓ.  
E2. **5 cm**, twice the separation.  
E3. **80° CCW about the mirrors' intersection.**  
E4. **No.** The four vertices cycle; only the centre is fixed by that rotation of the whole plane.
