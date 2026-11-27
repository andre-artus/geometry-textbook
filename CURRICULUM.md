# Topic roadmap

[Home](README.md) · [Project plan](PROJECT-PLAN.md) · [CAPS reference notes](reference/caps-cross-reference.md)

This book is organised by mathematical ideas and their prerequisites, for an older student studying independently. It develops the geometry broadly associated with Grades 5–12, including earlier foundations where needed. School grades do not determine the chapter order, reading level or pace.

The roadmap groups 48 chapters into ten parts. **All 48 chapters in Parts I–X are complete, with matching solutions and 244 SVG diagrams.** Every topic below links to its chapter.

Read the parts in order for one complete route. Once the foundations are secure, the prerequisite column also supports alternative routes. Mathematical reasoning begins in F01, becomes explicit in F04, and continues throughout. Each chapter may contain several study sessions.

## Part I — Language, objects and reasoning

Folder: `foundations`. Entry knowledge: ordinary arithmetic and willingness to read mathematical notation. Supply short refreshers for any arithmetic a particular chapter requires.

| ID | Topic and intended outcome | Main prerequisites |
| --- | --- | --- |
| F01 | **[Points, lines, segments and rays](chapters/foundations/01-points-lines-segments-rays.md)** — distinguish objects from drawings and measurements; interpret names; justify a complete list of endpoint pairs. | None |
| F02 | **[Angles and directions](chapters/foundations/02-angles-and-directions.md)** — rays and vertices, angle notation and measures, turns and degrees, angle types, protractor use, parallel and perpendicular lines. | F01 |
| F03 | **[Figures and classification](chapters/foundations/03-figures-and-classification.md)** — closed figures, polygons, circles and basic circle vocabulary; triangles, quadrilateral families and inclusive definitions. Separate definitions from unproved properties. | F01, F02 |
| F04 | **[Mathematical statements and reasoning](chapters/foundations/04-mathematical-statements-and-reasoning.md)** — definitions, primitive objects, accepted foundations, claims, examples, counterexamples, implication, converse, necessary/sufficient conditions and a first direct proof. | F01, F02, F03 |
| F05 | **[Length and perimeter](chapters/foundations/05-length-and-perimeter.md)** — measurement, metric units, precision, exact versus measured data, boundary lengths and composite figures. | F01, F03, F04 |
| F06 | **[Area and square units](chapters/foundations/06-area-and-square-units.md)** — covering, rectangles, squares and composite regions; why equal areas need not give equal perimeters. | F03, F05 |

The early material is concise and precise, with diagnostic questions that let a confident reader move quickly. An elementary concept does not imply a young audience. Introduce a rigorous distinction when it helps, then explain it fully.

## Part II — Angle relationships and deduction

Folder: `angles`.

| ID | Topic and intended outcome | Main prerequisites |
| --- | --- | --- |
| A01 | **[Angles at a point and on a line](chapters/angles/01-angles-at-a-point-and-on-a-line.md)** — straight-line and full-turn sums, vertically opposite angles and missing-angle arguments. | F02, F04; equation refresher |
| A02 | **[Parallel lines and transversals](chapters/angles/02-parallel-lines-and-transversals.md)** — corresponding, alternate and co-interior angles, their converses and an explicit Euclidean parallel-line foundation. | A01 |
| A03 | **[Triangle angle theorems](chapters/angles/03-triangle-angle-theorems.md)** — prove the interior-angle sum using a parallel through a vertex; exterior angles and multi-step deductions. | A02, F03 |
| A04 | **[Quadrilateral and polygon angles](chapters/angles/04-quadrilateral-and-polygon-angles.md)** — triangulation, interior/exterior sums and algebraic deductions; distinguish convex cases from extensions using the explicit accepted triangulation fact. | A03, F03 |

Reasoning focus: hypotheses, conclusions, linked reasons and the difference between measurement evidence and a general proof.

## Part III — Congruence, constructions and geometric proof

Folder: `congruence`.

| ID | Topic and intended outcome | Main prerequisites |
| --- | --- | --- |
| C01 | **[Congruence and correspondence](chapters/congruence/01-congruence-and-correspondence.md)** — matching vertices, rigid motions described geometrically, and invariants of congruent figures. | F03, F04, A03 |
| C02 | **[Triangle congruence criteria](chapters/congruence/02-triangle-congruence-criteria.md)** — state SAS as an accepted foundation; establish/use SSS, ASA/AAS and RHS with their conditions; explain the failure of AAA and general SSA as congruence tests. | C01 |
| C03 | **[Triangle and quadrilateral proofs](chapters/congruence/03-triangle-and-quadrilateral-proofs.md)** — isosceles results and converses, parallelogram properties and tests, and special quadrilaterals. | C02, A04 |
| C04 | **[Straightedge-and-compass constructions](chapters/congruence/04-straightedge-and-compass-constructions.md)** — circles, perpendicular and angle bisectors, perpendiculars, specified angles, triangles and rectangles; state the tool model and accepted existence facts. | C03, F03, F05 |
| C05 | **[Why constructions work; loci](chapters/congruence/05-why-constructions-work-and-loci.md)** — prove procedures using congruence and equal-distance arguments; distinguish existence from uniqueness; complete loci and circumcentre. | C04, C02, C03, F04 |

Reasoning focus: proof planning, auxiliary lines, paragraph and statement–reason arguments, theorem/converse distinctions and avoiding circular proofs. Circle terminology appears in F03; circle theorems are developed later.

## Part IV — Measurement in the plane and in space

Folder: `measurement`.

| ID | Topic and intended outcome | Main prerequisites |
| --- | --- | --- |
| M01 | **[Area by rearrangement](chapters/measurement/01-area-by-rearrangement.md)** — triangle, parallelogram and trapezium formulas, perpendicular height, composite areas and formula justification. | F06, A03, C03, C05 |
| M02 | **[Pythagoras and its converse](chapters/measurement/02-pythagoras-and-its-converse.md)** — a dissection proof, tests for right triangles, exact roots, shortest distance and length/area applications. | M01, A03, C04; squares-and-roots refresher included |
| M03 | **[Measuring circles](chapters/measurement/03-measuring-circles.md)** — circumference, π, disk area, arcs and sectors; explicit limiting assumptions and composite boundaries. | F03, M01, M02; fraction/ratio refresher included |
| M04 | **[Solids, nets and prisms](chapters/measurement/04-solids-nets-and-prisms.md)** — faces, edges, vertices, curved surfaces, views, Platonic solids, surface area, cubic units, volume and capacity. | F03, F05, A04, M01; cubic-unit refresher included |
| M05 | **[Cylinders, pyramids, cones and spheres](chapters/measurement/05-cylinders-pyramids-cones-and-spheres.md)** — surface area, volume and composites; explicit spatial comparisons, developments and accepted measurement facts. | M02, M03, M04 |

Reasoning focus: units, dimensional checks, exact and approximate values, explaining formulas and the limitations of perspective drawings. Area/volume scale laws are proved in S04 after similarity.

## Part V — Similarity and proportional geometry

Folder: `similarity`.

| ID | Topic and intended outcome | Main prerequisites |
| --- | --- | --- |
| S01 | **[Similarity and enlargement](chapters/similarity/01-similarity-and-enlargement.md)** — ratios, correspondence, positive scale factors and dilations; area-first parallel lemma, dilation properties and AA similarity in that dependency order. | A03, C02, M01; ratio/proportion refresher included |
| S02 | **[Similarity criteria and parallel division](chapters/similarity/02-similarity-criteria-and-parallel-division.md)** — SAS/SSS and right-triangle tests, proportional division/converse, parallel intervals and exact constructions. | S01, A02, C04 |
| S03 | **[Midpoints, medians and right triangles](chapters/similarity/03-midpoints-medians-and-right-triangles.md)** — midpoint theorem, centroid concurrency/ratios, six equal areas, right-altitude products and hypotenuse-median converse. | S02, C03, M01; M02 square-root bridge |
| S04 | **[Length, area and volume scale](chapters/similarity/04-length-area-and-volume-scale.md)** — derive k, k² and k³ for positive k; spatial similarity, deferred pyramid/cone/ball volume proofs, scale drawings and models. | S01, M01, M02, M03, M04, M05; powers/cube-root bridge included |

Reasoning focus: proportion as a geometric relationship, deriving rather than memorising scale laws, and distinguishing similarity from congruence.

## Part VI — Transformations and symmetry

Folder: `transformations`.

| ID | Topic and intended outcome | Main prerequisites |
| --- | --- | --- |
| X01 | **[Isometries](chapters/transformations/01-isometries.md)** — precise point rules and constructions for translations, reflections and rotations; fixed points, candidate-motion checks and line/midpoint/parallel invariants. | C01, C05, F02; M02 for a displacement check |
| X02 | **[Composing transformations](chapters/transformations/02-composing-transformations.md)** — order, inverses, reflection-pair proofs, invariant sets, glide reflections and three-point determination. | X01, C05; signed-position/turn bridge included |
| X03 | **[Similarity transformations](chapters/transformations/03-similarity-transformations.md)** — factor/inverse rules, scale-isometry separation, different-centre effects, centre change and determination. | X02, S01, S03, S04 |
| X04 | **[Symmetry, patterns and tessellations](chapters/transformations/04-symmetry-patterns-and-tessellations.md)** — regular-polygon central fan and symmetry counts, bounded/infinite patterns, regular tiling classification and global constructions. | X02, A04, C03, C05, F03 |

This part develops the elementary rigid motions used in C01. Coordinate rules are supplied in K05 after coordinates have been introduced.

## Part VII — Coordinates and analytic geometry

Folder: `coordinates`.

| ID | Topic and intended outcome | Main prerequisites |
| --- | --- | --- |
| K01 | **[The Cartesian plane](chapters/coordinates/01-the-cartesian-plane.md)** — signed-number/absolute-value bridge, coordinate existence and uniqueness, quadrants, axis distances, coordinate conditions and calibrated displays. | F01, F05, F06, C05; signed-number bridge included |
| K02 | **[Distance and midpoint](chapters/coordinates/02-distance-and-midpoint.md)** — distance from Pythagoras, midpoint from geometric parallel cuts, missing endpoints, multiple/no solutions, unit checks and coordinate proofs. | K01, M02, S03, C03 |
| K03 | **[Slope, straight lines and intersections](chapters/coordinates/03-slope-lines-and-intersections.md)** — constant-slope and whole-line equations, proved parallel/perpendicular tests, systems and foot distances with exceptional cases. | K02, S01, X01, M02, C05; equation bridge included |
| K04 | **[Circle equations](chapters/coordinates/04-circle-equations.md)** — distance loci, completing squares, quadratic formula, line/circle and circle/circle systems, tangent-radius equivalence and tangent equations. | K03, K02, F03, M02, C05; quadratic bridge included |
| K05 | **[Coordinate proofs and transformation rules](chapters/coordinates/05-coordinate-proofs-and-transformation-rules.md)** — derive rigid-motion/dilation rules; retain general parameters and exceptions; independently justify midpoint averages, prove centroid concurrency and the rectangle test; find image equations by inverse substitution. | K04, X03, C03, S01; S03 for comparison |

Reasoning focus: turning a geometric condition into an equation, keeping exceptional cases visible and choosing coordinates without assuming the desired result.

## Part VIII — Circle geometry

Folder: `circles`.

| ID | Topic and intended outcome | Main prerequisites |
| --- | --- | --- |
| O01 | **[Chords and the centre](chapters/circles/01-chords-and-the-centre.md)** — perpendiculars and valid midpoint converses, diameter exceptions, chord length/distance equality and order, specified arcs and central angles. | F03, C02, C03, C05, M02 |
| O02 | **[Angles subtended by arcs and chords](chapters/circles/02-angles-subtended-by-arcs-and-chords.md)** — intercepted arcs and reflex readings, all centre/circumference proof positions, same-segment results, semicircle theorem/converse and interior chord-intersection half-sum. | O01, A03, C03, S03; K02–K03 for coordinate comparison |
| O03 | **[Cyclic quadrilaterals](chapters/circles/03-cyclic-quadrilaterals.md)** — opposite/exterior angle results, circumradius lemma and independently proved same-chord converse tests, cyclic rectangles and rhombi. | O02, A04, C02, C05, F04 |
| O04 | **[Tangents and exterior circle angles](chapters/circles/04-tangents.md)** — geometric radius–tangent equivalence, existence/completeness of external tangents, equal lengths, tangent–chord theorem/converse with ray/side conditions, and exterior half-difference proofs for secants and tangents. | O03, C02, C04, M02, F04 |
| O05 | **[Products and power of a point](chapters/circles/05-products-and-power-of-a-point.md)** — AA proofs of chord/secant/tangent products, signed power, inside/outside/boundary cases and membership/order-sensitive converse tests. | O04, S02, M02; K04 quadratic bridge for selected exercises |
| O06 | **[Circle proof workshop](chapters/circles/06-circle-proof-workshop.md)** — dependency maps, contact-chord formula, altitude circles, parallel tangent equivalence, product converses and tangential-quadrilateral side sums. | O05, C05, S03, A02 |

The proofs use congruence and similarity already established. Circle equations in K04 provide another approach, but this part's core synthetic proofs do not require analytic geometry.

## Part IX — Trigonometry and geometric applications

Folder: `trigonometry`.

| ID | Topic and intended outcome | Main prerequisites |
| --- | --- | --- |
| T01 | **[Right-triangle trigonometry](chapters/trigonometry/01-right-triangle-trigonometry.md)** — derive sine, cosine and tangent from similarity; inverse functions, calculator use and applications. | S01, M02; calculator bridge |
| T02 | **[Unit circle and directed angles](chapters/trigonometry/02-unit-circle-and-directed-angles.md)** — directed angles, reference angles, signs and extending the ratios beyond acute angles. | T01, K04 |
| T03 | **[Exact values and identities](chapters/trigonometry/03-exact-values-and-identities.md)** — special angles, sin²θ + cos²θ = 1, reduction relationships, compound/double-angle identities and domain conditions. | T02, K02, K05; radical/algebra bridge |
| T04 | **[General triangle rules](chapters/trigonometry/04-general-triangle-rules.md)** — derive the sine, cosine and area rules; handle ambiguous SSA cases and choose an appropriate rule. | T03, M01, K02, C05; O02 for circumradius extension |
| T05 | **[Bearings, heights and spatial geometry](chapters/trigonometry/05-bearings-heights-and-spatial-geometry.md)** — identify useful plane sections, apply general/right-triangle methods and assess measurement uncertainty. | T04, M05, K03 |

T01 can be studied immediately after S01 and M02; finishing the circle-proof part is not a prerequisite for beginning trigonometry.

## Part X — Synthesis, modelling and further proof

Folder: `synthesis`.

| ID | Topic and intended outcome | Main prerequisites |
| --- | --- | --- |
| P01 | **[Further proof methods](chapters/synthesis/01-further-proof-methods.md)** — contradiction, contrapositive, cases, existence and uniqueness; audit the foundations used in earlier results. | F04, C05, S03, O04 |
| P02 | **[Integrated proof workshop](chapters/synthesis/02-integrated-proof-workshop.md)** — unfamiliar diagrams, working backwards to plan a forward proof, error analysis and alternative solutions. | P01, K05, O06, T04, S03 |
| P03 | **[Loci, design and modelling](chapters/synthesis/03-loci-design-and-modelling.md)** — combine geometric conditions, constraints, scale and spatial reasoning; justify and evaluate a design. | P02, S04, T05 |
| P04 | **[Cumulative assessments and onward study](chapters/synthesis/04-cumulative-assessments-and-onward-study.md)** — diagnostics, full solutions, projects and optional introductions to vectors, Euler's formula and other geometries. | P03 |

Further proof methods build on the direct arguments used throughout the book. Optional extensions are not prerequisites for the main route.

## Prerequisite bridges

The following refreshers appear before, or within, the first chapter that needs them. Follow their links whenever an arithmetic or algebra gap interrupts the geometry.

| Bridge | First needed | Required content |
| --- | --- | --- |
| Equations | [A01, Section 2](chapters/angles/01-angles-at-a-point-and-on-a-line.md#2-a-short-equation-refresher) | Variables, equality, substitution and simple linear equations. |
| Fractions and ratios | [M03, Section 1](chapters/measurement/03-measuring-circles.md#1-refresher-ratios-and-a-fraction-of-a-whole), extended in [S01, Section 1](chapters/similarity/01-similarity-and-enlargement.md#1-ratios-proportional-lengths-and-a-chosen-direction) | Fractions, equivalent ratios, compatible units, scale direction and solving proportions supplied. |
| Squares, roots and exact values | [M02, Section 1](chapters/measurement/02-pythagoras-and-its-converse.md#1-refresher-squares-roots-and-exact-lengths) | Square roots, irrational lengths and justified approximations. |
| Units and dimensions | [M04, Sections 6–8](chapters/measurement/04-solids-nets-and-prisms.md#6-cubic-units-and-a-volume-model) | Cubic conversions, dimensional checks and volume/capacity units; square conversions already supplied in F06. |
| Powers and formulas | [S04, Section 1](chapters/similarity/04-length-area-and-volume-scale.md#1-powers-roots-and-the-direction-of-comparison) | Powers, positive cube roots, inverse area/volume factors and formula substitution supplied. |
| Signed numbers | [X02, Section 3](chapters/transformations/02-composing-transformations.md#3-a-short-bridge-signed-positions-and-turns), extended in [K01](chapters/coordinates/01-the-cartesian-plane.md#1-signed-positions-differences-and-absolute-value) | Signed ruler positions/turn sense supplied in X02; K01 supplies ordering, signed changes, absolute value and negative plane coordinates. |
| Lines and quadratics | [K03, Section 2](chapters/coordinates/03-slope-lines-and-intersections.md#2-algebra-needed-for-line-equations), [K04, Sections 2–3](chapters/coordinates/04-circle-equations.md#2-completing-squares-reveals-the-geometry) | Equivalent rearrangements, substitution/elimination, completing squares, derived quadratic formula/discriminant and admissible solutions supplied. |
| Calculators and rounding | [T01](chapters/trigonometry/01-right-triangle-trigonometry.md#2-calculator-and-function-notation) | Degree mode, inverse functions, guard digits and final rounding. |
| Radical and trig algebra | [T03](chapters/trigonometry/03-exact-values-and-identities.md), [T04](chapters/trigonometry/04-general-triangle-rules.md) | Exact values, identities, rearrangement and domain restrictions. |

## CAPS information

Use concept-level notes linked to the [CAPS cross-reference](reference/caps-cross-reference.md). State which version of a concept is being dated: informal recognition, explicit definition, a criterion, application or formal proof. Do not attach one school grade to a whole topic that develops over several years. Unverified first-introduction grades remain unassigned until checked.
