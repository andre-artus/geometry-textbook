# F04 — Mathematical statements and reasoning

[Previous: figures and classification](03-figures-and-classification.md) · [Home](../../README.md) · [Reasoning reference](../../reference/reasoning-and-proof.md) · [Solutions](../../solutions/foundations/04-mathematical-statements-and-reasoning.md)

**Place in the book:** Part I, language, objects and reasoning.  
**Prerequisites:** [objects and notation in F01](01-points-lines-segments-rays.md), [angle language in F02](02-angles-and-directions.md), and [inclusive classifications in F03](03-figures-and-classification.md).  
**You will learn to:** identify what a statement claims, distinguish definitions from results, use implications and counterexamples, and write a direct proof from stated premises.

This chapter develops reasoning as a strand of the textbook. It has no single CAPS introduction-grade label: different reasoning skills recur at different levels. Specific theorem and proof placements are recorded in the [CAPS reference](../../reference/caps-cross-reference.md).

## Diagnostic — choose your route

1. Does finding ten rectangles that are not squares prove that no rectangle is a square?
2. Does “every square is a rectangle” mean the same thing as “every rectangle is a square”?
3. What would disprove the claim “every quadrilateral is a rectangle”?

**Answers:** no—a square is a rectangle under our definitions; no—the implication has been reversed; one quadrilateral that is not a rectangle. If these distinctions are secure, focus on Sections 3–5, work through the proof in Section 6, and attempt Exercises 6–15.

## 1. Know what a statement is asking

A **[claim](../../reference/reasoning-and-proof.md#claims-and-their-conditions)** is a statement whose truth can be considered once the meaning and conditions are clear. A question or instruction, such as “Draw a triangle”, is not itself a true-or-false claim.

The words **every**, **some**, **at least** and **exactly** matter:

- “Every rectangle has four right angles” concerns **all** rectangles.
- “Some rectangles are squares” asserts that **at least one** rectangle is a square. In mathematics, *some* does not by itself mean “some but not all”.
- “An isosceles triangle has at least two equal sides” includes the case of three equal sides.
- “Exactly two sides are equal” excludes the all-three-equal case.

Always identify the **domain**: the collection of objects being discussed. In this part of the book, a statement about polygons uses our [simple, non-degenerate polygon convention](03-figures-and-classification.md#polygon), unless another domain is specified. An excluded crossed figure is not an allowed counterexample to a claim about these polygons.

<a id="definition"></a>
## 2. Definitions, foundations and results

> **Definition — mathematical definition.** A definition specifies the meaning of a term within a stated setting. It gives the conditions used to decide whether that term applies.

The [definition of a square](03-figures-and-classification.md#square) includes being a rectangle and having four equal side lengths. We use those conditions as part of the meaning of *square*. A statement that follows from those conditions still needs its reasoning explained; it does not become another definition automatically.

<a id="axiom"></a>
### Axiom or postulate

> **Definition — axiom or postulate.** An axiom is a starting statement accepted in the mathematical system being studied, rather than proved from earlier results within that presentation.

For example, [F01](01-points-lines-segments-rays.md#line) accepts that two distinct points determine exactly one straight line. That is a foundation, not an experimental conclusion from drawing several lines.

Points, lines and planes are **primitive objects**: the geometry starts with them and with accepted relationships among them. A description helps us picture a point; it is not a definition built from simpler geometric objects. Axioms state relationships and properties of the starting objects.

### Conjecture

> **Definition — conjecture.** A conjecture is a mathematical claim proposed as true but not yet established in the discussion.

### Theorem

> **Definition — theorem.** A theorem is a mathematical statement established by a proof from the accepted foundations and earlier results. Short supporting results are often called **lemmas**; a result following readily from another is often called a **corollary**.

The labels describe the role or status of a statement, not its apparent difficulty. A **[proof](../../reference/reasoning-and-proof.md#proofs)** explains why it holds for every case covered by its conditions. Measuring examples can suggest a conjecture; measurement alone does not give a general proof.

**Given information** has a different role: it states the facts available in a particular problem. “ABCD is a parallelogram” permits use of the parallelogram definition for that figure. It does not prove that every quadrilateral is a parallelogram.

<a id="implication"></a>
## 3. If, then, and the converse

> **Definition — implication.** A statement of the form “if P, then Q” asserts that whenever condition P holds in the stated domain, conclusion Q holds. Write $P\Rightarrow Q$ and read it as “P implies Q”.

P and Q here stand for statements, not points. The **hypothesis** or **antecedent** is P; the **conclusion** or **consequent** is Q.

For example:

> If a quadrilateral is a square, then it is a rectangle.

The domain is quadrilaterals. The hypothesis is “the figure is a square”; the conclusion is “the figure is a rectangle”. Our [square definition](03-figures-and-classification.md#square) justifies the implication directly.

### Converse

> **Definition — converse.** The converse of “if P, then Q” is “if Q, then P”. It reverses the hypothesis and conclusion.

The converse in this example says: “If a quadrilateral is a rectangle, then it is a square.” That statement is false. A rectangle with unequal adjacent side lengths, such as 5 cm and 3 cm, is a counterexample.

![Every square is a rectangle, but the reverse statement fails for a rectangle with side lengths 5 cm and 3 cm and four marked right angles.](../../diagrams/foundations/04-implication-counterexample.svg)

*Figure 1. The arrow records the valid implication. The supplied side lengths and right-angle marks describe a rectangle that fails the square condition. The illustration is schematic, not a measurement exercise.*

**A condition can be used only in the justified direction.** From “square implies rectangle” and “this figure is a square”, conclude that it is a rectangle. From “square implies rectangle” and “this figure is a rectangle”, you cannot conclude that it is a square.

### Worked example 1 — distinguish “false” from “not established”

**Question.** A figure is stated to be a rectangle, with no side lengths supplied. Is it a square?

**Solution.** The information does not decide. Some rectangles are squares, and some are not. We may conclude it has four right angles and the parallel pairs supplied by the rectangle definition. We may not conclude either that all sides are equal or that they are unequal.

**Check:** being unable to prove a statement from the data does not prove its negation.

<a id="necessary-sufficient"></a>
## 4. Necessary, sufficient, and “if and only if”

> **Definition — sufficient condition.** P is sufficient for Q when P guarantees Q: $P\Rightarrow Q$.

> **Definition — necessary condition.** Q is necessary for P when P cannot hold without Q: again, $P\Rightarrow Q$.

Thus being a **square** is sufficient for being a rectangle. Being a **rectangle** is necessary for being a square. “Necessary” does not mean “enough on its own”: a rectangle need not be a square.

### If and only if

> **Definition — if and only if.** “P if and only if Q”, written $P\Leftrightarrow Q$, asserts both $P\Rightarrow Q$ and $Q\Rightarrow P$. Each condition is necessary and sufficient for the other.

### Worked example 2 — verify both directions

**Claim.** A quadrilateral is a square if and only if it is a rectangle with four equal side lengths.

**First direction.** If it is a square, the definition supplies both rectangle membership and four equal side lengths.

**Reverse direction.** If it is a rectangle with four equal side lengths, it meets every condition in the square definition, so it is a square.

**Check:** both directions are needed for an “if and only if” statement. This example unpacks a definition; later equivalences may require substantial theorems.

<a id="counterexample-method"></a>
## 5. Counterexamples and the scope of evidence

A **[counterexample](../../reference/reasoning-and-proof.md#counterexamples)** to “every object satisfying P also satisfies Q” must satisfy **P and fail Q**. A case where P is false does not test the conditional claim.

For the converse “every rectangle is a square”, a scalene triangle is not a counterexample: it fails the rectangle hypothesis. A non-square rectangle is a counterexample because it meets the hypothesis and fails the conclusion.

### Worked example 3 — test a regularity claim

**Claim.** Every polygon with equal sides is regular.

**Counterexample.** Consider a rhombus whose four side lengths are 4 cm and whose supplied interior angles are 60°, 120°, 60° and 120°. It has equal sides, so it meets the hypothesis. It does not have equal angles, so it fails the [regular-polygon definition](03-figures-and-classification.md#5-regularity-requires-sides-and-angles). The universal claim is false.

**Check:** the example states the required angle information; it does not infer unequal angles merely from a sloping sketch.

Hundreds of successful tests do not establish an unrestricted “every” claim when unexamined cases remain. On the other hand, a [complete finite list](../../reference/reasoning-and-proof.md#proofs) can prove a finite claim if completeness and the absence of repeats are justified, as in F01's endpoint-pair argument.

<a id="direct-proof"></a>
## 6. Write a direct proof

A **direct proof** starts from the hypothesis and uses definitions, foundations and established results to reach the conclusion. The reason for each substantive step should be visible. Working backwards may help you plan, but the written argument must justify the conclusion from what is available.

<a id="square-is-rhombus"></a>
### Theorem T-F04-01 — every square is a rhombus

**Hypothesis:** ABCD is a square, with vertices in boundary order.  
**Conclusion:** ABCD is a rhombus.

| Statement | Reason |
| --- | --- |
| ABCD is a rectangle and has four equal side lengths. | [Definition of square](03-figures-and-classification.md#square). |
| ABCD is a parallelogram. | [Definition of rectangle](03-figures-and-classification.md#rectangle). |
| ABCD is a parallelogram with four equal side lengths, hence a rhombus. | [Definition of rhombus](03-figures-and-classification.md#rhombus). |

**The same proof as a paragraph:** let ABCD be any square. By definition, it is a rectangle with four equal side lengths. As a rectangle it is a parallelogram. A parallelogram with four equal side lengths is a rhombus, so ABCD is a rhombus.

The word **any** matters. No special orientation or chosen size was used, so the argument covers every square. Its dependencies are exactly the definitions linked above. It does not rely on unproved diagonal properties or on a visual impression. See the growing [theorem register](../../reference/theorems.md).

### Worked example 4 — repair an argument

**Proposed argument.** “ABCD looks like a square, so its four sides must be equal.”

**Problem.** Appearance is being used as an exact premise. The argument also does not state which facts were given.

**A valid version.** “ABCD is given to be a square. By the definition of a square, its four side lengths are equal.” If square membership was not given, it must first be established from sufficient information. Redrawing or measuring the figure would not silently supply that proof.

### Equality as a starting rule

Ordinary numerical equality obeys basic rules. In particular, quantities equal to the same quantity are equal to one another. If $AB=BC$ and $BC=CD$, then $AB=CD$. This is **transitivity of equality**. We accept the usual rules of arithmetic and equality when reasoning about lengths and angle measures; they are not new geometric theorems.

This does not permit equating unlike things: a segment is not a number, and a length is not an angle measure. Keep the object and the kind of measurement clear.

## 7. Exercises

Write reasons, not only verdicts. [Full solutions](../../solutions/foundations/04-mathematical-statements-and-reasoning.md) identify the hypothesis, needed definitions and any counterexample.

1. Which are mathematical claims: (a) “Every square is a rectangle”; (b) “Draw a square”; (c) “Some rectangles are squares”? Explain.
2. Explain the difference between “some triangles are isosceles” and “all triangles are isosceles”. What does *some* mean here?
3. Identify the hypothesis and conclusion: “If a quadrilateral is a rectangle with four equal side lengths, then it is a square.”
4. Write the converse of “every equilateral triangle is isosceles”. Is that converse true under our definitions? Supply an allowed example if it is false.
5. A statement says, “Every rectangle is a square.” Which could disprove it: (a) an equilateral triangle; (b) a square; (c) a 5 cm by 3 cm rectangle? Explain all three choices.
6. Fill the blanks and justify: being a square is a ___ condition for being a rectangle; being a rectangle is a ___ condition for being a square.
7. Prove that every rectangle is a trapezium under this book's definitions. Name the definitions you use.
8. Prove that every equilateral triangle is isosceles. Does this require measuring angles?
9. A quadrilateral has $AB=AD=4\text{ cm}$ and $BC=CD=6\text{ cm}$ in boundary order. Does it meet the kite definition? What fact rules out its being a rhombus? Do we have enough information to call it a parallelogram from the given equalities alone at this point?
10. Give a counterexample to “every equilateral-sided polygon is regular”, interpreting *equilateral-sided* as “all its side lengths are equal”. State the data that make your example an allowed counterexample.
11. Write and justify both directions: “A quadrilateral is a square if and only if it is a rectangle with four equal side lengths.”
12. An investigation measures 50 drawn triangles and obtains angle sums close to 180°. What can it suggest? What has it not proved? Name one source of measurement error. The later [triangle-sum proof in A03](../angles/03-triangle-angle-theorems.md#2-prove-the-triangle-angle-sum) establishes the general result.
13. A student argues, “All squares are rectangles. This figure is a rectangle. Therefore it is a square.” Identify the invalid inference and give a figure satisfying the premises but not the conclusion.
14. You are given $PQ=RS$ and $RS=TU$. What equality follows, and what accepted rule justifies it? Is the statement about segment objects or their lengths?
15. **Optional challenge.** Prove that a quadrilateral is a square if and only if it is both a rectangle and a rhombus, using the nested definitions in F03. Present both directions and explain why a single diagram is unnecessary.

## 8. Recap and exit check

Definitions fix meanings; axioms supply starting statements; theorems require proofs. An implication and its converse are different claims. A counterexample must meet the hypothesis and fail the conclusion. A direct proof makes the route from premises to conclusion explicit.

E1. How does the converse of $P\Rightarrow Q$ read?  
E2. What must a counterexample to $P\Rightarrow Q$ satisfy?  
E3. Does “not enough information to prove Q” mean that Q is false?  
E4. Give a two-sentence proof that a square is a parallelogram.

[Check the exit answers](../../solutions/foundations/04-mathematical-statements-and-reasoning.md#exit-check). Revisit Sections 3–5 for E1–E3 and Section 6 for E4.

[Next: length and perimeter](05-length-and-perimeter.md). The next chapter makes its measurement assumptions explicit and derives formulas from them. Use the [roadmap](../../CURRICULUM.md) for the remaining sequence, or revisit the [reasoning reference](../../reference/reasoning-and-proof.md).
