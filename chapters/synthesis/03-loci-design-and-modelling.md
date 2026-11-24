# P03 — Loci, design and modelling

[Previous: integrated proofs](02-integrated-proof-workshop.md) · [Home](../../README.md) · [Solutions](../../solutions/synthesis/03-loci-design-and-modelling.md)

**Place:** Part X. **Prerequisites:** [P02 integrated tools](02-integrated-proof-workshop.md), [S04 scale laws](../similarity/04-length-area-and-volume-scale.md), [T05 modelling and bounds](../trigonometry/05-bearings-heights-and-spatial-geometry.md), and [M04–M05 capacity/solids](../measurement/05-cylinders-pyramids-cones-and-spheres.md).  
**Goals:** turn a brief into constraints, find complete feasible sets, distinguish different geometric measures, and justify a design under an explicit objective.

**CAPS reference:** no single first-introduction grade is assigned to this combined modelling chapter; individual tools have separately sourced notes in the [reference](../../reference/caps-cross-reference.md).

## Diagnostic

1. Does a dimensionally correct formula guarantee the right model? 2. Can a maximum radius have several possible centres? 3. Is a ramp's horizontal footprint the same as its sloping surface?

**Answers:** no; yes; generally no. Treat each worked example as a small design brief: list constraints and objective before reading its solution.

<a id="model-cycle"></a>
## 1. State the model and the decision

> **Definitions — mathematical model, constraint and objective.** A mathematical model represents selected features of a situation by objects, variables and relationships. A constraint is a condition that every permitted candidate must satisfy. An objective specifies what is to be optimised or compared. A candidate is feasible if it meets all the constraints in that model.

Use a consistent sequence: **brief → assumptions and units → diagram/variables → equations and inequalities → candidates → constraint checks → evaluation**. A proof establishes what follows inside the model; validation checks whether the model's assumptions and predictions fit the situation. Neither replaces the other.

![A modelling cycle distinguishes setting constraints, solving the mathematics and validating assumptions.](../../diagrams/synthesis/03-model-cycle.svg)

*Figure 1. A rejected candidate or failed assumption can send the reasoning back to an earlier stage.*

An answer should identify both what it calculates and its limits. For example, internal tank dimensions calculate capacity, while a surrounding solid also needs wall and base dimensions. An objective such as maximum planted area differs from minimum cost subject to a required area.

<a id="garden-locus"></a>
## 2. A circular bed inside a rectangular border

A plot is 12 m by 9 m. A border of width 1 m must remain clear **inside** all four edges. The usable rectangle is therefore **10 m by 7 m**, not 11 m by 8 m. Its area is 70 m²; border area is **108 − 70 = 38 m²**.

Choose plot coordinates 0 ≤ x ≤ 12, 0 ≤ y ≤ 9. The usable region is **1 ≤ x ≤ 11**, **1 ≤ y ≤ 8**. A circular bed of radius r and centre (h, k) fits precisely when

$$r>0,\quad1+r\le h\le11-r,\quad1+r\le k\le8-r.$$

These are distances to four supporting sides; they guarantee the whole disk lies inside the rectangle. The vertical inequalities imply **2r ≤ 7**, so r ≤ 3.5 m. That upper bound is attained: take **r = 3.5**, **k = 4.5**, and **4.5 ≤ h ≤ 7.5**. Thus the maximum-radius bed is not uniquely placed. The interval of centres is its complete feasible locus for that radius.

The bed area is **12.25π ≈ 38.48 m²**, its edging length **7π m**, and the usable region outside it has area **70 − 12.25π ≈ 31.52 m²**. The border was removed before this calculation; do not subtract it twice.

![The usable rectangle inside the one-metre border contains a maximum-radius circle and a segment of possible centres.](../../diagrams/synthesis/03-garden-plan.svg)

*Figure 2. Coordinates and dimensions are in metres. At a stated 1:100 physical drawing scale the outer plot would be 12 cm by 9 cm; the SVG preview may be resized. Use the numerical dimensions, not screen measurement.*

<a id="ramp-model"></a>
## 3. A specified straight-ramp model

The brief supplies these geometric constraints: rise 0.75 m, horizontal run at least 12 times the rise, width 1.2 m, and two horizontal landings each 0.9 m long arranged in one straight row. Treat these as the brief's numerical requirements.

Minimum run is **12 × 0.75 = 9 m**. The ramp's sloping length is **√(9² + 0.75²) ≈ 9.03120 m**. The total horizontal footprint length is **9 + 0.9 + 0.9 = 10.8 m**, with footprint area **10.8 × 1.2 = 12.96 m²**. The paved surface, however, is

$$1.2\sqrt{9^2+0.75^2}+2(0.9)(1.2)\approx12.99744\text{ m}^2.$$

A level rectangle 11 m by 1.3 m accommodates the specified straight footprint. A 10.5 m long space does not accommodate that straight arrangement. This failure alone does not rule out a different layout with turns; such a layout needs a new brief and model.

![A true ramp profile separates the horizontal run from the sloping length and two level landings.](../../diagrams/synthesis/03-ramp-profile.svg)

*Figure 3. The footprint uses horizontal projection; surface area uses the sloping ramp length. Width is perpendicular to this true section. Schematic.*

<a id="tank-model"></a>
## 4. A tank: void, usable capacity and material

A vertical open cylindrical tank has **internal radius 0.6 m**, internal height **1.8 m**, and specified usable fill height **1.65 m**. Its external radius is **0.65 m**, base thickness **0.1 m**, and external height **1.9 m**.

Gross internal volume is **π(0.6)²(1.8) = 0.648π m³ ≈ 2035.75 L**. Usable capacity is **π(0.6)²(1.65) = 0.594π m³ ≈ 1866.11 L**. The difference is the specified unfilled space, not additional material.

The idealised material volume is **outer cylinder minus complete internal void**:

$$V_{\text{material}}=\pi(0.65)^2(1.9)-\pi(0.6)^2(1.8)=0.15475\pi\text{ m}^3\approx0.48616\text{ m}^3.$$

Subtracting only the usable water volume would mistakenly count the unfilled top space as material. The section below shows which heights start at the external base and which at the internal floor. The formula assumes uniform radii, a flat base and no fittings.

![A cylindrical tank section distinguishes outside dimensions, the internal void and the usable fill level.](../../diagrams/synthesis/03-tank-section.svg)

*Figure 4. This is an axial section, not a volume-to-scale picture. Rotating its rectangular walls around the vertical axis gives cylindrical shells, not rectangular prisms.*

<a id="survey-model"></a>
## 5. A survey with a reflected alternative

A baseline AB is 40 m long. Exact model angles at A and B toward a target C are 50° and 65°. Then C = 65°, so the sine rule gives **AC = 40 m** and **BC = 40 sin 50°/sin 65° ≈ 33.81 m**. With A(0, 0), B(40, 0), and C specified north of this eastward baseline,

$$C=(40\cos50^\circ,40\sin50^\circ)\approx(25.71,30.64).$$

Without the north-side condition the reflected point (25.71, −30.64), to the same rounding, also satisfies the two undirected angle magnitudes. The angle-ray existence foundation gives one point in each half-plane because the two positive base angles total less than 180°. A real survey would also need input error bounds before these coordinates could be called bounded measurements.

![Two base-angle rays locate a northern target and its reflected southern alternative.](../../diagrams/synthesis/03-survey-locus.svg)

*Figure 5. The side restriction selects one solution; two angle magnitudes alone do not. Equal coordinate scales; schematic.*

<a id="objective-comparison"></a>
## 6. Compare designs under a stated objective

Return to the usable 10 by 7 garden region. Use supplied fictional costs of **30 cost units per metre of edging** and **12 per square metre of planted area**. Compare two given candidates:

| Candidate | Area | Edging | Total cost |
| --- | --- | --- | --- |
| Radius-3.5 circle | 12.25π | 7π | 357π ≈ 1121.55 |
| 5 by 7 rectangle | 35 | 24 | 1140 |

Under a budget of 1130, the circle fits and the listed rectangle does not. The circle also has more area. This compares these candidates, not every possible shape.

If the objective changes to **minimum cost among circular beds with area at least 35 m²**, the answer changes. For r > 0, circular cost **C(r) = 60πr + 12πr²** strictly increases with r. Thus the cheapest feasible circle has **r = √(35/π) ≈ 3.33779 m**, area exactly 35 m², and cost **420 + 60√(35π) ≈ 1049.16**. It fits because this radius is below 3.5 m. Maximum area and minimum required-area cost are different optimisation questions.

![Two garden candidates have different areas and costs, and the cheapest required-area circle has a smaller radius than the maximum-area circle.](../../diagrams/synthesis/03-design-comparison.svg)

*Figure 6. The objective and constraint set determine what “best” means.*

## 7. Exercises

Use metres unless specified, and round reported numerical quantities to two decimals. [Full solutions](../../solutions/synthesis/03-loci-design-and-modelling.md) include complete feasible sets and explanations.

1. Distinguish a constraint, an objective and model validation in the garden example.
2. Find outer plot, usable and border areas in Section 2.
3. Give every possible centre of a maximum-radius circular bed in those plot coordinates.
4. Prove no larger circular bed fits, and show that the upper bound is attained.
5. Calculate area, edging and cost of the radius-3.5 circle under Section 6's prices.
6. Calculate those quantities for the 5 by 7 rectangle and decide whether it meets budget 1130.
7. Find the least-cost circular bed with area at least 35 m², checking the fit constraint.
8. At physical scale 1:100, give drawing dimensions of the outer plot, border width and maximum bed diameter.
9. Find the ramp's minimum run and sloping length in Section 3.
10. Calculate the ramp's horizontal footprint area and paved surface area; explain their difference.
11. Does that straight ramp model fit a space 10.5 m long? What does this prove, and what does it leave open?
12. A different ramp rises 0.6 m over horizontal run 8 m. Does it meet the supplied run ≥ 12 × rise constraint?
13. Calculate the tank's gross internal volume and usable capacity in litres.
14. Calculate its material volume. Which void must be subtracted?
15. Find the specified unfilled top volume in litres; explain why it is not wall material.
16. Reproduce the northern survey coordinates and BC length, keeping full precision until reporting.
17. How many survey positions meet the undirected base-angle data without a side restriction? Explain existence and completeness.
18. If every linear dimension of the tank and its usable fill specification doubles, what happens to capacity and material volume? Why must all dimensions scale for that statement?
19. Explain why sampling a few elevation angles is not a guaranteed survey-error analysis. What could supply a justified bound?
20. **Optional design challenge.** Among rectangular beds with area at least 35 m², find the least cost under Section 6's prices, and check it fits inside 10 by 7 and budget 1130. Use (x + y)² ≥ 4xy to prove the perimeter bound. Compare this optimised rectangle with the optimised circle; do not claim optimality over shapes not analysed.

## 8. Recap and exit check

State the objective and every constraint. Use loci to retain all placements, true sections to distinguish heights, and compatible units for area and volume. Solve the model, check feasibility and then validate assumptions. A result can be exact within its model without being an exact measurement of a physical object.

E1. What is the maximum garden-bed radius? E2. Is its centre unique? E3. What does outer tank volume minus full void calculate? E4. Does changing the objective necessarily preserve the preferred design?

[Exit answers](../../solutions/synthesis/03-loci-design-and-modelling.md#exit-check) · [Next: cumulative assessments and onward study](04-cumulative-assessments-and-onward-study.md)
