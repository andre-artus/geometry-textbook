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
| T-C05-01 | [Equal endpoint distances iff on the perpendicular bisector](../chapters/congruence/05-why-constructions-work-and-loci.md#equidistant-locus) | Forward SAS; reverse SSS and a linear pair; midpoint and on-line exceptions handled separately. Construction existence uses E-CX1. |
| T-C05-02 | [Angle-copying correctness](../chapters/congruence/05-why-constructions-work-and-loci.md#copy-angle-proof) | Retained radius and chord lengths, SSS and half-plane choice. Existence uses the source arrangement and E-CX1. |
| T-C05-03 | [Internal angle-bisector construction](../chapters/congruence/05-why-constructions-work-and-loci.md#angle-bisector-proof) | Equal circle radii, T-C05-01, E-CX1's opposite-side intersections, then SSS. Internal-ray placement proved. |
| T-C05-04 | [Perpendicular-construction correctness and unique foot](../chapters/congruence/05-why-constructions-work-and-loci.md#perpendicular-proof) | Circle radius data, T-C05-01, E-CX1/E-CX2 and C01 ray uniqueness. Two external feet would give a triangle with two right angles. |
| T-C05-05 | [Strict side inequalities and SSS existence; RHS existence condition](../chapters/congruence/05-why-constructions-work-and-loci.md#triangle-existence) | Explicitly derived from accepted E-CX1, not an independent proof of that foundation. SSS gives congruence uniqueness; doubled-base isosceles construction, T-C03-02 and reflection give RHS existence iff hypotenuse exceeds positive leg. |
| T-C05-06 | [Rectangle construction with prescribed adjacent lengths](../chapters/congruence/05-why-constructions-work-and-loci.md#rectangle-proof) | Perpendicular constructions, parallel/perpendicular rules, quadrilateral sum, T-C03-06 and T-C03-03. |
| T-C05-07 | [Fixed positive distance from a line gives two parallels](../chapters/congruence/05-why-constructions-work-and-loci.md#distance-to-line) | Unique perpendicular foot, parallel construction, rectangle opposite sides and ray-distance uniqueness; both inclusions proved. Zero distance gives the original line. |
| T-C05-08 | [Unique circumcentre of a non-degenerate triangle](../chapters/congruence/05-why-constructions-work-and-loci.md#circumcentre) | Two distinct nonparallel side perpendicular bisectors, T-C05-01, equality transitivity and unique line intersection. Non-collinearity essential. |
| T-M01-01 | [Right-triangle area bh/2](../chapters/measurement/01-area-by-rearrangement.md#right-triangle-area) | Rectangle completion, equal opposite sides and common diagonal give SSS; area invariance, rectangle formula and finite additivity. |
| T-M01-02 | [General triangle area bh/2](../chapters/measurement/01-area-by-rearrangement.md#triangle-area) | T-M01-01, length addition and area addition/subtraction. Interior, endpoint and exterior altitude feet all treated. |
| T-M01-03 | [Parallelogram area bh](../chapters/measurement/01-area-by-rearrangement.md#parallelogram-area) | Diagonal partition, T-C03-03, equal perpendicular separation of parallel lines and T-M01-02. |
| T-M01-04 | [Trapezium area (a + b)h/2](../chapters/measurement/01-area-by-rearrangement.md#trapezium-area) | Parallel bases, internal diagonal partition, T-M01-02 and area additivity. Includes the parallelogram case. |
| T-M02-01 | [Pythagoras](../chapters/measurement/02-pythagoras-and-its-converse.md#pythagorean-theorem) | Four SAS-congruent right triangles, complementary acute angles prove central square, T-M01-02, square/rectangle area, finite additivity and distributive law. |
| T-M02-02 | [Pythagorean converse](../chapters/measurement/02-pythagoras-and-its-converse.md#pythagorean-converse) | Separately constructed right triangle, T-M02-01 on that triangle, uniqueness of positive root and SSS. No initial right angle assumed in the original. |
| T-M02-03 | [Perpendicular is the unique shortest distance to a line](../chapters/measurement/02-pythagoras-and-its-converse.md#shortest-distance) | T-C05-04's unique foot, T-M02-01, positive extra leg square and order of non-negative squares. On-line zero-distance case separate. |
| T-M03-01 | [Circumference C = πd = 2πr](../chapters/measurement/03-measuring-circles.md#pi-circumference) | Accepted universal ratio E-MC1, its π notation, and d = 2r. Universality not proved by this algebra. |
| T-M03-02 | [Disk area A = πr², with explicit limiting assumptions](../chapters/measurement/03-measuring-circles.md#disk-area) | Finite central triangle fan area Pa/2 from M01; accepted polygon convergence and product limit E-MC2; T-M03-01. Not a proof of those convergence facts. |
| T-M03-03 | [Arc length and sector area as full-turn fractions](../chapters/measurement/03-measuring-circles.md#central-angle-sector) | Equal-angle rotation partitions, area additivity, accepted arc additivity and real-angle extension E-MC3. Sector perimeter adds 2r only for 0 < θ < 360. |
| T-M04-01 | [Cuboid volume lwh from finite subdivision](../chapters/measurement/04-solids-nets-and-prisms.md#volume-units) | Unit-cube normalisation, finite volume additivity and layers; fractional lengths share a common subdivision. Arbitrary real lengths use separately accepted E-V1. |
| T-M04-02 | [Closed right-prism surface area 2B + ph](../chapters/measurement/04-solids-nets-and-prisms.md#right-prism-measurement) | Rectangular lateral faces, base perimeter and finite area additivity; two base areas counted. Open cases omit only the specified bases. |
| T-M04-03 | [Right-prism volume Bh](../chapters/measurement/04-solids-nets-and-prisms.md#right-prism-measurement) | Right-triangle prism halves a cuboid; M01 base partitions extended through common height; spatial congruence invariance and finite additivity. Main polygon bases convex. |
| T-M05-01 | [Right-cylinder volume and surface area](../chapters/measurement/05-cylinders-pyramids-cones-and-spheres.md#cylinder) | Volume: constant disk sections compared with a right prism by accepted E-V2. Lateral area: accepted E-SM1 rectangle development; base areas from M03. |
| T-M05-02 | [Right regular pyramid surface area B + pl/2](../chapters/measurement/05-cylinders-pyramids-cones-and-spheres.md#pyramid) | Sum M01 triangular face areas with a common face altitude l; add base B. Bh/3 volume is separately accepted E-V3, not proved by that surface sum. |
| T-M05-03 | [Right-cone lateral area πrl and closed area πrl + πr²](../chapters/measurement/05-cylinders-pyramids-cones-and-spheres.md#cone) | Accepted E-SM1 sector development, joining arc 2πr, M03 sector area Ll/2. Slant height from M02. Cone volume remains accepted E-V3. |

The first entry is deliberately short: it demonstrates how a general proof makes every dependency visible. The completed chapters include angle, congruence, construction, locus and plane/solid-measurement results. Similarity and further circle results will extend the register as their chapters are written.

## Accepted angle and Euclidean foundations

- [Angle addition](../chapters/angles/01-angles-at-a-point-and-on-a-line.md#angle-addition) applies to consecutive turns with non-overlapping interiors. Straight and full-turn values come from the degree convention in F02.
- [E-P1 and E-P2](../chapters/angles/02-parallel-lines-and-transversals.md#parallel-foundations) are accepted here: the unique parallel through an external point, and the two-way corresponding-angle criterion. The latter includes a converse test; its proof from another axiom system is not claimed here.

Derived alternate-angle and co-interior results must not be used to conceal a missing parallel hypothesis. To establish parallelism from angle data, use a justified converse in the appropriate direction.

## Accepted movement, placement and congruence foundations

- [E-R1](../chapters/congruence/01-congruence-and-correspondence.md#rigid-motion-foundation) accepts distance/angle preservation by translations, rotations and reflections, and their inverse and finite combined motions.
- [C01's placement facts](../chapters/congruence/01-congruence-and-correspondence.md#placement-facts) permit endpoint alignment of equal segments, choice of side by reflection, unique rays for prescribed openings in a half-plane, and unique points at positive distances on rays. Distinct lines meet at most once.
- [E-C1, SAS](../chapters/congruence/02-triangle-congruence-criteria.md#sas-foundation), is an explicitly accepted congruence criterion. It is not listed as a theorem proved here. SSS, ASA, AAS and RHS are proved results with the dependencies above.

These facts form this book's elementary Euclidean model. The criterion proofs concern existing non-degenerate triangles; they do not by themselves prove construction existence for arbitrary numerical data.

## Accepted construction-existence foundations

[C04 explicitly accepts E-CX1–E-CX3](../chapters/congruence/04-straightedge-and-compass-constructions.md#construction-foundations): the two-circle intersection classification for distinct centres and positive radii; the existence of two line intersections for a sufficiently large circle; and the meeting of forward base-angle rays with positive openings totalling less than 180°. The tool model also allows a compass radius to be retained and transferred.

[T-C05-05](../chapters/congruence/05-why-constructions-work-and-loci.md#triangle-existence) derives the strict triangle side inequalities from that circle classification. It does not use those inequalities to prove the classification in return. Congruence criteria then establish uniqueness up to congruence for admissible data. Existence of an intersection, correctness of the output and uniqueness are audited separately.

## Accepted decomposition fact for the concave extension

[E-TR1](../chapters/angles/04-quadrilateral-and-polygon-angles.md#triangulation-existence) accepts that every simple polygon in our setting admits a triangulation using its existing vertices. Existence is not proved in A04. The chapter separately proves the triangle count for any supplied vertex triangulation and deduces the angle sum. The convex fan proof is independent of this general existence fact.

## Accepted measurement facts kept separate from proved results

- [Length addition](../chapters/foundations/05-length-and-perimeter.md#length-addition) and invariance under movement without distortion supply the elementary length model.
- [Equal opposite sides of a rectangle](../chapters/foundations/05-length-and-perimeter.md#rectangle-measurement) is accepted when first needed in F05. Its independent geometric proof is now supplied by [T-C03-03](../chapters/congruence/03-triangle-and-quadrilateral-proofs.md#parallelogram-properties); that proof does not depend on the earlier acceptance.
- [Unit normalisation, invariance and finite additivity of area](../chapters/foundations/06-area-and-square-units.md#area-foundations) supply the elementary area model. The general rectangle formula's extension to arbitrary real side lengths is explicitly accepted after the finite-grid proof.

When a later chapter supplies a deferred proof, update the corresponding dependency rather than silently treating the earlier acceptance as a proof.

## Accepted circle-measurement and limiting facts

[M03](../chapters/measurement/03-measuring-circles.md#pi-circumference) accepts **E-MC1**, the existence and universality of the circumference-to-diameter ratio. The formula C = πd is then an algebraic consequence, not a proof of that universality.

[E-MC2](../chapters/measurement/03-measuring-circles.md#disk-area) accepts convergence of inscribed polygon perimeters, apothems and areas, and passage to the product limit in Pa/2. [E-MC3](../chapters/measurement/03-measuring-circles.md#central-angle-sector) accepts arc-length additivity/invariance and continuous extension of rational angle-fraction results. The disk and sector derivations state these dependencies explicitly. They do not call a finite polygon or a finite rearrangement of curved pieces an exact rectangle.

## Accepted spatial and solid-measurement facts

[M04's E-S1](../chapters/measurement/04-solids-nets-and-prisms.md#spatial-foundations) supplies elementary spatial plane/perpendicular facts. Its [volume model](../chapters/measurement/04-solids-nets-and-prisms.md#volume-units) accepts non-negative volume, spatial rigid-motion invariance and finite additivity; E-V1 extends the cuboid product formula to arbitrary positive real lengths. The [five Platonic solids](../chapters/measurement/04-solids-nets-and-prisms.md#platonic-solids) are recorded as an accepted classification. A local vertex-angle restriction is explored optionally, not presented as a global existence proof.

[M05](../chapters/measurement/05-cylinders-pyramids-cones-and-spheres.md#solid-measurement-foundations) accepts **E-V2**, Cavalieri's all-level section-area comparison; **E-V3**, V = Bh/3 for pyramids/cones; and **E-SM1**, area-preserving cylinder/cone developments. [E-SM2](../chapters/measurement/05-cylinders-pyramids-cones-and-spheres.md#sphere-ball) accepts S = 4πr² and V = 4πr³/3 for sphere surface and enclosed ball volume. The formula applications are not counted as proofs of those accepted facts. Half-ball formulas follow by symmetry and by counting the disk base when exposed.
