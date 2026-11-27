# A02 — Parallel lines and transversals

[Previous: angles at a point and on a line](01-angles-at-a-point-and-on-a-line.md) · [Home](../../README.md) · [Theorems](../../reference/theorems.md) · [Solutions](../../solutions/angles/02-parallel-lines-and-transversals.md)

**Place in the book:** Part II, angle relationships and deduction.  
**Prerequisites:** [parallel and perpendicular definitions](../foundations/02-angles-and-directions.md#parallel-lines), [implications and converses](../foundations/04-mathematical-statements-and-reasoning.md#converse), [linear pairs and vertically opposite angles](01-angles-at-a-point-and-on-a-line.md).\
**You will learn to:** identify angle-pair positions, use an explicit Euclidean parallel-line foundation, derive further angle relationships, and prove parallelism using suitable angle data.

**CAPS reference:** angle relationships for parallel lines cut by a transversal are specified in Grade 8. See the [source note](../../reference/caps-cross-reference.md#lines-angle-relationships-and-triangle-criteria). Our selection of axioms and proof order is the textbook's own presentation.

## Diagnostic — choose your route

1. If two distinct lines are parallel, do they have to look horizontal?
2. Is “the lines are parallel” a hypothesis when using the equal-alternate-angle rule?
3. Does the equality of any two angles in a picture prove two lines parallel?

**Answers:** no; yes; no—the angles must occupy a position covered by a justified converse test. If these are familiar, check the numbering convention and accepted foundations, then attempt Exercises 6–16.

<a id="transversal"></a>
## 1. First identify positions, without assuming parallelism

> **Definition — transversal.** A transversal is a line intersecting two other lines at two distinct points.

Throughout this chapter the two lines $\ell$ and $k$ are distinct and coplanar: in one plane. The transversal $t$ meets $\ell$ at P and $k$ at Q, with P and Q distinct. It therefore coincides with neither line. These conditions remain in force in the exercises unless explicitly changed.

![A transversal meets two unmarked lines at P and Q. Angles 1 to 4 surround P clockwise from the upper-left sector; 5 to 8 similarly surround Q. Parallelism is not given.](../../diagrams/angles/02-transversal-positions.svg)

*Figure 1. At P the four sectors are 1, 2, 3, 4 in cyclic order; at Q they are 5, 6, 7, 8. The diagram supplies positions, not parallelism or angle equality. It is schematic and has no measurement scale.*

Write $m\angle1$ for “the measure of the sector labelled 1”. The numeral labels an angle, not a point or a one-degree measure. Pair names below describe **positions**, even when the lines are not parallel.

<a id="interior-exterior"></a>
### Interior and exterior angles

The **interior** angles are those facing the other intersection: at P they are on the side of $\ell$ containing Q, and at Q they are on the side of $k$ containing P. In Figure 1 they are **3, 4, 5, 6**. The other four, **1, 2, 7, 8**, are **exterior** angles. This description is more reliable than the vague instruction “look between the lines”, especially when the lines are not parallel.

<a id="corresponding"></a>
### Corresponding angles

> **Definition — corresponding angles.** Corresponding angles occupy matching positions at the two crossings. More precisely, they lie on the same side of the transversal and use transversal arms pointing in the same direction along it.

Choose a direction along $t$ and keep it fixed when moving from one crossing to the other. Then match the side of $t$ and that directed arm. This works even after rotating the entire diagram.

<a id="alternate"></a>
### Alternate angles

> **Definition — alternate angles.** Alternate interior angles are interior angles on opposite sides of the transversal at the two crossings. Alternate exterior angles are exterior angles on opposite sides of the transversal at the two crossings.

<a id="co-interior"></a>
### Co-interior angles

> **Definition — co-interior angles.** Co-interior angles are interior angles on the same side of the transversal at the two crossings. They are also called **same-side interior angles**.

| Pair type | Pairs in Figure 1 |
| --- | --- |
| Corresponding | 1 with 5; 2 with 6; 3 with 7; 4 with 8 |
| Alternate interior | 3 with 5; 4 with 6 |
| Alternate exterior | 1 with 7; 2 with 8 |
| Co-interior | 3 with 6; 4 with 5 |

At either one crossing, [A01](01-angles-at-a-point-and-on-a-line.md#theorem-t-a01-03--vertically-opposite-angles-have-equal-measures) already gives vertically opposite equality and neighbouring linear-pair sums. Those local results do **not** require $\ell$ and $k$ to be parallel.

### Worked example 1 — identify before calculating

**Question.** In Figure 1, classify 4 with 6, and 4 with 5. Can you immediately write an equality or a 180° sum?

**Solution.** Angles 4 and 6 are alternate interior; 4 and 5 are co-interior. Their positions determine their names. No parallel hypothesis or angle data has been supplied, so those names alone do not justify an equality or a supplementary sum.

**Check:** the definition of a pair type describes where the angles are; the next sections supply conditional results about their measures.

<a id="parallel-foundations"></a>
## 2. State the Euclidean starting rules

The [definition of parallel lines](../foundations/02-angles-and-directions.md#parallel-lines) says they do not meet in their plane. That definition alone is not an angle theorem. For the Euclidean geometry of this book, we accept these starting rules:

> **Accepted Euclidean foundation E-P1 — unique parallel.** Through a point not on a given line in a plane, there is exactly one line in that plane parallel to the given line.

> **Accepted Euclidean foundation E-P2 — corresponding-angle criterion.** For two distinct coplanar lines cut by a transversal at distinct points, choose any one pair of corresponding angles. The lines are parallel **if and only if that pair has equal measures**.

Both statements are accepted foundations in this presentation. We do not claim to have derived them from a sketch or from the non-intersection definition. E-P2 includes both a forward rule and a converse test. Its forward direction applies to any identified corresponding pair.

**Forward use:** known parallel lines give equal corresponding measures.  
**Reverse use:** a known exact equality of one corresponding pair proves the lines parallel.

In [A03's triangle-sum proof](03-triangle-angle-theorems.md#2-prove-the-triangle-angle-sum), E-P1 justifies drawing a parallel through a chosen vertex. E-P2 supplies the angle relationships needed for that proof through the alternate-angle theorem. The existence of a convenient line and the equality used after drawing it should each have a stated basis.

![Two lines carry matching parallel marks and a transversal creates sectors 1 to 8. Angle 2 is given as 68 degrees.](../../diagrams/angles/02-parallel-angle-values.svg)

*Figure 2. Here, unlike Figure 1, matching marks assert $\ell\parallel k$. The supplied datum is $m\angle2=68^\circ$. All other values must be deduced. Schematic; use the data rather than screen measurement.*

### Worked example 2 — propagate a given measure with reasons

**Question.** Find all the other measures in Figure 2.

| Deduction | Reason |
| --- | --- |
| $m\angle4=68^\circ$ | Vertically opposite to angle 2 at P. |
| $m\angle1=m\angle3=112^\circ$ | A linear pair with 68° gives 112°; the opposite pair agrees. |
| $m\angle6=68^\circ$, $m\angle8=68^\circ$ | Corresponding to 2 and 4, using E-P2 and the given parallelism. |
| $m\angle5=112^\circ$, $m\angle7=112^\circ$ | Corresponding to 1 and 3, using E-P2. |

**Check:** each crossing totals 360°, each local opposite pair agrees, and each corresponding pair agrees. The step that moves from P to Q has a parallel-line justification; the steps within one crossing use A01.

<a id="alternate-interior-theorem"></a>
## 3. Derive alternate-angle equality

### Theorem T-A02-01 — alternate interior angles are equal for parallel lines

**Hypothesis:** $\ell\parallel k$, in the configuration of Figure 1.  
**Conclusion:** $m\angle3=m\angle5$ and $m\angle4=m\angle6$.

**Proof:** angle 3 equals angle 1 by [vertical-angle equality](01-angles-at-a-point-and-on-a-line.md#theorem-t-a01-03--vertically-opposite-angles-have-equal-measures). Angle 1 equals angle 5 by E-P2. Hence angle 3 equals angle 5. Similarly, angle 4 equals angle 2 by vertical equality, and angle 2 equals angle 6 by E-P2, giving the other pair.

<a id="alternate-exterior-theorem"></a>
### Theorem T-A02-02 — alternate exterior angles are equal for parallel lines

**Conditions:** the same configuration and parallel hypothesis as in T-A02-01. The conclusion is equality of 1 with 7, and of 2 with 8.

**Proof:** angle 1 equals angle 3 by vertical equality, and angle 3 equals angle 7 by corresponding equality. Thus 1 and 7 have equal measures. Likewise, 2 equals 4 vertically, and 4 equals 8 correspondingly, giving equality of 2 and 8.

Each proof states the parallel hypothesis for the corresponding step. The letter-shaped “Z” sometimes used to spot alternate angles is a recognition aid, not a proof or a replacement for those conditions.

<a id="co-interior-theorem"></a>
## 4. Derive co-interior supplementary sums

### Theorem T-A02-03 — co-interior angles are supplementary for parallel lines

**Hypothesis:** $\ell\parallel k$.  
**Conclusion:** $m\angle3+m\angle6=180^\circ$ and $m\angle4+m\angle5=180^\circ$.

**Proof:** corresponding equality gives $m\angle3=m\angle7$. Angles 7 and 6 form a linear pair at Q, so their measures total 180°. Substitute angle 3's measure for angle 7's measure to get the first conclusion. For the other pair, angle 4 equals angle 8 correspondingly, and angles 8 and 5 form a linear pair at Q. The second conclusion follows.

### Worked example 3 — choose the equation from the pair type

**Question.** Parallel lines have co-interior angles 3 and 6 with measures $(3x+20)^\circ$ and $(x+40)^\circ$. Find them.

**Solution.** Co-interior angles are supplementary under the parallel hypothesis:

$$3x+20+x+40=180,\qquad4x=120,\qquad x=30.$$

Thus the measures are **110° and 70°**.

**Check:** $110+70=180$. Setting the two expressions equal would use the corresponding/alternate rule on the wrong pair type.

<a id="parallel-tests"></a>
## 5. Prove parallelism using converses

[F04](../foundations/04-mathematical-statements-and-reasoning.md#converse) explains why a theorem's converse needs its own justification. Here we can derive the alternate and co-interior converses from the accepted corresponding test and A01's local relationships.

### Theorem T-A02-04 — alternate and co-interior converse tests

Under the chapter's distinct-line, common-plane and transversal conditions, **any one** of the following exact facts proves $\ell\parallel k$:

| Supplied or established fact | Why it proves parallelism |
| --- | --- |
| An alternate interior pair is equal | If 3 equals 5, vertical equality gives 1 equals 3, hence 1 equals 5, a corresponding pair. Apply E-P2 in reverse. If 4 equals 6, use 2 equals 4 instead. |
| An alternate exterior pair is equal | If 1 equals 7, vertical equality gives 3 equals 1, hence 3 equals 7, a corresponding pair. If 2 equals 8, use 4 equals 2. Apply E-P2 in reverse. |
| A co-interior pair is supplementary | If 3 plus 6 totals 180°, compare with the local linear pair 5 plus 6 totalling 180°. Subtract angle 6's measure to get 3 equals 5; the alternate-interior converse just proved applies. For 4 plus 5, compare with 6 plus 5. |

The table supplies proofs of these tests. The corresponding-pair test itself is the reverse direction of **accepted E-P2**, not a theorem we have proved independently here.

![Three unmarked line pairs illustrate equal corresponding angles, equal alternate interior angles, and supplementary co-interior angles as tests for parallelism.](../../diagrams/angles/02-parallel-tests.svg)

*Figure 3. No parallel marks are supplied. Each panel instead supplies angle data that justify concluding parallelism. The highlighted sectors have the indicated pair positions. Schematic, with exact stated values.*

### Worked example 4 — make the converse step explicit

**Question.** In Figure 1, suppose angles 4 and 6 are each exactly 73°. Prove $\ell\parallel k$ without assuming it.

**Solution.** Angles 4 and 6 are alternate interior, and their equality permits T-A02-04. To show its reasoning directly: angle 2 equals angle 4 by vertical equality, so angle 2 is also 73°. Thus the corresponding pair 2 and 6 is equal. The reverse direction of E-P2 proves $\ell\parallel k$.

**Check:** no step used parallel-line equality before parallelism was established. The first equality was local vertical equality, valid without any relationship between $\ell$ and $k$.

### Worked example 5 — equality can be the wrong condition

**Question.** Co-interior angles are both 80°. Does that prove parallelism?

**Solution.** No. If the lines were parallel, their co-interior sum would be 180° by T-A02-03. Their actual sum is 160°, so the supplied exact data rule out parallelism. Equality is the correct criterion for corresponding or alternate pairs, not for co-interior pairs.

**Check:** equal co-interior angles can pass the supplementary test only when both are 90°.

<a id="common-perpendicular"></a>
### Corollary T-A02-05 — two distinct coplanar lines perpendicular to the same transversal are parallel

Assume the perpendicular crossings occur at distinct points. By [T-A01-04](01-angles-at-a-point-and-on-a-line.md#corollary-t-a01-04--a-perpendicular-crossing-has-four-right-angles), each crossing has four right angles. Choose a corresponding pair: both are 90°. E-P2 in reverse gives parallelism.

## 6. Exact conditions and measured evidence

### Worked example 6 — a measurement is not an exact premise

**Question.** A protractor reports a corresponding pair as 73° and 73°, each rounded to the nearest degree. Have the lines been proved exactly parallel?

**Solution.** No. The readings are evidence consistent with parallelism, but rounding and measurement errors can hide a difference in the true angles. E-P2's converse uses an exact equality, either given in the ideal geometry or established by an argument. [F05](../foundations/05-length-and-perimeter.md#exact-data-and-measured-data) explains this distinction between data and approximations.

The following sequence is useful in every calculation or proof:

1. Identify the pair by its rays and positions.
2. State what is known: parallelism, an exact measure, equality or a sum.
3. Choose the justified direction: a parallel-line theorem or its converse test.
4. Perform the arithmetic and check the resulting measures against the geometry.

## 7. Exercises

Use the numbering in Figure 1 throughout. All stated numerical angle data are exact unless described as measurements. [Full solutions](../../solutions/angles/02-parallel-lines-and-transversals.md) distinguish forward rules from converse tests.

1. List all (a) corresponding pairs, (b) alternate interior pairs, (c) alternate exterior pairs, (d) co-interior pairs. Does naming any of them assert parallelism?
2. Classify these pairs: (a) 1 and 3, (b) 2 and 3, (c) 3 and 5, (d) 4 and 5, (e) 2 and 8, (f) 2 and 6.
3. List the interior and exterior angles. Which definition lets you identify the interior sectors even when the two lines are not parallel?
4. Suppose $\ell\parallel k$ and $m\angle2=68^\circ$. Find all seven other measures, giving local or parallel-line reasons.
5. Suppose $\ell\parallel k$ and $m\angle5=119^\circ$. Find the measures of angles 2, 4 and 7.
6. Suppose $\ell\parallel k$. Corresponding angles 2 and 6 measure $(3x+8)^\circ$ and $(5x-32)^\circ$. Find $x$, those angles and the adjacent angle 3.
7. Suppose $\ell\parallel k$. Co-interior angles 3 and 6 measure $(2x+10)^\circ$ and $(x+20)^\circ$. Find $x$ and both measures.
8. No parallelism is given. Angles 4 and 6 each measure 73°. Prove $\ell\parallel k$ and identify the converse used.
9. No parallelism is given. Angle 3 measures 108° and angle 6 measures 72°. What can you conclude, and why?
10. Angle 4 measures 70° and angle 6 measures 75°. Can the lines be parallel? State the necessary relationship that fails.
11. A proposed argument says, “Angles 1 and 3 are equal, so $\ell\parallel k$.” Explain why the conclusion does not follow.
12. Co-interior angles 3 and 6 are equal, each measuring 60°. Does their equality suffice for parallelism? If a co-interior pair is equal, what common measure would make the parallel-line test work?
13. Prove that distinct coplanar lines perpendicular to the same transversal at distinct points are parallel. Name the A01 result used before the converse step.
14. Reprove the alternate-interior converse for the pair 3 and 5 by converting it into a corresponding equality. Do not assume the lines parallel while proving them parallel.
15. A whole diagram is rotated. Do corresponding pairs become alternate pairs just because their screen positions change? Explain how to identify the original pair without relying on the page's “top” direction.
16. **Optional challenge — avoid circular reasoning.** Angles 2 and 6 each measure $x^\circ$; angle 3 measures $(2x-15)^\circ$. No parallelism is given. Find $x$ and prove the lines parallel. Explain why starting with “angles 3 and 6 sum to 180° because the lines are parallel” assumes a conclusion that still needs justification.

## 8. Recap and exit check

Pair names describe positions; numerical conclusions need appropriate hypotheses. E-P1 and E-P2 are explicit Euclidean foundations here. Alternate equalities and co-interior sums follow from E-P2 and A01. Their converse tests can establish parallelism rather than merely use it.

E1. Which angle forms an alternate interior pair with angle 4?  
E2. If $\ell\parallel k$ and angle 4 measures 47°, find angle 5.  
E3. Without given parallelism, angles 3 and 6 measure 102° and 78°. Is that enough to prove the lines parallel?  
E4. Does equality of vertically opposite angles at P prove $\ell\parallel k$?

[Check the exit answers](../../solutions/angles/02-parallel-lines-and-transversals.md#exit-check). Revisit Section 1 for E1, Sections 4–5 for E2–E3 and the local/parallel distinction for E4.

[Next: triangle angle theorems](03-triangle-angle-theorems.md). The next chapter uses E-P1 to draw a parallel through a triangle vertex and the angle relationships proved here. See the [topic roadmap](../../CURRICULUM.md).
