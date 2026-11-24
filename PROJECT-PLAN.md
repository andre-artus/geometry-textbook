# Project plan

[Home](README.md) · [Chapter roadmap](CURRICULUM.md)

## Purpose and agreed direction

Build a connected geometry textbook as Markdown files with original SVG diagrams for an older student working independently. Its scope broadly covers the geometry associated with Grades 5–12, with earlier foundations supplied where needed. Use explicit explanations, full worked examples and reasoned solutions, written in a mature, direct voice.

The book should answer three questions repeatedly: **What does this mean? Why is it true? When may I use it?** Organise chapters and folders by topics and mathematical dependencies. Record CAPS first-introduction grades as supplementary, sourced information for individual concepts. Grade labels do not prescribe the reader's route, age or pace.

## Scope

The main route includes plane and solid geometry, measurement, constructions and loci, transformations, coordinates, congruence, similarity, circles, trigonometry and increasingly demanding proofs. A short bridge supplies arithmetic and algebra when geometry first needs them. This is a geometry textbook, not a replacement for a complete mathematics course.

Include metric units, exact and approximate answers, estimation and dimensional checks. Introduce real-world tasks alongside abstract problems. Teach a three-dimensional object through several views and nets, so perspective drawings do not carry the explanation alone.

Optional extensions, clearly separated from the main route, may include vectors, Euler's formula for convex polyhedra, alternative geometries and additional construction problems. No required lesson may depend on an optional extension.

## Organising principles

- **One connected route.** Every required prerequisite must already have been taught or be supplied in a linked bridge. Consolidate repeated school-year treatments into a coherent development of each topic.
- **An older reader.** Begin foundations concisely, explain notation precisely and provide diagnostic routes through familiar material. Assume maturity, while checking the mathematics actually needed. Use arithmetic refreshers when required.
- **CAPS as reference information.** Distinguish first recognition, explicit definition, criteria, applications and formal proofs. Verify introduction grades against the official statements; leave uncertain dates unassigned. Keep a source location for each confirmed note.
- **Definitions have a home.** Give each term a highlighted definition or, for a primitive idea, an honest introductory description with a stable anchor. Link important uses back to that explanation. The index points to these locations rather than duplicating competing definitions.
- **Notation is taught.** Explain a symbol when it first appears, read it aloud in words, show an example and add it to the notation index. Distinguish an object from its measurement.
- **Reasons begin early.** Start with explaining classifications, listing all possibilities and finding counterexamples. Develop deduction, theorem use and formal proof gradually.
- **Exploration and proof have different jobs.** Measurement, folding and software can suggest a result. A general theorem needs a valid argument from the stated foundations.
- **Practice supports independence.** Move from direct practice to mixed problems, error analysis, explanations and challenges. Supply solutions that expose the reasoning rather than just final values.

## File structure

```text
geometry-textbook/
  README.md
  PROJECT-PLAN.md
  CURRICULUM.md
  AUTHORING.md
  reference/
    definitions.md
    notation.md
    reasoning-and-proof.md
    caps-cross-reference.md
    theorems.md
  chapters/foundations/01-points-lines-segments-rays.md
  solutions/foundations/01-points-lines-segments-rays.md
  diagrams/foundations/01-line-segment-ray.svg
  diagrams/foundations/01-three-points.svg
  chapters/angles/01-angles-at-a-point-and-on-a-line.md
  solutions/angles/01-angles-at-a-point-and-on-a-line.md
  diagrams/angles/01-intersecting-lines.svg
  templates/chapter-template.md
```

Other topics follow the same matching-folder pattern: `congruence`, `measurement`, `similarity`, `transformations`, `coordinates`, `circles`, `trigonometry` and `synthesis`. Use topic identifiers such as F01 and A01. The first plan's grade identifiers have been replaced throughout. If a chapter grows too long, split it into short linked lessons while preserving its identifier in the catalogue. The theorem register tracks proved results and accepted starting facts separately. Add a bridge directory when its content is first written; avoid empty reference files that look complete.

## Staged delivery

These are manageable review batches, not estimates of calendar time. A chapter can contain several study sessions; its final length follows the content rather than a fixed word count.

| Instalment | Deliverable | Completion test |
| --- | --- | --- |
| 0 — complete | Revised topic roadmap, conventions, reference pages, CAPS starter notes, sample chapter, solutions and two SVGs | The structure and older-reader voice are reviewable; all local links resolve. |
| 1 — complete | F02–F04: angles, classification and explicit reasoning | Definitions and notation support short, justified arguments. |
| 2A — complete | F05–F06: length, perimeter and area | Formulas have explicit measurement assumptions; composite boundaries and covered regions are distinguished. |
| 2B — complete | A01–A02: angles at a point/on a line and parallel lines | Basic deductive angle relationships and the Euclidean parallel-line foundation are secure. |
| 3A — complete | A03–A04: triangle, quadrilateral and polygon angle theorems | Direct convex proofs, the stated concave-supporting fact and consistent exterior-turn conventions are distinguished. |
| 3B — complete | C01–C03: congruence, criteria and geometric proofs | Correspondence and justified triangle criteria support triangle and quadrilateral side/angle/diagonal results. |
| 4A — complete | C04–C05: construction procedures, proofs and loci | Exact tools and existence foundations are explicit; locus proofs cover both inclusions, exceptional cases and all admissible branches. |
| 4B — complete | M01–M03: area, Pythagoras and circle measurement | Formulas connect to prior geometry; exact roots and accepted extensions are explained. |
| 5A — complete | M04–M05: solids, nets, surface area, volume and capacity | Spatial assumptions, finite prism proofs, developments and accepted formulas are distinguished; exposed surfaces and capacity are checked. |
| 5B — complete | S01–S02: similarity, enlargement, criteria and parallel division | An area-first lemma supports dilation properties and AA; rescaled congruence supports other criteria and non-circular division proofs. |
| 5C — complete | S03–S04: midpoints, medians, right triangles and scale laws | Centroid concurrency and right-altitude products are proved; section profiles supply deferred volume proofs before the general volume scale law. |
| 6A — complete | X01–X02: isometries and composition | Precise rules and existing E-R1 support line/midpoint invariants, inverse order, reflection-pair proofs, invariant sets, glides and three-point determination. |
| 6B — complete | X03–X04: similarity transformations, symmetry and tessellations | Centre changes and factor composition are proved; regular-polygon counts and tiling angle restrictions have separate existence constructions. |
| 6C — complete | K01–K02: Cartesian plane, distance and midpoint | Signed coordinates, calibrated axes and geometric proofs establish distance/midpoint formulas with exceptional cases and complete equation solutions. |
| 6D — complete | K03–K04: slope, lines, intersections and circle equations | Slope and tangent tests are proved from earlier geometry; linear/quadratic bridges and full intersection cases retain all domain restrictions. |
| 6E — complete | K05: coordinate proofs and transformation rules | Geometric motion definitions yield analytic rules; parameter cases, midpoint-proof dependencies and inverse image substitutions are explicit. |
| 7A — complete | O01–O02: chords/centres and circle angles | Congruence supports chord results; the centre/circumference theorem includes positional cases and valid converses. |
| 7B — complete | O03–O04: cyclic quadrilaterals and tangents | Independent angle converses establish circles/tangents; external-tangent construction covers existence, correctness and completeness. |
| 7C — complete | O05–O06: products, power and circle proof workshop | Similarity derives segment products with inside/outside conditions; mixed proofs retain clear theorem/converse dependencies. |
| 8A — complete | T01–T02: ratios, inverses and unit circle | Trigonometric ratios and general-triangle rules connect to similarity and spatial applications. T01 may be written earlier once its prerequisites exist. |
| 8B — complete | T03–T04: identities and general-triangle rules | Identities and triangle rules have explicit domain restrictions; spatial applications identify the correct plane. |
| 8C — complete | T05: bearings, heights and spatial geometry | Horizontal directions, projection planes and measurement bounds are explicit. |
| 9A — complete | P01–P02: proof methods and integrated proofs | Proof methods retain their hypotheses; independent routes expose missing premises. |
| 9B — complete | P03–P04: design and cumulative assessments | Integrated proofs, design problems and cumulative assessments have full solutions; reference notes and navigation are consistent. |

At the end of each batch, review mathematical accuracy, reader difficulty and visual clarity before expanding the next batch. Keep the roadmap's completion status truthful.

## Chapter delivery standard

Each finished chapter contains:

1. Its topic identifier, goals, prerequisites and a short diagnostic with answers and a suggested route for a confident reader.
2. Motivation, carefully introduced definitions and notation, and labelled SVG diagrams.
3. Worked examples showing why each main step is allowed; at least one misconception or error to analyse.
4. Guided practice, independent exercises, a reasoning task and a clearly marked optional challenge.
5. A brief recap, an exit check, links for revision and a separate complete solution file. Add a concise CAPS note when its concept-level mapping has been verified.

Normal chapters should include several worked examples and enough varied practice to support the objectives, usually 12–20 exercises. A short introductory lesson can use fewer. Quantity is not a substitute for covering distinct ideas. Diagrams need captions, text alternatives and explicit information about scale.

## Mathematical quality checks

- Check every numerical result independently, including units, rounding and alternative valid answers.
- For each proof, list the facts it uses and confirm that they were established earlier or explicitly accepted as foundations. Do not justify a theorem using its own converse.
- Label an activity as an investigation when it supplies evidence rather than a general proof.
- Test definitions with borderline cases: a tilted square, an equilateral isosceles triangle, a square as a rectangle, and a trapezium under the book's stated convention.
- Make all hidden geometric conditions explicit: non-collinearity, positive lengths, distinct points, non-zero denominators and domain restrictions where needed.
- Check that diagram labels, equality marks, angle arcs and coordinates match the prose. Use markings or stated data, not appearance, as premises.
- Check every exercise against its solution, all local links and anchors, SVG validity and diagram readability at normal reading size and in monochrome.

## Decisions deliberately left open

The agreed defaults are English, metric units, topic organisation, an older independent reader, full solutions and supplementary CAPS information. Use a decimal point and state that some schools use a decimal comma. Use inclusive shape classifications, with local vocabulary alternatives explained.

Useful feedback after the sample: whether the pace feels right, whether solutions should offer hints before the full answer, and whether diagrams need larger labels. These choices do not block the foundation work. A printable edition or an interactive website would be a separate later output; the Markdown and SVG source remains the primary book.

## Current status

Instalment 9B completes the chapter sequence with design/modelling and cumulative assessments. P03 has 20 solved exercises and P04 has 40 assessment questions with full answers, four optional extension checks and an explicit diagnostic/revision route. Twelve SVGs distinguish metric plans, true sections, perspective models and an orthographic spherical projection. Optional vectors and a conditional Euler proof introduce onward study without becoming main-route prerequisites. There are 48 completed chapters, 48 matching solution files and 236 SVG diagrams. All 48 planned chapters are written and reviewed by installment; the final whole-book audit follows. Next: Complete the whole-book consistency audit, resolve stale planning references and commit the reviewed edition. Status: 24 November 2026.
