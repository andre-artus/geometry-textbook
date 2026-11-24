# P01 — Further proof methods

[Previous: spatial trigonometry](../trigonometry/05-bearings-heights-and-spatial-geometry.md) · [Home](../../README.md) · [Solutions](../../solutions/synthesis/01-further-proof-methods.md)

**Place:** Part X, synthesis and modelling. **Prerequisites:** [F04 statements and converses](../foundations/04-mathematical-statements-and-reasoning.md), [C05 existence and uniqueness](../congruence/05-why-constructions-work-and-loci.md), [S03 case-sensitive proofs](../similarity/03-midpoints-medians-and-right-triangles.md), and [O04 tangent converses](../circles/04-tangents.md).  
**Goals:** choose direct, contrapositive, contradiction or case arguments; negate statements correctly; audit foundations and distinguish construction existence from correctness and uniqueness.

**CAPS reference:** proof treatments are separately mapped in the [reference](../../reference/caps-cross-reference.md). No single grade is assigned to this methods workshop.

## Diagnostic

1. Does a converse follow automatically? 2. Does finding one constructed solution prove uniqueness? 3. Does one counterexample disprove a universal claim?

**Answers:** no; no; yes. If secure, concentrate on the worked arguments and produce your own proofs before reading the solutions.

<a id="quantifiers-negation"></a>
## 1. Negation and quantifiers

> **Definitions — universal and existential statements.** “For every” is universal; “there exists at least one” is existential. The symbols ∀ and ∃ abbreviate these phrases when the set of allowed objects is stated. To negate a universal statement, give an allowed object for which it fails. To negate existence, show there is no allowed object satisfying the condition.

The negation of “every rectangle is a square” is **“some rectangle is not a square”**, not “no rectangles are squares”. The negation of “there exists a circle through these four points” is “no circle passes through all four”. Negating “PA = PB” gives “PA ≠ PB”; negating x > 0 gives x ≤ 0, including the boundary.

Before manipulating a statement, identify its domain. “Every chord midpoint differs from the centre” is false because diameters are chords. Excluding diameters creates a different, true claim.

<a id="contrapositive"></a>
## 2. Direct proof and contrapositive

> **Definition — contrapositive.** The contrapositive of “if P, then Q” is “if not Q, then not P”. It is logically equivalent to the original implication. The converse is “if Q, then P” and needs separate justification.

Why equivalence? If P implies Q, an object with not Q cannot have P, or the original implication would give both Q and not Q. Conversely, if not Q implies not P, an object with P cannot have not Q, so it has Q. This uses ordinary two-valued mathematical logic. The symbol **¬** means “not”. The **inverse implication**, ¬P ⇒ ¬Q, negates both original parts; it is equivalent to the converse because it is that converse's contrapositive. This logical inverse differs from an inverse function or transformation.

![Original implication and contrapositive are paired, while converse and inverse form a different pair.](../../diagrams/synthesis/01-implications.svg)

*Figure 1. Letters P and Q name statements here, not geometric points.*

### Worked proof 1 — rule out a right angle

Let side c be opposite angle C in an existing triangle. Pythagoras says **C = 90° ⇒ a² + b² = c²**. Its contrapositive gives **a² + b² ≠ c² ⇒ C ≠ 90°**. Thus sides a = 4, b = 5, c = 6 cannot have a right angle at C, since 41 ≠ 36. This argument does not yet classify C as acute or obtuse; the cosine rule can do that afterwards.

The statement **a² + b² = c² ⇒ C = 90°** is the converse of Pythagoras, independently proved in M02. Both directions happen to hold, but logical reversal alone did not establish the converse.

<a id="contradiction"></a>
## 3. Proof by contradiction

> **Definition — proof by contradiction.** Assume the hypotheses and the negation of the desired conclusion. Derive incompatible statements using valid earlier facts. This rules out the added negation and establishes the conclusion. Identify the incompatible statements explicitly.

### Worked proof 2 — at most one obtuse angle

Suppose a non-degenerate triangle had two obtuse interior angles. Each exceeds 90°, so their sum exceeds 180°. Adding the third positive angle would make the triangle sum exceed 180°, contradicting A03's theorem that it equals 180°. Therefore a triangle has at most one obtuse interior angle.

![A sum bar shows two proposed obtuse angles already exceeding a triangle's total of one hundred eighty degrees.](../../diagrams/synthesis/01-angle-contradiction.svg)

*Figure 2. A contradiction in the angle data cannot be repaired by drawing a different-looking triangle.*

### Worked proof 3 — equal diagonals alone are insufficient

The claim “a quadrilateral with equal diagonals is a rectangle” is false. Use A(−3, 0), B(3, 0), C(2, 2), D(−2, 2) in boundary order. Distance gives **AC² = BD² = 29**. But AB is horizontal and BC has non-zero horizontal change −1, so the angle at B is not right. This allowed convex quadrilateral is a counterexample. The valid result in C03 requires the extra **parallelogram** hypothesis.

![An isosceles trapezium has equal diagonals without being a rectangle.](../../diagrams/synthesis/01-equal-diagonals.svg)

*Figure 3. Diagonal equality does not supply missing parallel pairs. Equal diagonals are marked; right angles are not. Equal coordinate scales; schematic.*

<a id="cases"></a>
## 4. Proof by cases must be exhaustive

> **Definition — proof by cases.** Divide the allowed inputs into cases that cover every possibility, then prove the desired conclusion in each. The cases may be disjoint for clarity; if they overlap, every input still needs a valid argument. A list of convenient examples is not a case partition.

For a line at centre distance d and circle radius r > 0, **d < r, d = r, d > r** exhaust the possibilities. The equation HX² = r² − d² gives two, one or zero intersections respectively. The proof handles X = H or centre = H directly; calling every such figure a non-degenerate right triangle would leave a gap.

For a coordinate proof that divides by u − b, split u = b from u ≠ b **before** dividing. Testing only u > b leaves all u < b inputs untreated. K05's midpoint proof explicitly preserves the vertical case.

<a id="existence-uniqueness-audit"></a>
## 5. Existence, correctness and uniqueness

An exact construction has three different questions: **Does the required object exist? Does this procedure produce an object with the required properties? Is that object the only allowed one?**

### Worked proof 4 — two distance conditions

Fix A and B with AB = 6 cm. Seek all P with PA = PB = 5 cm. The two radius-5 circles have centre distance 6, satisfying **0 < 6 < 10**, so E-CX1 supplies two intersections. Each intersection has the desired two distances by circle membership, proving correctness. E-CX1 also says there are exactly two intersections, proving completeness. Uniqueness is false unless one side of AB is specified. If the common radius were 3 cm, there would be one midpoint solution; if 2 cm, none.

![Two circle constraints give two, one or no solutions as their equal radius changes.](../../diagrams/synthesis/01-existence-cases.svg)

*Figure 4. A half-plane restriction can select one branch; a sketch alone cannot discard the other. Schematic.*

<a id="foundations-audit"></a>
## 6. Audit the foundations honestly

The [theorem register](../../reference/theorems.md) distinguishes definitions, proved results and accepted facts. An accepted foundation is not a failed proof: it is part of the stated model. But it must not be presented as proved by a later result whose proof already depends on it.

| Type | Examples from this book | Audit question |
| --- | --- | --- |
| Primitive objects and elementary placement | Points/lines; unique prescribed ray | What is described or accepted? |
| Euclidean parallel and movement facts | E-P1/E-P2 and E-R1 | Is the geometry Euclidean? |
| Congruence/construction foundations | SAS and E-CX1–3 | Does the proof concern existing triangles, or also existence? |
| Measurement/limit foundations | Area additivity, circle limits, Cavalieri | Which infinite or spatial step is assumed? |
| Derived results | SSS, circle angles, trigonometric rules | Are the cited hypotheses actually present? |

![A dependency map separates accepted movement and distance facts from a proved compound identity and its later rotation formula.](../../diagrams/synthesis/01-foundation-map.svg)

*Figure 5. T03's geometric rotation preserves a chord before the analytic rotation formula is derived. Reversing this dependency would create circularity.*

For a final proof, use complete statements, not only theorem names. Explain why a chord-side or positivity condition holds. A second independent method can check an answer, but repeated numerical agreement is still not a proof for an infinite family.

## 7. Exercises

[Full solutions](../../solutions/synthesis/01-further-proof-methods.md) state the reasoning, not just a method label.

1. Negate “every rectangle is a square” and give a counterexample.
2. Negate “there exists a point P with PA = PB = 2 when AB = 6”. Decide the original statement.
3. Negate x > 0 and x = y. Explain why boundary cases matter.
4. State the converse and contrapositive of “if a triangle is equilateral, it is isosceles”. Decide each under the inclusive definitions.
5. Write the contrapositive of Pythagoras for a side c opposite C, and use it on 4, 5, 6.
6. Explain why that contrapositive differs from Pythagoras's converse.
7. Prove a triangle cannot have two right interior angles by contradiction.
8. Prove a triangle cannot have two obtuse angles, stating where positivity is used.
9. Verify the equal-diagonal counterexample's diagonal squares and non-right angle.
10. Repair the false claim “equal diagonals imply rectangle” by adding a hypothesis already supported by C03.
11. Give an exhaustive case split for the real locus (x − 2)² + (y + 1)² = k as k varies.
12. A proof divides by x − 3. What case must it handle separately? Is checking x > 3 sufficient?
13. For AB = 6 and PA = PB = r > 0, classify the counts when r < 3, r = 3 and r > 3.
14. For radius 5, why do the two distance conditions with AB = 6 not have a unique unrestricted solution?
15. Distinguish construction existence, correctness and uniqueness for the circumcentre of a non-degenerate triangle.
16. Name one accepted congruence foundation and one congruence criterion proved from it in this book.
17. Why does using an arbitrary-angle rotation formula to prove the very identity from which it was derived create a dependency problem?
18. A learner verifies a claim for 100 triangles. Does that prove it for every non-degenerate triangle? Explain what a general argument must cover.
19. For the tangent–chord converse, list the known-circle, angle and side premises that cannot be replaced by appearance.
20. **Optional challenge — irrationality.** Prove √2 is irrational. Use a reduced positive fraction m/n if it were rational. First justify why an odd integer has an odd square; then show both m and n would have to be even, contradicting reduction.

## 8. Recap and exit check

Negation keeps the domain and boundary. Contrapositives are equivalent to their implications; converses need their own proofs. Contradiction must identify the incompatibility. Case arguments cover every allowed input. Construction counts and accepted foundations remain visible throughout a dependency audit.

E1. Negate “all P satisfy Q”. E2. Does a converse follow automatically? E3. What extra task remains after finding one valid construction? E4. Is an accepted foundation a proved theorem?

[Exit answers](../../solutions/synthesis/01-further-proof-methods.md#exit-check) · [Next: integrated proof workshop](02-integrated-proof-workshop.md)
