# A01 — Angles at a point and on a line

[Previous: area and square units](../foundations/06-area-and-square-units.md) · [Home](../../README.md) · [Theorems](../../reference/theorems.md) · [Solutions](../../solutions/angles/01-angles-at-a-point-and-on-a-line.md)

**Place in the book:** Part II, angle relationships and deduction.  
**Prerequisites:** [angle notation and turns](../foundations/02-angles-and-directions.md), [implication and direct proof](../foundations/04-mathematical-statements-and-reasoning.md). Section 2 supplies the equation refresher used here.  
**You will learn to:** identify adjacent and vertically opposite angles, justify angle-sum equations, solve for unknown measures, and distinguish a diagram's appearance from its stated conditions.

**CAPS reference:** relationships at perpendicular and intersecting lines are specified in Grade 8. See the [scoped CAPS entry](../../reference/caps-cross-reference.md#lines-angle-relationships-and-triangle-criteria); familiar turn vocabulary occurs earlier.

## Diagnostic — choose your route

1. Two adjacent angles form one straight turn. One measures 67°. Find the other.
2. Four non-overlapping sectors fill one complete turn. Three measure 80°, 95° and 110°. Find the fourth.
3. Must two angles next to one another add to 180°?

**Answers:** 113°; 75°; no—the outer arms must form a straight line for the linear-pair rule to apply. If these are secure, review the definitions and proofs, then attempt Exercises 7, 10, 12, 15 and 16.

<a id="angle-addition"></a>
## 1. The starting measurement rule

[F02](../foundations/02-angles-and-directions.md#3-degrees-and-types-of-angle) defines a half turn as 180° and a full turn as 360°. We also use its accepted **angle-addition rule**: consecutive turns with non-overlapping interiors add to the total turn they partition.

If a ray OC lies inside the intended non-reflex angle AOB, then

$$m\angle AOC+m\angle COB=m\angle AOB.$$

The condition “inside” matters. A ray outside that opening does not divide it into those two non-overlapping parts. Unless stated otherwise, the small sectors at line intersections here have positive measures less than 180°. A diagram's arcs or the stated order identify which sectors are intended.

### Adjacent angles

> **Definition — adjacent angles.** Two angles are adjacent when they share a vertex and one arm, and their interiors do not overlap. Their other two arms are called the **outer arms** of the pair.

### Linear pair

> **Definition — linear pair.** A linear pair consists of two adjacent angles whose outer arms are opposite rays: together they form one straight line.

![One adjacent pair has measures 35 and 40 degrees and does not form a straight turn; a linear pair has opposite outer arms and measures x and 67 degrees.](../../diagrams/angles/01-adjacent-and-linear.svg)

*Figure 1. In both panels, the angles share an arm and have disjoint interiors. Only the right panel has opposite outer arms OA and OB. Measures shown are supplied data; drawings are schematic.*

<a id="equation-refresher"></a>
## 2. A short equation refresher

In this chapter $x$ usually denotes a **numerical value in degrees**. If an angle is labelled $(2x+15)^\circ$, its measure is that many degrees. After writing the angle-sum relationship, we solve the numerical equation, then put the degree unit on the resulting measures.

An equation states that two expressions have the same value. Applying the same addition or subtraction to both sides preserves equality. Multiplying or dividing both sides by the same non-zero number also preserves equality.

For example, if $3x+20=140$, subtract 20 from both sides to get $3x=120$, then divide both sides by 3: $x=40$. Here $3x$ means $3\times x$. Finally check the original equation: $3(40)+20=140$.

A variable's value is not necessarily the requested angle measure. If the label was $(2x+15)^\circ$, an answer $x=40$ gives an angle of **95°**. Check both the equation and the geometric conditions: positive sector measures, an appropriate angle type, and the correct total turn.

<a id="straight-line-sum"></a>
## 3. Straight-line sums

### Theorem T-A01-01 — angles partitioning a straight turn sum to 180°

**Conditions:** the sectors lie on the same side of one line, have non-overlapping interiors, and together fill its half turn without gaps.

**Proof:** the outer arms are opposite rays, so the total turn measures 180° by the straight-angle definition. Angle addition makes the sum of the sector measures equal to that total. Therefore their sum is 180°.

In particular, a **[linear pair](#linear-pair)** is supplementary.

<a id="complementary-supplementary"></a>
### Complementary and supplementary angles

> **Definitions — complementary and supplementary.** Two angles are **complementary** if their measures sum to 90°. They are **supplementary** if their measures sum to 180°.

These words describe sums, not positions. Supplementary angles can be drawn at different vertices; they need not form a linear pair. Likewise, complementary angles need not be adjacent. When adjacent sectors partition a right angle, angle addition makes them complementary.

### Worked example 1 — state the condition that permits subtraction

**Question.** In the right panel of Figure 1, A, O and B lie on one line with O between A and B. The ray OC divides the upper half turn, and $m\angle COB=67^\circ$. Find $m\angle AOC$.

**Solution.** The two sectors form a linear pair, so their numerical readings satisfy $x+67=180$. Subtracting 67 gives $x=113$. Hence **$m\angle AOC=113^\circ$**.

**Check:** $113+67=180$. Simply saying “they are adjacent” would not justify 180°: the left panel's adjacent 35° and 40° sectors total only 75°.

### Worked example 2 — solve an angle equation

**Question.** A linear pair has measures $(2x+15)^\circ$ and $(x+30)^\circ$. Find both angles.

**Solution.** Apply the straight-line sum:

$$2x+15+x+30=180,\qquad 3x+45=180,\qquad x=45.$$

The measures are $(2\times45+15)^\circ=105^\circ$ and $(45+30)^\circ=75^\circ$.

**Check:** both are positive and smaller than 180°, and $105+75=180$. Reporting only $x=45$ would leave the requested angles unanswered.

<a id="around-point-sum"></a>
## 4. Angles around a point

### Theorem T-A01-02 — sectors filling one full turn sum to 360°

**Conditions:** consecutive sectors share a vertex, do not overlap in their interiors, and together fill exactly one full turn without gaps.

**Proof:** their combined turn is 360° by the full-turn definition. Angle addition makes their sum equal to 360°.

![Four consecutive sectors at O have measures 80, 95, 110 and x degrees, together filling one complete turn.](../../diagrams/angles/01-around-a-point.svg)

*Figure 2. In counterclockwise order the rays are OA, OB, OC and OD. The sectors AOB, BOC, COD and DOA fill one full turn. The supplied values, rather than screen measurements, determine the missing value.*

### Worked example 3 — complete the turn

**Question.** Find the fourth sector in Figure 2.

**Solution.** Its numerical value satisfies $80+95+110+x=360$. The known sectors total 285°, so $x=360-285=75$. Therefore **$m\angle DOA=75^\circ$**, taking the sector shown.

**Check:** $80+95+110+75=360$. None of the specified sectors overlaps another, and none has been omitted. The phrase “around a point” does not permit adding an arbitrary selection of overlapping angles and setting its sum to 360°.

<a id="vertically-opposite"></a>
## 5. Vertically opposite angles

> **Definition — vertically opposite angles.** When two distinct lines intersect, the non-adjacent angles whose arms are opposite ray pairs are vertically opposite angles. They share the intersection vertex but have no common arm.

“Vertically” here does not mean “upright on the page”. Rotating the whole diagram does not change which angles are vertically opposite.

![Two intersecting lines form four sectors in cyclic order a, b, c and d; opposite pairs are a and c, b and d.](../../diagrams/angles/01-intersecting-lines.svg)

*Figure 3. A, O, B are collinear with O between A and B; C, O, D are collinear with O between C and D. The four sector measures in cyclic order are a°, b°, c° and d°. Schematic; no numerical scale is supplied.*

<a id="vertical-angle-theorem"></a>
### Theorem T-A01-03 — vertically opposite angles have equal measures

**Proof using Figure 3:** sectors $a$ and $b$ form a linear pair, so $a+b=180$. Sectors $b$ and $c$ also form a linear pair, so $b+c=180$. Both sums equal 180; subtracting the common value $b$ gives **$a=c$**.

For the other pair, $a+b=180$ and $a+d=180$. Subtracting $a$ gives **$b=d$**. The argument uses only [straight-line sums](#3-straight-line-sums) and equality rules. It does not assume the equality it is trying to prove.

### Worked example 4 — find all angles at a crossing

**Question.** In Figure 3, suppose $a=124$. Find $b,c,d$ and give reasons.

**Solution.** The vertically opposite sector gives $c=124$. The adjacent linear pair gives $b=180-124=56$. Its opposite gives $d=56$.

**Answer:** the measures are **124°, 56°, 124°, 56°** in cyclic order.

**Check:** neighbouring pairs sum to 180°, opposite pairs agree, and the total is 360°. Do not set an opposite pair's sum to 180° merely because it shares a vertex.

<a id="perpendicular-crossing"></a>
### Corollary T-A01-04 — a perpendicular crossing has four right angles

**Proof:** perpendicular lines have one right angle by [definition](../foundations/02-angles-and-directions.md#perpendicular-lines). Each adjacent angle is $180^\circ-90^\circ=90^\circ$ by the linear-pair result; the opposite angle is 90° by the vertical-angle theorem. Thus all four are right angles.

Conversely, if one angle at the crossing is right, the lines are perpendicular directly by definition. This converse needs no measurement of the other three angles.

## 6. Explanations and errors to analyse

### Worked example 5 — use equal opposite measures, not a sum

**Question.** A vertically opposite pair has measures $(3x+10)^\circ$ and $(5x-30)^\circ$. Find $x$ and the four crossing angles.

**Solution.** The vertical-angle theorem gives $3x+10=5x-30$. Add 30 to both sides, then subtract $3x$: $40=2x$, so $x=20$. Each opposite angle is 70°. Each adjacent angle is $180^\circ-70^\circ=110^\circ$.

**Check:** substituting in the second expression gives $5(20)-30=70$. Adding the opposite expressions to 180° would use the wrong relationship.

Two equal angles are not automatically vertically opposite: two 40° angles at different vertices have equal measures without sharing a crossing. A theorem's converse needs a separate justification, as [F04](../foundations/04-mathematical-statements-and-reasoning.md#converse) explains.

### Worked example 6 — a short general argument

**Claim.** If two angles are each supplementary to the same third angle, they have equal measures.

**Proof.** Let their numerical readings be $u$ and $v$, with third reading $t$. The hypotheses give $u+t=180$ and $v+t=180$. Subtracting $t$ gives $u=v$.

**Scope:** the angles need not share a vertex. This is an argument about their measures, rather than an assertion about their positions.

### Angle bisector

> **Definition — angle bisector.** An angle bisector is a ray inside an angle that divides its measure into two equal parts. The optional challenge uses this definition; construction procedures and their justifications come later in C04–C05.

## 7. Exercises

Give a geometric reason before solving an equation. Use exact supplied measures. [Full solutions](../../solutions/angles/01-angles-at-a-point-and-on-a-line.md) explain the deductions.

1. Two adjacent angles have measures 35° and 40°. Find the combined turn. Must their outer arms be opposite rays? Explain.
2. Find the complement of 28° and the supplement of 128°. Must the corresponding pairs be adjacent?
3. A, O and B are collinear with O between A and B. Ray OC lies in one half-plane and divides its straight turn. If $m\angle AOC=42^\circ$, find $m\angle COB$.
4. Three consecutive non-overlapping sectors fill a straight turn. Their measures are 25°, 80° and $x^\circ$. Find $x$.
5. Four consecutive sectors fill one full turn. Their measures are 60°, 85°, 125° and $x^\circ$. Find $x$.
6. A linear pair has measures $(2x+10)^\circ$ and $(x+20)^\circ$. Find $x$ and both measures.
7. A right angle is divided into sectors of $(3x)^\circ$ and $(x+10)^\circ$. Find the measures. State why the sum is 90°, not 180°.
8. In Figure 3, let $b=73$. Find $a,c,d$ with reasons.
9. A vertically opposite pair has measures $(4x+8)^\circ$ and $(6x-22)^\circ$. Find $x$, then all four crossing angles.
10. Prove T-A01-03 in your own words, using two linear-pair equations. Explain why “they look equal” is not a proof.
11. Can a vertically opposite pair have measures 60° and 60°? If so, find its adjacent angles and explain why the opposite pair need not be supplementary.
12. Explain why “these angles are adjacent” is insufficient to set their sum to 180°. What additional condition makes that step valid?
13. One angle at an intersection is marked as a right angle. Determine the other three. What changes if it merely looks right but has no marking or stated exact measure?
14. A solution obtains $x=25$ for an angle labelled $(2x+15)^\circ$ and reports “the angle is 25°”. Correct the answer and explain the error.
15. Prove that two angles complementary to the same third angle have equal measures. Do they have to form a common diagram?
16. **Optional challenge.** A linear pair has positive measures $a^\circ$ and $b^\circ$, and an [angle bisector](#angle-bisector) is drawn inside each. Prove that the angle between those bisectors, within the original half-plane, is right. Your proof should not assume that the two original angles are equal.

## 8. Recap and exit check

Angle addition needs a genuine partition: no overlaps or gaps. A straight turn supplies 180°; a full turn supplies 360°. Vertically opposite equality is derived from straight-line sums. State the required geometric relationship before manipulating numbers.

E1. A linear pair contains a 39° angle. Find the other.  
E2. Three sectors of one complete turn total 278°. Find the remaining sector.  
E3. A crossing has one angle 107°. Give all four measures in cyclic order, beginning with it.  
E4. Does a pair of supplementary angles necessarily share a vertex?

[Check the exit answers](../../solutions/angles/01-angles-at-a-point-and-on-a-line.md#exit-check). Revisit Sections 3–5 for E1–E3 and the sum definitions in Section 3 for E4.

[Next: parallel lines and transversals](02-parallel-lines-and-transversals.md) · [Definitions index](../../reference/definitions.md)
