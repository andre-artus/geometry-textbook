# Solutions — F04: mathematical statements and reasoning

[Return to the chapter](../../chapters/foundations/04-mathematical-statements-and-reasoning.md) · [Theorem register](../../reference/theorems.md)

## Exercises

1. **(a) and (c) are claims:** each asserts something whose truth can be considered under the definitions. **(b) is an instruction**, not a true-or-false assertion. Both claims happen to be true under our inclusive definitions, but being true is not what makes a sentence a claim: false assertions are claims too.
2. **Some** asserts at least one example; **all** asserts that every triangle satisfies the condition. A single isosceles example establishes the existence claim. It does not establish the universal claim, which is false because scalene triangles exist. “Some” does not by itself exclude “all”.
3. **Hypothesis:** the quadrilateral is a rectangle and has four equal side lengths. **Conclusion:** it is a square. Both parts of the hypothesis are needed to apply the square definition directly.
4. **Converse:** every isosceles triangle is equilateral. **False:** a triangle with side lengths 5, 5 and 8 has at least two equal side lengths but does not have three equal side lengths. These lengths describe a possible triangle, as used with its angle data in F03. An equilateral triangle would not disprove the converse because it satisfies both conditions.
5. **(a) No:** the triangle fails the rectangle hypothesis, so it does not test the claim. **(b) No:** a square satisfies the hypothesis and conclusion. **(c) Yes:** the non-square rectangle satisfies the hypothesis but fails the equal-side condition for a square.
6. **Sufficient; necessary.** Square membership guarantees rectangle membership. Every square must be a rectangle, but rectangle membership alone does not guarantee a square. Both descriptions refer to the same implication, with different roles for its two conditions.
7. Let a figure be any rectangle. By the [rectangle definition](../../chapters/foundations/03-figures-and-classification.md#rectangle), it is a parallelogram. A [parallelogram](../../chapters/foundations/03-figures-and-classification.md#parallelogram) has both pairs of opposite sides parallel, so it has at least one such pair. By the [trapezium definition](../../chapters/foundations/03-figures-and-classification.md#trapezium), it is a trapezium. The “at least one” convention is essential to this conclusion.
8. Let a triangle be equilateral. It has three equal side lengths by definition, and therefore at least two equal side lengths. That is the isosceles condition. **No angle measurements are required**, and no claim about its angle measures was used.
9. **It is a kite:** the equalities are exactly $AB=AD$ and $BC=CD$, covering two pairs of adjacent sides. **It is not a rhombus:** 4 cm differs from 6 cm, so its four side lengths are not all equal. **We cannot establish parallelogram membership from these equalities using the definitions alone:** the parallelogram definition requires two pairs of opposite parallel sides, which have not been supplied. Do not add parallelism by looking at a sketch. Later theorems may settle additional properties, but are not needed here.
10. One example is the supplied rhombus with all four sides 4 cm and interior angles 60°, 120°, 60° and 120°. It is a polygon with equal sides, so it meets the hypothesis. Its angles are unequal, so it is not regular. Stating those angles avoids inferring an exact inequality from an unmarked picture. The unusual phrase “equilateral-sided” is being interpreted exactly as the question specifies; *regular* has the stronger definition.
11. **Forward:** if it is a square, the square definition states that it is a rectangle with four equal side lengths. **Reverse:** if it is a rectangle with four equal side lengths, it meets the square definition and is therefore a square. These two implications establish the “if and only if” statement.
12. The measurements can **suggest the conjecture that every triangle has interior-angle sum 180°**. They have not established that result exactly or for every possible triangle. Line thickness, protractor alignment and rounding are possible error sources. A general proof must use suitable foundations and earlier results; A03 will use a parallel line through a vertex. A finite selection of measured triangles is not a complete list of all triangles.
13. The inference **reverses an implication without justification**: it treats the converse as established. A 5 cm by 3 cm rectangle satisfies the premise that the figure is a rectangle and is consistent with every square being a rectangle, but it is not a square. Thus the premises do not force the conclusion.
14. **$PQ=TU$**, by transitivity of equality: quantities equal to the same quantity are equal to one another. These are **lengths**, using the unbarred notation from F01. The claim is not that three differently placed segments are the same geometric object.
15. **Forward:** let the quadrilateral be a square. It is a rectangle by definition and has four equal side lengths. As a rectangle, it is a parallelogram. A parallelogram with four equal side lengths is a rhombus. Thus it is both a rectangle and a rhombus.

    **Reverse:** let the quadrilateral be both a rectangle and a rhombus. Its rhombus membership supplies four equal side lengths. Together with its rectangle membership, that meets the definition of a square. Hence it is a square.

    Both directions use only the stated definitions, with no particular side length, orientation or special drawing. A diagram may help organise the argument, but it is not needed as a premise. The forward direction also appears as [Theorem T-F04-01](../../chapters/foundations/04-mathematical-statements-and-reasoning.md#theorem-t-f04-01--every-square-is-a-rhombus).

## Exit check

- **E1:** $Q\Rightarrow P$: if Q, then P.
- **E2:** P must hold and Q must fail, within the statement's allowed domain.
- **E3:** No. Q might be true or false; the information has not settled it.
- **E4:** A square is a rectangle by definition. A rectangle is a parallelogram by definition, so the square is a parallelogram.
