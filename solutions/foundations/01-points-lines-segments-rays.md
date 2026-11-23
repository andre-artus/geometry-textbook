# Solutions — F01: points, lines, segments and rays

[Return to the lesson](../../chapters/foundations/01-points-lines-segments-rays.md) · [Definitions](../../reference/definitions.md) · [Notation](../../reference/notation.md)

Try each question before reading its solution. A correct explanation can use different words from these answers.

## Exercises

1. **(a) Point. (b) Line. (c) Segment. (d) Ray.** A point marks a position. The other three are distinguished by their endpoints and whether they continue without end.

2. **(a) Zero. (b) Two. (c) One.** A line continues in both directions; a segment stops at both ends; a ray starts at one endpoint and continues in one direction.

3. **The segment $\overline{CD}$. A and B are not endpoints of the line.** The drawing has arrowheads in both directions, showing continuation beyond the displayed portion. A and B are labelled positions on the line.

4. Drawings may have different orientations. Check them against these requirements:

   - **(a)** A straight segment with labelled endpoints J and K, stopping at both dots, with no continuation arrowheads.
   - **(b)** A straight line through two labelled dots L and M, extending beyond both dots and carrying an arrowhead at each end of the displayed portion.
   - **(c)** A ray with its endpoint at N, continuing through P and beyond it, with an arrowhead only in that continuing direction. **N is the endpoint.**

   Compare your endpoint and arrowhead pattern with [Figure 1](../../diagrams/foundations/01-line-segment-ray.svg). The letters differ; the drawing rules are the same.

5. **(a) Same segment:** both names choose the part between A and B, including A and B. **(b) Same line:** two distinct points determine exactly one line; reversing their order does not select another one. **(c) Different rays:** the first starts at A and the second starts at B. Different endpoints make them different rays.

6. **$VU = 8\text{ cm}$.** In this statement $UV$ gives the segment's length. Reversing the names does not change the distance. A line continues without end, so this is not the finite total length of a line.

7. **$\overrightarrow{ST}$.** Your drawing should stop at S and continue through T with an arrowhead beyond T. T lies on the ray but is not its endpoint because the ray continues past it. S is the endpoint because the ray starts there.

8. **The object is still a segment.** Turning or slanting the drawing does not change the number of endpoints. A ray must start at one endpoint and continue without end in one direction; merely “pointing upwards” does not meet that description.

9. **F on the ray is a counterexample.** There is a dot at F, but the ray continues beyond it, so F is not an endpoint. A or B on the line is also a valid counterexample: each has a dot, but a line has no endpoints. One such example is enough to make the “every dot” claim false.

10. **Three segments: $\overline{XY}$, $\overline{XZ}$ and $\overline{YZ}$.** The first two are all the pairs containing X. The third is the only pair without X. These cover all cases. Reversed names such as $\overline{YX}$ would repeat an existing segment.

11. **Use 5 cm.** That is the given mathematical length. Screen size changes the representation, so its displayed length is not reliable numerical information for the problem.

12. **Six segments:** $\overline{AB}$, $\overline{AC}$, $\overline{AD}$, $\overline{BC}$, $\overline{BD}$ and $\overline{CD}$.

    To see that the list is complete, pair A with B, C and D: three pairs. Among pairs without A, pair B with C and D: two more. The only remaining pair uses C and D: one more. That gives $3 + 2 + 1 = 6$. We do not reverse a pair because that would name the same segment again.

    **The count remains six if some or all of the points lie on a single line.** The points are still distinct, so the six endpoint pairs still determine six distinct segments. Some segments can overlap or lie inside others; that does not give them the same pair of endpoints. The question counts segments identified by endpoint pairs, not lines or separate visible pieces of ink.

    **Generalisation:** there are $n$ choices for a first point and $n-1$ choices for a different second point. Multiplying gives $n(n-1)$ ordered choices. Each segment is counted twice, once in each direction, so dividing by 2 gives $n(n-1)/2$ segments. Here $n$ denotes the number of distinct points; adjacent factors mean multiplication. For four points, the formula gives $4\times3/2=6$, matching the list. This argument also explains why collinearity does not change the count.

<a id="exit-check"></a>
## Exit check

- **E1:** A line. It continues without end in both directions.
- **E2:** G. The first letter of a ray's name gives its endpoint; H is a point along the continuing direction.
- **E3:** No. They name the same segment, with endpoints G and H. The order of a segment's endpoint names does not change the object.
- **E4:** Three. Pair the first point with each of the other two, then pair the remaining two together. Reversing a pair would repeat a segment, so do not count the reversed names again.

If your answers are right but your reasons are hard to express, say the explanation aloud, then write one clear sentence. Explaining the answer is part of learning geometry.
