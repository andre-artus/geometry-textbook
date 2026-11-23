# Solutions — F03: figures and classification

[Return to the chapter](../../chapters/foundations/03-figures-and-classification.md) · [Definitions](../../reference/definitions.md)

## Exercises

1. **(a) Yes**, assuming the stated chain is simple, closed and encloses an interior; it is a pentagon. **(b) No:** a circle has a curved boundary. **(c) No:** the chain is not closed. **(d) No:** the boundary is not simple. Other texts may discuss self-intersecting polygons separately; our convention excludes them unless explicitly introduced as an extension.
2. **(a) Hexagon, six vertices. (b) Octagon, eight vertices. (c) Decagon, ten vertices.** In a polygon each side leads to the next vertex, so the two counts agree.
3. **Sides:** $\overline{PQ}$, $\overline{QR}$, $\overline{RS}$ and $\overline{SP}$. **Diagonals:** $\overline{PR}$ and $\overline{QS}$. Boundary order identifies which vertices are adjacent.
4. **Equilateral and isosceles.** Three equal lengths satisfy both “three equal” and “at least two equal”. The definitions alone do not establish the triangle's angle measures. It is in fact acute: the later proof in [C03](../../chapters/congruence/03-triangle-and-quadrilateral-proofs.md#isosceles-equivalence) establishes three 60° angles. That theorem is not yet available when using only F03's definitions; a sketch is not its proof.
5. **Isosceles and obtuse.** It has at least two equal side lengths, and its supplied 106° angle is obtuse. It is not equilateral because 8 differs from 5.
6. **Scalene and right.** The distinct lengths establish scalene; the supplied 90° angle establishes right. The other two given angles are acute.
7. **Square, rectangle, rhombus, parallelogram, kite, trapezium and quadrilateral.** A square is a rectangle with four equal sides. Its rectangle membership gives parallelogram membership. Together with the equal sides, that gives rhombus and kite membership. Both parallel pairs give at least one parallel pair, hence trapezium membership. All are quadrilaterals. Turning the figure does not change its side lengths, angle measures or pairwise parallelism, so it does not change any defining property.
8. **(a) Yes, rhombus:** it is a parallelogram with four equal sides. **(b) No, not rectangle:** none of the supplied angles is right. **(c) Yes, kite:** four equal sides satisfy two pairs of equal adjacent sides. **(d) No, irregular:** the angles are not all equal, even though the sides are.
9. **Trapezium: yes. Parallelogram: no.** At least one parallel pair is present, but both pairs are not. A source requiring exactly one pair would also call this particular figure a trapezium; the conventions differ for figures with two parallel pairs, not for this example.
10. **$AB=AD$ and $BC=CD$.** Each equality pairs adjacent sides, and together the pairs cover all four sides. The condition does **not** forbid the two pair-lengths from agreeing. Four equal sides therefore satisfy the inclusive kite definition.
11. **Undetermined.** Regularity requires equal sides and equal interior angles. The side data establish the first requirement, but we do not know the second. “Not proved regular” is not the same as “proved irregular”.
12. The two one-tick sides have equal lengths; the two two-tick sides have equal lengths. **The different tick patterns do not prove unequal lengths between groups.** They state two equality groups and leave further equalities unresolved. For example, all four sides might still be equal.
13. **$OA=6\text{ cm}$; each diameter has length 12 cm.** OA is a radius, while a diameter consists of two radius portions. AB is a chord, but it has not been stated to pass through O, so the diameter calculation cannot automatically be used for it. A point strictly inside belongs to the **disk**, not to the circle, because its distance from O is smaller than the circle's fixed radius.
14. **Yes.** A diagonal is defined by its non-adjacent vertex endpoints; its definition does not require the whole segment to stay inside. In the concave example, a segment across the indentation between the two vertices bordering it passes outside. **An extra dot does not add a side:** it makes no change of direction, so it is not another polygon vertex under the stated convention.
15. For pentagon ABCDE in boundary order, the diagonals are **$\overline{AC}$, $\overline{AD}$, $\overline{BD}$, $\overline{BE}$ and $\overline{CE}$: five**. These are exactly the non-adjacent pairs, with reversed names omitted.

    For the general count, [F01](../../chapters/foundations/01-points-lines-segments-rays.md) gives $n(n-1)/2$ distinct endpoint pairs. Of these, exactly $n$ join adjacent vertices and are sides. Every remaining pair is a diagonal, so subtract the sides:

    $$\frac{n(n-1)}{2}-n=\frac{n(n-1)-2n}{2}=\frac{n(n-3)}{2}.$$

    For $n=5$, this gives $5\times2/2=5$, matching the list. For $n=3$, it gives zero, as expected for a triangle. The count applies to simple concave as well as convex polygons: it counts pairs of vertices, not only segments contained inside. Distinct endpoint pairs identify distinct segments, even when several segments overlap along a line.

<a id="exit-check"></a>
## Exit check

- **E1:** All side lengths equal **and** all interior angle measures equal.
- **E2:** Every square is a rectangle by definition. Not every rectangle is a square: a 5 cm by 3 cm rectangle has unequal adjacent side lengths.
- **E3:** The chord must pass through the centre.
- **E4:** Yes. Three equal side lengths include at least two equal side lengths.
