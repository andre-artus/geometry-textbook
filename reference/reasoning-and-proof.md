# Reasoning and proof: the first steps

[Home](../README.md) · [Definitions](definitions.md) · [Sample lesson](../chapters/foundations/01-points-lines-segments-rays.md)

Geometry asks you to explain why an answer follows. This reference starts with the objects in F01. [F04: mathematical statements and reasoning](../chapters/foundations/04-mathematical-statements-and-reasoning.md) develops definitions, axioms, implications, converses and direct proof. Further proof methods will be added later.

<a id="claim"></a>
## Claims and their conditions

> **Definition — claim.** A claim is a statement that can be judged true or false once its meaning and conditions are clear.

“A segment has two endpoints” is a claim that follows directly from our [definition of a segment](../chapters/foundations/01-points-lines-segments-rays.md#segment). “This picture is attractive” is a personal judgement rather than the kind of mathematical claim we will prove here.

Read conditions carefully. “For every pair of distinct points” excludes choosing the same point twice. “There is at least one” asks for an example, whereas “every” asks about all the allowed cases.

## What can support a claim?

- **A definition** tells us how a word is being used. A segment has two endpoints because that is part of its definition.
- **Given information** supplies facts for a particular problem. If a question states that AB is 4 cm, use that value even when the displayed picture is smaller.
- **An accepted foundation** is a starting rule for the geometry. In the sample we accept that two distinct points determine exactly one straight line.
- **An established result** is a statement already justified using the foundations and earlier results. We will link to such results as they are proved.

Looking at a picture can help you find an idea. Its appearance alone cannot establish an unmarked equality or an exact angle. A drawing on paper is a representation of the mathematical objects, not the objects themselves.

<a id="counterexample"></a>
## Counterexamples

> **Definition — counterexample.** A counterexample is an allowed case in which a claim about every allowed case fails.

Consider: “Every straight geometric object has two endpoints.” A [ray](../chapters/foundations/01-points-lines-segments-rays.md#ray) has one endpoint, so a ray is a counterexample. The original claim is false. A segment that does have two endpoints cannot rescue the universal claim.

One counterexample disproves an “every” claim. Many successful examples do not by themselves prove such a claim if unexamined cases remain.

<a id="proof"></a>
## Proofs

> **Definition — proof.** A proof is a logical argument that establishes a claim for all cases covered by its stated conditions, using definitions, given information, accepted foundations and results already established.

A proof may be a short paragraph, a carefully explained diagram or a sequence of statements with reasons. Its job is to make the reasoning checkable.

### A first proof by listing all possibilities

**Claim.** Exactly three different segments have both endpoints chosen from three distinct points A, B and C, with no segment using the same point twice.

**Argument.** The pairs containing A are A with B and A with C. The only pair not containing A is B with C. This lists every possible pair once. Each pair determines a segment, so the segments are $\overline{AB}$, $\overline{AC}$ and $\overline{BC}$: exactly three. Reversing a pair does not give a new segment.

This argument uses the accepted fact that two distinct points determine a unique line, and the definition of a segment as the part between the endpoints. The count still works if the three points lie on one line: the segments may overlap, but their endpoint pairs are different.

### Why examples can be enough in this particular argument

The argument does more than show three examples. It explains why no other allowed endpoint pair exists. A complete finite list can prove a finite claim. A list that omits possible cases cannot.

## A habit to practise

Before accepting your answer, ask:

1. What am I trying to establish?
2. What information and definitions may I use?
3. Why does each step follow?
4. Have I covered every case the question allows?
5. Am I using the picture to understand the question, or treating its appearance as an unstated fact?

## Continue with the reasoning chapter

- [Definitions, axioms, conjectures and theorems](../chapters/foundations/04-mathematical-statements-and-reasoning.md#definition): distinguish a starting rule from a result that needs proof.
- [Implication and converse](../chapters/foundations/04-mathematical-statements-and-reasoning.md#implication): identify the justified direction of an argument.
- [Necessary and sufficient conditions](../chapters/foundations/04-mathematical-statements-and-reasoning.md#necessary-sufficient): distinguish a requirement from a guarantee.
- [Direct proof](../chapters/foundations/04-mathematical-statements-and-reasoning.md#direct-proof): follow a complete argument that every square is a rhombus.
- [Theorem register](theorems.md): locate statements, proofs and their dependencies as the book grows.

## Reasoning about measurement

[F05's perimeter derivation](../chapters/foundations/05-length-and-perimeter.md#rectangle-perimeter) states the geometric fact it accepts before doing the arithmetic. [F06's area proof](../chapters/foundations/06-area-and-square-units.md#rectangle-area-proof) explains exactly which lengths its finite grid covers, and identifies the accepted extension beyond that argument. A clear derivation distinguishes its starting model from what the argument establishes.

The [whole-number rectangle investigation](../solutions/foundations/06-area-and-square-units.md) gives another example of a complete finite list. Its maximum-area conclusion is proved for the stated whole-number domain; the finite list alone does not establish a claim about every possible real side length.

## Forward rules and converse tests

[A01](../chapters/angles/01-angles-at-a-point-and-on-a-line.md#vertical-angle-theorem) derives vertical-angle equality from two straight-line sums. [A02](../chapters/angles/02-parallel-lines-and-transversals.md#parallel-tests) distinguishes using parallelism to deduce angle relationships from using suitable angle data to establish parallelism. Its converse proofs begin with local crossing facts and the explicitly accepted corresponding-angle criterion; they do not assume the parallelism being established.

## Auxiliary constructions and the scope of a proof

[A03's triangle-sum proof](../chapters/angles/03-triangle-angle-theorems.md#triangle-angle-sum) adds a parallel through a vertex, justifies its existence with E-P1, and then uses the established angle rules. An added line must have a reason to exist and a reason for any claimed property.

[A04](../chapters/angles/04-quadrilateral-and-polygon-angles.md#triangulation-existence) separates a direct convex fan proof from the general concave extension. It accepts triangulation existence as a supporting geometric fact while proving the count and angle-sum consequence. Knowing the count for a partition is a different task from proving that such a partition always exists.

## Congruence, proof order and circularity

[C01](../chapters/congruence/01-congruence-and-correspondence.md#corresponding-parts) introduces a crucial order: establish congruence under a specified correspondence, then infer equality of corresponding parts. Using the desired equality as an unsupported premise in the congruence argument would be circular.

[C02](../chapters/congruence/02-triangle-congruence-criteria.md#sas-foundation) explicitly accepts SAS and proves an isosceles supporting lemma from it **before** using that lemma to prove SSS. ASA uses the stated placement facts; AAS follows from the third-angle theorem; RHS uses the lemma and AAS. The SSS argument also separates inside, outside and endpoint cases, so a degenerate auxiliary triangle is never used as an ordinary triangle.

[C03](../chapters/congruence/03-triangle-and-quadrilateral-proofs.md#parallelogram-properties) now supplies the rectangle opposite-side proof deferred in F05, using parallel lines and ASA rather than assuming that side equality. It also proves the common alternative rectangle and rhombus descriptions, including why a simple four-equal-sided quadrilateral is a parallelogram.

## Properties, tests and counterexamples

A property follows from family membership. A test gives sufficient conditions for that membership. Each converse needs proof and retains all its stated hypotheses. For example, [equal diagonals characterise rectangles **within parallelograms**](../chapters/congruence/03-triangle-and-quadrilateral-proofs.md#rectangle-diagonals). The [kite counterexample](../chapters/congruence/03-triangle-and-quadrilateral-proofs.md#kite-diagonals) has equal, perpendicular diagonals yet fails to be a square because one diagonal is not bisected.

Likewise [C02's SSA example](../chapters/congruence/02-triangle-congruence-criteria.md#insufficient-data) disproves general SSA sufficiency with exact angle data. One valid counterexample defeats a universal claim; it does not say every SSA data set has two solutions. Further proof methods remain planned; the same habit continues throughout: identify what is known, check every hypothesis and explain each implication.
