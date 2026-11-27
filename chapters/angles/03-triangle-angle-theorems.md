# A03 — Triangle angle theorems

[Previous: parallel lines and transversals](02-parallel-lines-and-transversals.md) · [Home](../../README.md) · [Theorems](../../reference/theorems.md) · [Solutions](../../solutions/angles/03-triangle-angle-theorems.md)

**Place in the book:** Part II, angle relationships and deduction.  
**Prerequisites:** [triangle and angle classifications](../foundations/03-figures-and-classification.md#3-classifying-triangles-in-two-ways), [straight-line sums](01-angles-at-a-point-and-on-a-line.md#3-straight-line-sums), and [A02's parallel foundations and angle rules](02-parallel-lines-and-transversals.md#2-state-the-euclidean-starting-rules).\
**You will learn to:** prove the triangle angle sum, derive an exterior-angle rule, solve connected angle problems and identify what an angle calculation does not establish.

**CAPS reference:** investigation of triangle interior-angle sums is specified in Grade 8, and the exterior-angle relationship in Grade 9. See the [source notes](../../reference/caps-cross-reference.md#triangle-and-polygon-angle-sums). The proof order here follows the book's prerequisites.

## Diagnostic — choose your route

1. A triangle has interior angles 47° and 68°. What is its third angle?
2. An exterior angle is formed by extending one side beyond a vertex. Is it equal to the adjacent interior angle, or supplementary to it?
3. If two triangles have two equal corresponding angle pairs, must their third angles agree?

**Answers:** 65°; supplementary; yes. If these are familiar, read the proof in Section 2 and the exterior-angle definition, then attempt Exercises 7, 8, 11, 13, 15 and 16.

<a id="triangle-conditions"></a>
## 1. State the setting before the theorem

All triangles here are **Euclidean, straight-sided and non-degenerate**. Their three vertices are distinct and not collinear, so each interior angle has a positive measure. A collapsed three-point arrangement on one straight line is not one of these triangles.

The [interior angle](../foundations/03-figures-and-classification.md#interior-angle) is measured inside the triangular region. Do not replace it with a reflex turn around the outside.

We use the **[Greek letters](../../reference/greek-letters.md#the-alphabet)** $\alpha$ (**alpha**), $\beta$ (**beta**), $\gamma$ (**gamma**) and $\delta$ (**delta**) for **angle measures**. Label a sector $\alpha$ and write, for example, $\alpha=60^\circ$: the symbol already denotes an angle quantity, so do not append another degree symbol to its name. Upper-case Latin letters name points. A Latin letter defined as a numerical parameter still appears in a degree expression such as $x^\circ$ or $(2x+10)^\circ$. Follow the [angle-label convention](../../reference/notation.md#angle-labels-and-degree-symbols). Greek labels are local to each figure unless a connection is stated.

<a id="triangle-angle-sum"></a>
## 2. Prove the triangle angle sum

### Theorem T-A03-01 — the interior angles of a triangle sum to 180°

**Statement:** for any triangle ABC in the stated setting,

$$m\angle BAC+m\angle ABC+m\angle ACB=180^\circ.$$

### Auxiliary line

An **auxiliary line** is an extra line added to help an argument. Its existence and any claimed properties need justification. The parallel through A below is our first such construction in a triangle proof.

![Through vertex A a line DE is drawn parallel to side BC. The two base angles are transferred to the straight turn at A using alternate interior angles.](../../diagrams/angles/03-triangle-angle-sum.svg)

*Figure 1. D, A, E are collinear with A between D and E. The constructed line DE is parallel to BC. B and C are on the same side of DE, and the sectors DAB, BAC, CAE partition that half turn. Greek labels denote angle measures; the diagram is schematic.*

**Proof, with the construction justified:**

| Step | Reason |
| --- | --- |
| Draw a line through A parallel to BC, and choose D and E on its opposite sides as shown. | A is not on BC; accepted [E-P1](02-parallel-lines-and-transversals.md#2-state-the-euclidean-starting-rules) supplies the parallel. |
| $m\angle DAB=m\angle ABC=\beta$. | AB cuts the parallel lines; these are alternate interior angles by [T-A02-01](02-parallel-lines-and-transversals.md#3-derive-alternate-angle-equality). |
| $m\angle CAE=m\angle ACB=\gamma$. | AC cuts the same parallel lines; again use alternate interior angles. |
| $m\angle BAC=\alpha$. | The label $\alpha$ names the interior-angle measure at A. |
| $\beta+\alpha+\gamma=180^\circ$. | DAB, BAC and CAE exactly partition a straight turn at A, so apply [T-A01-01](01-angles-at-a-point-and-on-a-line.md#3-straight-line-sums). |

The angles transferred to A are the original base angles, so this proves the stated sum. No special side lengths or angle values were chosen. The argument applies to acute, right and obtuse triangles alike.

**Dependency check:** the auxiliary parallel was justified before its angle rules were used. We did not assume the triangle angle sum while constructing the argument.

### Worked example 1 — a missing interior angle

**Question.** Two triangle angles are 47° and 68°. Find and classify the third.

**Solution.** The third measure is $(180-47-68)^\circ=65^\circ$, which is acute.

**Check:** $47+68+65=180$, and every angle is positive. The theorem, not the apparent shape of a drawing, supplies the exact total.

### Worked example 2 — algebra gives the angles, not just a parameter

**Question.** The interior angles are $(2x+10)^\circ$, $(3x+20)^\circ$ and $x^\circ$. Find all three.

**Solution.** Their sum gives $2x+10+3x+20+x=180$, so $6x+30=180$ and $x=25$. The angles are **60°, 95° and 25°**. The triangle is obtuse because one angle exceeds 90°.

**Check:** the readings are positive, each is smaller than 180°, and their sum is 180°. The parameter 25 is only one of the angle readings in this example.

<a id="triangle-exterior-angle"></a>
## 3. Define the exterior angle precisely

> **Definition — triangle exterior angle.** Extend one side of a triangle straight beyond a vertex. The non-reflex angle between that extension and the other side at the vertex is an exterior angle adjacent to that vertex's interior angle.

For triangle ABC with B, C, D collinear and C between B and D, the angle ACD is such an exterior angle at C. It forms a linear pair with interior angle ACB. The two interior angles at the other vertices, BAC and ABC, are its **remote interior angles**, also called **interior opposite angles**.

![Side BC is extended through C to D; exterior angle ACD is supplementary to interior angle ACB and has the sum of the remote angles at A and B.](../../diagrams/angles/03-triangle-exterior-angle.svg)

*Figure 2. B, C, D lie on one line in that order. The labelled exterior opening is the ordinary non-reflex angle ACD, not the reflex turn outside the triangle. Measures are symbolic; no physical measurement scale is supplied.*

<a id="exterior-angle-theorem"></a>
### Theorem T-A03-02 — a triangle exterior angle equals the sum of its remote interior angles

**Proof:** let the interior-angle measures be $\alpha,\beta,\gamma$, and the specified exterior-angle measure be $\delta$. The triangle sum gives $\alpha+\beta+\gamma=180^\circ$. The linear pair at C gives $\gamma+\delta=180^\circ$. Subtract $\gamma$ from these equal totals to obtain **$\delta=\alpha+\beta$**.

Thus the exterior angle is not the sum of all three interior angles, and it is not generally equal to just one of the remote angles.

### Worked example 3 — check by two routes

**Question.** The remote interior angles are 48° and 67°. Find the exterior angle and its adjacent interior angle.

**Solution.** The exterior angle is $(48+67)^\circ=115^\circ$. Its adjacent interior angle is $(180-115)^\circ=65^\circ$.

**Check:** directly using the triangle sum also gives $180-48-67=65$. The two routes agree because the exterior theorem was derived from the same triangle and straight-turn sums.

### Worked example 4 — an equation involving an exterior angle

**Question.** The exterior angle is $(4x+5)^\circ$; its remote interior angles are $(x+15)^\circ$ and $(2x+20)^\circ$. Find $x$ and the three interior angles.

**Solution.** Use $4x+5=x+15+2x+20$. Subtracting $3x+5$ gives $x=30$. The remote interiors are **45° and 80°**. The exterior is 125°, so the adjacent interior is **55°**.

**Check:** $45+80+55=180$ and $125+55=180$. Every interior reading is positive, as required by the triangle setting.

<a id="right-obtuse-consequences"></a>
## 4. Consequences of positivity

### Corollary T-A03-03 — right-triangle complements and the single non-acute angle limit

In a right triangle, the other two interior angles sum to $180^\circ-90^\circ=90^\circ$: they are complementary, and both are acute because both are positive.

More generally, a triangle can have **at most one** interior angle that is right or obtuse. Two angles each at least 90° would already use at least 180°, leaving no positive measure for the third. That violates the triangle conditions and T-A03-01.

This argument does not claim that every triangle has a non-acute angle. Acute triangles have three acute angles.

<a id="third-angle-theorem"></a>
### Corollary T-A03-04 — two equal corresponding angle pairs force equality of the third pair

**Proof:** if two triangles have corresponding first and second angle measures $\alpha$ and $\beta$, each third measure is $180^\circ-\alpha-\beta$. Hence the third measures are equal.

“Corresponding” here means the pairs have been explicitly matched; it is not an assertion of congruence. Equal angle data alone do not establish equal side lengths. Congruence criteria are studied in [C01](../congruence/01-congruence-and-correspondence.md)–[C02](../congruence/02-triangle-congruence-criteria.md), and similarity later in [S01](../similarity/01-similarity-and-enlargement.md#5-why-aa-is-sufficient-for-triangles).

### Worked example 5 — compare two triangles

**Question.** Two triangles each have interior angles 43° and 72°. Find their third angles. May we conclude that their side lengths are equal?

**Solution.** Both third angles measure $(180-43-72)^\circ=65^\circ$ by T-A03-04. No length data has been supplied, so no equality of side lengths follows from these calculations. The angle triples could be realised at different sizes.

<a id="connected-triangles"></a>
## 5. Link facts through an intersection

![Two triangles sit on opposite sides of an intersection O. A, O, D are collinear and B, O, C are collinear. Given angles are 52 at A, 64 at B and 71 at C.](../../diagrams/angles/03-connected-triangles.svg)

*Figure 3. The left triangle is AOB; the right is COD. The sectors AOB and COD at O are vertically opposite. Their measures are $\alpha$ and $\beta$; the angle at D has measure $\gamma$. Supplied angles are exact; the drawing is schematic.*

### Worked example 6 — give each transition a reason

**Question.** Find $\alpha,\beta,\gamma$ in Figure 3.

**Solution.** In triangle AOB, $\alpha=180^\circ-52^\circ-64^\circ=64^\circ$. The crossing gives $\beta=\alpha=64^\circ$ by [vertical-angle equality](01-angles-at-a-point-and-on-a-line.md#theorem-t-a01-03--vertically-opposite-angles-have-equal-measures). In triangle COD, $\gamma=180^\circ-71^\circ-64^\circ=45^\circ$.

**Answer:** **$\alpha=64^\circ$, $\beta=64^\circ$, $\gamma=45^\circ$**.

**Check:** each triangle's three interior readings sum to 180°. The bridge between triangles was a local crossing theorem; no parallelism, equal lengths or congruence was assumed.

## 6. What has not yet been proved

The [side definition of isosceles](../foundations/03-figures-and-classification.md#3-classifying-triangles-in-two-ways) says at least two side lengths are equal. It does not itself prove equal base angles. If $AB=AC$ and the angle at A is 40°, the triangle sum gives only that B and C total 140°; the additional step establishing their equality needs an isosceles angle theorem. The proof from congruence appears in [C02's supporting lemma](../congruence/02-triangle-congruence-criteria.md#3-a-supporting-lemma-needed-before-sss), with its converse and applications in [C03](../congruence/03-triangle-and-quadrilateral-proofs.md#2-isosceles-results-and-their-converses). Those results become available after that later work, not from the triangle sum alone.

Likewise, tearing or folding the corners of paper triangles can suggest the 180° result, but approximate physical fits do not replace the general proof in Section 2. The result is a theorem of the Euclidean setting used here, not a conclusion from testing a finite collection of paper shapes.

## 7. Exercises

Use the stated angle data as exact, and give a reason for each substantive step. [Full solutions](../../solutions/angles/03-triangle-angle-theorems.md) identify both calculations and their limits.

1. Two interior triangle angles are 38° and 79°. Find the third.
2. A right triangle has one acute angle of 31°. Find the other acute angle and name the sum relationship.
3. An obtuse triangle has angles 112° and 27°. Find the third and check the classification.
4. The angles of a triangle are $x^\circ$, $(2x)^\circ$ and $(3x)^\circ$. Find them and classify the triangle by angles.
5. The angles are $(x+10)^\circ$, $(2x+5)^\circ$ and $(3x-15)^\circ$. Find $x$ and all three measures.
6. A triangle exterior angle is 128°. One remote interior angle is 53°. Find the other remote angle and the adjacent interior angle.
7. An exterior angle is $(4x+5)^\circ$ and its remote interiors are $(x+15)^\circ$ and $(2x+20)^\circ$. Find $x$, the exterior and every interior angle.
8. Find $\alpha,\beta,\gamma$ in Figure 3, writing the triangle and crossing reasons separately.
9. Could a non-degenerate triangle have a 90° angle and a 95° angle? Explain using the positive third angle requirement.
10. A triangle has interior angles 40° and 50°. Prove that it is a right triangle without measuring a drawing.
11. A triangle is given with $AB=AC$ and angle A equal to 40°. What equation follows for angles B and C from the angle sum? Does the sum theorem alone prove that each is 70°? Explain the missing justification.
12. A different triangle has angle A equal to 40° but no side or other angle equality is given. Do the readings B = 60°, C = 80°, or B = 70°, C = 70°, each meet the supplied angle-sum data? What does this show about uniqueness from the given information?
13. Reproduce the triangle-sum proof. Name the foundation that permits the auxiliary line and the theorem that transfers each base angle to A.
14. A learner folds five paper triangles and finds their corners fit approximately along a straight edge. What does the investigation suggest? What additional kind of argument establishes the exact general result?
15. Two triangles have corresponding angles 44° and 81°. Find both third angles and prove their equality. Does this calculation alone prove equal side lengths?
16. **Optional challenge.** Prove that a triangle's non-reflex exterior angle is strictly greater than either remote interior angle. Which hypothesis ensures the inequality is strict? Could an exterior angle of 72° have a remote interior angle of 75°?

## 8. Recap and exit check

The triangle sum follows from a justified parallel and alternate-angle equality. The exterior rule follows by comparing the triangle sum with a linear pair. Positive interior angles limit the possible classifications. Equal angle information must not silently become equal-length information.

E1. Find the third angle when the other two are 60° and 70°.  
E2. An exterior angle is 143°. Find its adjacent interior angle.  
E3. A right triangle has another angle 45°. Find the remaining angle.  
E4. What follows about third angles when two corresponding pairs agree? Does the argument also establish matching side lengths?

[Check the exit answers](../../solutions/angles/03-triangle-angle-theorems.md#exit-check). Revisit Sections 2–4 as needed.

[Next: quadrilateral and polygon angles](04-quadrilateral-and-polygon-angles.md) · [Notation guide](../../reference/notation.md)
