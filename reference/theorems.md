# Theorem register

[Home](../README.md) · [Definitions](definitions.md) · [Reasoning and proof](reasoning-and-proof.md)

This register lists named results whose proofs have been written. Definitions, supplied diagram data, measurement conventions and explicitly accepted foundations have different roles; they are not silently counted as proved theorems.

| Identifier | Statement and proof | Dependencies |
| --- | --- | --- |
| T-F04-01 | [Every square is a rhombus](../chapters/foundations/04-mathematical-statements-and-reasoning.md#square-is-rhombus) | F03 definitions of square, rectangle, parallelogram and rhombus. |
| T-F05-01 | [Rectangle perimeter: P = 2(l + w)](../chapters/foundations/05-length-and-perimeter.md#rectangle-perimeter) | Perimeter definition, length addition, arithmetic and the explicitly accepted rectangle opposite-side fact. |
| T-F06-01 | [Rectangle area from a finite grid: A = lw](../chapters/foundations/06-area-and-square-units.md#rectangle-area-proof) | A common finite subdivision of the side lengths, accepted elementary area properties, rectangle grid geometry and arithmetic. The arbitrary-real-length extension is accepted separately, not proved by that finite grid. |
| T-A01-01 | [Sectors partitioning a straight turn total 180°](../chapters/angles/01-angles-at-a-point-and-on-a-line.md#straight-line-sum) | Straight-turn definition and accepted angle addition; the sectors must cover the half turn without gaps or interior overlaps. |
| T-A01-02 | [Sectors partitioning a full turn total 360°](../chapters/angles/01-angles-at-a-point-and-on-a-line.md#around-point-sum) | Full-turn definition and accepted angle addition, with the same partition conditions. |
| T-A01-03 | [Vertically opposite angles have equal measures](../chapters/angles/01-angles-at-a-point-and-on-a-line.md#vertical-angle-theorem) | T-A01-01 and subtraction of equal quantities. |
| T-A01-04 | [A perpendicular crossing has four right angles](../chapters/angles/01-angles-at-a-point-and-on-a-line.md#perpendicular-crossing) | Perpendicular definition, T-A01-01 and T-A01-03. |
| T-A02-01 | [Parallel lines give equal alternate interior angles](../chapters/angles/02-parallel-lines-and-transversals.md#alternate-interior-theorem) | Accepted corresponding-angle rule E-P2, T-A01-03 and equality transitivity. |
| T-A02-02 | [Parallel lines give equal alternate exterior angles](../chapters/angles/02-parallel-lines-and-transversals.md#alternate-exterior-theorem) | E-P2, T-A01-03 and equality transitivity. |
| T-A02-03 | [Parallel lines give supplementary co-interior angles](../chapters/angles/02-parallel-lines-and-transversals.md#co-interior-theorem) | E-P2 and T-A01-01. |
| T-A02-04 | [Alternate and co-interior converse tests for parallelism](../chapters/angles/02-parallel-lines-and-transversals.md#parallel-tests) | The reverse direction of accepted E-P2, local T-A01-01/T-A01-03 and equality rules. |
| T-A02-05 | [Distinct coplanar lines perpendicular to one transversal are parallel](../chapters/angles/02-parallel-lines-and-transversals.md#common-perpendicular) | Distinct crossings, T-A01-04 and E-P2 in reverse. |
| T-A03-01 | [Triangle interior-angle sum is 180°](../chapters/angles/03-triangle-angle-theorems.md#triangle-angle-sum) | Non-degenerate Euclidean triangle, E-P1 for the auxiliary parallel, T-A02-01 for alternate angles and T-A01-01 for the straight-turn sum. |
| T-A03-02 | [Triangle exterior angle equals the sum of its remote interiors](../chapters/angles/03-triangle-angle-theorems.md#exterior-angle-theorem) | The specified non-reflex side-extension angle, T-A03-01 and a linear pair. |
| T-A03-03 | [Right-triangle complements; at most one right or obtuse interior angle](../chapters/angles/03-triangle-angle-theorems.md#right-obtuse-consequences) | T-A03-01 and positivity of all interior angles. |
| T-A03-04 | [Two equal corresponding angle pairs force equality of the third](../chapters/angles/03-triangle-angle-theorems.md#third-angle-theorem) | Two non-degenerate triangles, T-A03-01 and subtraction of equal readings. No side equality follows. |
| T-A04-01 | [Convex n-gon interior sum is (n − 2) × 180°](../chapters/angles/04-quadrilateral-and-polygon-angles.md#convex-angle-sum) | Convex boundary-vertex fan, T-A03-01 and angle addition. No triangulation-existence assumption is needed for that fan. |
| T-A04-02 | [The same sum for simple concave polygons](../chapters/angles/04-quadrilateral-and-polygon-angles.md#simple-polygon-angle-sum) | Accepted existence fact E-TR1; proved counts t = d + 1 and 3t = n + 2d; T-A03-01 and angle addition. Excludes holes and crossed boundaries. |
| T-A04-03 | [Consistently chosen convex exterior turns total 360°](../chapters/angles/04-quadrilateral-and-polygon-angles.md#exterior-sum) | Convexity, a linear pair at each vertex, and T-A04-01. Does not assert a 360° sum of unsigned turns for concave polygons. |
| T-A04-04 | [Individual angles of a convex equiangular n-gon](../chapters/angles/04-quadrilateral-and-polygon-angles.md#equal-angle-formulas) | Equal interior measures, T-A04-01 and T-A04-03; divide the corresponding total by n. Applies to regular polygons in particular. |
| T-C01-01 | [Congruence is reflexive, symmetric and transitive](../chapters/congruence/01-congruence-and-correspondence.md#congruence-relation) | Congruence definition and E-R1's inverse and combined motions. |
| L-C02-01 | [Equal sides give equal opposite angles](../chapters/congruence/02-triangle-congruence-criteria.md#isosceles-supporting-lemma) | Accepted SAS E-C1, comparing ABC with ACB; corresponding parts. Proved before SSS. |
| T-C02-01 | [SSS congruence](../chapters/congruence/02-triangle-congruence-criteria.md#sss) | C01 placement facts, L-C02-01, angle sums/differences and SAS. Inside, outside and endpoint cases handled separately. |
| T-C02-02 | [ASA congruence](../chapters/congruence/02-triangle-congruence-criteria.md#asa) | C01's segment alignment, half-plane ray uniqueness and unique intersection facts. |
| T-C02-03 | [AAS / SAA congruence](../chapters/congruence/02-triangle-congruence-criteria.md#aas) | Third-angle theorem T-A03-04, then ASA. |
| T-C02-04 | [RHS / HL congruence](../chapters/congruence/02-triangle-congruence-criteria.md#rhs) | Both triangles right, C01 placement, L-C02-01 and AAS. No use of Pythagoras. |
| T-C03-01 | [Equal sides iff equal opposite angles; equilateral iff equiangular](../chapters/congruence/03-triangle-and-quadrilateral-proofs.md#isosceles-equivalence) | Forward L-C02-01; converse ASA with swapped vertex order; 60° consequence uses T-A03-01. |
| T-C03-02 | [Isosceles apex median is perpendicular and an angle bisector](../chapters/congruence/03-triangle-and-quadrilateral-proofs.md#isosceles-median) | Midpoint definition, SSS, corresponding parts and a linear pair. |
| T-C03-03 | [Parallelogram opposite sides/angles equal; adjacent angles supplementary](../chapters/congruence/03-triangle-and-quadrilateral-proofs.md#parallelogram-properties) | Parallel definition, alternate angles, shared diagonal and ASA; co-interior sums. Supplies the deferred rectangle side fact. |
| T-C03-04 | [Parallelogram diagonals bisect one another](../chapters/congruence/03-triangle-and-quadrilateral-proofs.md#parallelogram-diagonals) | Internal diagonal crossing, T-C03-03 and alternate-angle ASA. |
| T-C03-05 | [Three sufficient parallelogram tests](../chapters/congruence/03-triangle-and-quadrilateral-proofs.md#parallelogram-tests) | Opposite equal sides: SSS; bisected diagonals: vertical angles and SAS; one same pair equal/parallel: SAS. Then alternate-angle converse tests. Convexity stated for the side tests. |
| T-C03-06 | [Common rectangle, rhombus and square descriptions agree](../chapters/congruence/03-triangle-and-quadrilateral-proofs.md#standard-definitions) | Four right angles: T-A02-05. Four equal sides: T-C03-02, RHS, ray uniqueness and T-C03-05(b). Nested F03 definitions. |
| T-C03-07 | [A parallelogram is a rectangle iff its diagonals are equal](../chapters/congruence/03-triangle-and-quadrilateral-proofs.md#rectangle-diagonals) | Forward SAS and T-C03-03; reverse SSS and adjacent supplementary angles. Parallelogram hypothesis retained. |
| T-C03-08 | [Rhombus diagonal properties; perpendicular-diagonal parallelogram test](../chapters/congruence/03-triangle-and-quadrilateral-proofs.md#rhombus-diagonals) | Forward T-C03-04 and T-C03-02 at all four vertices; reverse midpoint data, SAS and opposite-side equality. |
| T-C03-09 | [Convex kite diagonal perpendicularly bisects the other and bisects its endpoint angles](../chapters/congruence/03-triangle-and-quadrilateral-proofs.md#kite-diagonals) | Equal adjacent-side pairs, SSS, internal diagonal crossing, SAS and linear pair. Does not assert both diagonals bisect. |
| T-C03-10 | [A parallelogram is a square iff its diagonals are equal and perpendicular](../chapters/congruence/03-triangle-and-quadrilateral-proofs.md#square-diagonal-test) | T-C03-07, T-C03-08 and nested square/rectangle/rhombus definitions. |

The first entry is deliberately short: it demonstrates how a general proof makes every dependency visible. The completed angle and congruence chapters now include triangle, polygon and quadrilateral results. Construction, similarity and circle results will extend the register as their chapters are written.

## Accepted angle and Euclidean foundations

- [Angle addition](../chapters/angles/01-angles-at-a-point-and-on-a-line.md#angle-addition) applies to consecutive turns with non-overlapping interiors. Straight and full-turn values come from the degree convention in F02.
- [E-P1 and E-P2](../chapters/angles/02-parallel-lines-and-transversals.md#parallel-foundations) are accepted here: the unique parallel through an external point, and the two-way corresponding-angle criterion. The latter includes a converse test; its proof from another axiom system is not claimed here.

Derived alternate-angle and co-interior results must not be used to conceal a missing parallel hypothesis. To establish parallelism from angle data, use a justified converse in the appropriate direction.

## Accepted movement, placement and congruence foundations

- [E-R1](../chapters/congruence/01-congruence-and-correspondence.md#rigid-motion-foundation) accepts distance/angle preservation by translations, rotations and reflections, and their inverse and finite combined motions.
- [C01's placement facts](../chapters/congruence/01-congruence-and-correspondence.md#placement-facts) permit endpoint alignment of equal segments, choice of side by reflection, unique rays for prescribed openings in a half-plane, and unique points at positive distances on rays. Distinct lines meet at most once.
- [E-C1, SAS](../chapters/congruence/02-triangle-congruence-criteria.md#sas-foundation), is an explicitly accepted congruence criterion. It is not listed as a theorem proved here. SSS, ASA, AAS and RHS are proved results with the dependencies above.

These facts form this book's elementary Euclidean model. The criterion proofs concern existing non-degenerate triangles; they do not by themselves prove construction existence for arbitrary numerical data.

## Accepted decomposition fact for the concave extension

[E-TR1](../chapters/angles/04-quadrilateral-and-polygon-angles.md#triangulation-existence) accepts that every simple polygon in our setting admits a triangulation using its existing vertices. Existence is not proved in A04. The chapter separately proves the triangle count for any supplied vertex triangulation and deduces the angle sum. The convex fan proof is independent of this general existence fact.

## Accepted measurement facts kept separate from proved results

- [Length addition](../chapters/foundations/05-length-and-perimeter.md#length-addition) and invariance under movement without distortion supply the elementary length model.
- [Equal opposite sides of a rectangle](../chapters/foundations/05-length-and-perimeter.md#rectangle-measurement) is accepted when first needed in F05. Its independent geometric proof is now supplied by [T-C03-03](../chapters/congruence/03-triangle-and-quadrilateral-proofs.md#parallelogram-properties); that proof does not depend on the earlier acceptance.
- [Unit normalisation, invariance and finite additivity of area](../chapters/foundations/06-area-and-square-units.md#area-foundations) supply the elementary area model. The general rectangle formula's extension to arbitrary real side lengths is explicitly accepted after the finite-grid proof.

When a later chapter supplies a deferred proof, update the corresponding dependency rather than silently treating the earlier acceptance as a proof.
