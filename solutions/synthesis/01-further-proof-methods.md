# P01 — Solutions: further proof methods

[Chapter](../../chapters/synthesis/01-further-proof-methods.md) · [Home](../../README.md)

1. **Some rectangle is not a square.** A 2 by 3 rectangle is a counterexample to the original universal claim. Squares still are rectangles; “none” would be the wrong negation.
2. Negation: **no point has both distances 2** for those endpoints. The original is false because two radius-2 circles at centre distance 6 are disjoint: 6 > 2 + 2.
3. Negations are **x ≤ 0** and **x ≠ y**. Replacing x > 0 by x < 0 would omit zero and would not be its full negation.
4. Converse: if isosceles, then equilateral — **false**, as a 5–5–6 triangle shows. Contrapositive: if not isosceles, then not equilateral — **true**, since every equilateral triangle has at least two equal sides. The original is true under inclusive classification.
5. **If a² + b² ≠ c², then C ≠ 90°.** For a = 4, b = 5, c = 6, 16 + 25 = 41 ≠ 36, so C is not right. Side inequalities establish an existing triangle.
6. The converse starts with equality and concludes a right angle. The contrapositive starts with inequality and rules out a right angle. Their truth relies on different logical directions, even though both geometric results have been established independently.
7. Suppose two angles are 90°. Their sum is 180°, and the third is positive in a non-degenerate triangle, making the total greater than 180°. This contradicts A03. Hence two right interior angles cannot occur.
8. Two obtuse angles each exceed 90°, so their sum already exceeds 180°. The third positive angle cannot decrease that sum. Contradiction with the triangle angle theorem proves at most one obtuse angle.
9. AC has changes (5, 2), so AC² = 25 + 4 = **29**. BD has changes (−5, 2), likewise **29**. AB is horizontal; BC changes x by −1, so is not vertical and cannot be perpendicular to AB. Thus the angle at B is not right and the convex quadrilateral is not a rectangle.
10. **A parallelogram with equal diagonals is a rectangle.** C03 proves that criterion; its parallelogram premise supplies the side/angle relationships absent in the counterexample.
11. **k > 0:** positive-radius circle centred at (2, −1). **k = 0:** singleton (2, −1). **k < 0:** no real points because squares have non-negative sum. These three cases exhaust all real k.
12. Treat **x = 3** directly before dividing; for x ≠ 3 division is permitted. Checking x > 3 alone omits all x < 3 inputs, so is not exhaustive.
13. **r < 3:** none since 2r < 6. **r = 3:** one midpoint. **r > 3:** two reflected off-line points by the strict two-circle intersection condition.
14. The two radius-5 circles intersect once on each side of AB; both satisfy the same distance equalities. An additional half-plane restriction could choose one. The absence of one point from a drawing does not remove it mathematically.
15. C05 shows two perpendicular bisectors of a non-degenerate triangle meet, establishing existence. Their intersection is equidistant from all three vertices, establishing correctness. Any other centre must lie on the same two distinct bisectors and hence be their one intersection, establishing uniqueness.
16. **SAS is accepted** as E-C1. **SSS, ASA/AAS and RHS are proved** using it and the stated placement/angle facts. One valid accepted/derived pair suffices.
17. It would use a consequence as an input to the proof that establishes that consequence's source. T03 avoids this by using the independent geometric movement foundation to preserve the chord, then deriving the coordinate formula after the identity.
18. **No.** There are infinitely many allowed triangles, including shapes and parameter cases not sampled. A general proof must derive the claim for every input satisfying its hypotheses, handling degeneracies or exclusions explicitly.
19. A, B, C are distinct points on one known circle. Candidate ray AT passes through A, T and C are on opposite sides of chord line AB, and ∠TAB = ∠ACB. Those premises permit the actual-tangent comparison and ray-uniqueness proof. Equal-looking angles or an apparently touching segment do not supply them.
20. An odd integer is 2k + 1; its square is 4k² + 4k + 1, odd. Thus an even square has an even integer root. Suppose √2 = m/n in lowest terms with positive integers m, n. Squaring gives m² = 2n², so m is even, say m = 2k. Then 4k² = 2n² gives n² = 2k², so n is even too. Both divisible by 2 contradict lowest terms. Therefore √2 is irrational. The fraction-reduction and integer parity facts were supplied in the argument.

<a id="exit-check"></a>
## Exit check

E1. **Some allowed P does not satisfy Q.** E2. **No.** E3. **Determine whether other allowed solutions exist.** E4. **No; it is a stated starting fact.**
