# M03 — Measuring circles

[Previous: Pythagoras and its converse](02-pythagoras-and-its-converse.md) · [Home](../../README.md) · [Solutions](../../solutions/measurement/03-measuring-circles.md)

**Place in the book:** Part IV, measurement in the plane and in space.  
**Prerequisites:** [circle and disk vocabulary](../foundations/03-figures-and-classification.md#parts-of-a-circle), [M01's triangle and composite areas](01-area-by-rearrangement.md), and [exact roots and approximations](02-pythagoras-and-its-converse.md#1-refresher-squares-roots-and-exact-lengths). A fractions-and-ratios refresher is supplied here.\
**You will learn to:** interpret π, calculate circumference and disk area, use degree fractions for arcs and sectors, and distinguish curved length from the complete boundary of a region.

**CAPS reference:** the Grade 8 clarification identifies circumference and area of circles as new relative to Grade 7. See the [source notes](../../reference/caps-cross-reference.md#plane-formulas-pythagoras-and-circles). No single grade is assigned here to the additional sector, annulus and limiting arguments.

## Diagnostic — choose your route

1. If a circle has diameter 10 cm, what is its radius?
2. Is 120° one-half or one-third of a full turn?
3. Does the boundary of a half-disk contain only a curved arc?

**Answers:** 5 cm; one-third; no, it also contains a diameter segment. If these are familiar, review the accepted circle-measurement facts and polygon derivation, then attempt Exercises 8–18.

<a id="fractions-ratios"></a>
## 1. Refresher: ratios and a fraction of a whole

> **Definition — ratio.** A ratio compares quantities by division. For positive lengths C/d, first use the same length unit; the units cancel and the quotient is a number.

Multiplying the numerator and denominator of a fraction by the same positive number leaves its value unchanged: 1/3 = 2/6 = 120/360. To find a fraction of a quantity, multiply by that fraction. One-third of 18 cm is 18/3 = 6 cm; three-quarters of 20 cm² is 3 × 20 / 4 = 15 cm².

For an angle whose **numerical degree reading** is θ, its fraction of a full turn is **θ/360**. The letter θ is Greek **theta**. Thus θ = 120 gives 120/360 = 1/3; θ = 45 gives 1/8. We use degree readings throughout this chapter, not radians.

<a id="pi-circumference"></a>
## 2. Circumference and π

Recall that a **[circle](../foundations/03-figures-and-classification.md#6-circles-and-their-parts)** is the positive-radius boundary, a **disk** includes its interior, and **circumference** is the boundary's length. Write r for the radius length, d = 2r for the diameter length, and C for circumference. Here C is a measurement variable, not a point label.

> **Accepted circle-measurement fact E-MC1.** In Euclidean geometry the circumference-to-diameter ratio is the same positive number for every circle. We denote that number by π, pronounced “pie”. The existence and universality of this curved-length ratio are accepted here, not proved by measuring a few circles. Similarity later gives further context for the common ratio.

### Theorem T-M03-01 — C = πd = 2πr

By the definition π = C/d, multiply by positive d to get C = πd. Substitute d = 2r to obtain **C = 2πr**. This is a direct consequence of the stated measurement fact and the radius–diameter relationship.

![A circle's diameter consists of two radii, and its circumference is the complete curved boundary length.](../../diagrams/measurement/03-circle-measures.svg)

*Figure 1. The radius r and diameter d are straight lengths. Circumference C follows the curved boundary. Neither r nor d is an area measurement. Schematic.*

Use **π ≈ 3.14159265** for numerical work, or a calculator's π key. Neither 3.14 nor 22/7 is exactly π. Leave π in an exact answer and round only the final numerical result. If a task supplies a particular approximation, report the result as approximate and name that choice.

### Worked example 1 — exact and rounded circumference

For r = 7 cm, **C = 14π cm ≈ 43.98 cm** to two decimal places. Using 22/7 would give 44 cm as an approximation; it would not turn the exact answer 14π into an exact integer.

<a id="disk-area"></a>
## 3. Disk area: a polygon explanation with explicit limiting facts

> **Definition — apothem of a regular polygon.** Its apothem is the perpendicular distance from the centre to a side. In the regular polygons considered here, the centre-to-side perpendiculars have the same positive length.

Join a regular polygon's centre to its vertices. The congruent central triangles have equal heights a, its apothem. If P is the polygon's perimeter, M01's triangle formula gives total polygon area **Pa/2**: add one-half × side × a over all its sides.

Now start with a square inscribed in a circle and repeatedly bisect the central angles to obtain regular polygons with 8, 16, 32, … sides. The required points are supplied by C04's angle-bisector construction and equal central rotations; congruent central triangles give equal chords and equal apothems.

![Regular polygons with 8 and 16 sides are inscribed in circles, showing a closer curved-boundary approximation as side count increases.](../../diagrams/measurement/03-polygon-approximation.svg)

*Figure 2. Each finite polygon has straight sides and leaves small regions between itself and the circle. A finer polygon approximates the boundary more closely, but no finite polygon shown is exactly the disk.*

> **Accepted limiting facts E-MC2.** For this sequence, polygon perimeters approach circumference C, apothems approach radius r, and polygon areas approach disk area. We also accept passing to the limit in Pa/2. A formal proof of these convergence facts belongs to a later treatment of limits; it is not supplied by the finite pictures.

### Theorem T-M03-02 — disk area is πr², using E-MC2

The polygon identity Pa/2 therefore approaches **Cr/2** for the disk. Substitute C = 2πr:

$$A_{\text{disk}}=\frac12 Cr=\frac12(2\pi r)r=\pi r^2.$$

This explains the formula using earlier triangle area plus explicitly accepted limiting facts. Rearranging finitely many curved sectors into a shape that looks rectangular would not, by itself, prove an exact rectangle identity.

### Worked example 2 — radius from a diameter or from area

For diameter **10 cm**, r = 5 cm, so **A = 25π cm² ≈ 78.54 cm²**. Substituting 10 as the radius would give four times the correct area.

Conversely, if A = 64π cm², then r² = 64 cm² and the positive radius is **8 cm**. Its diameter is 16 cm. The square root acts on the numerical area factor after using compatible units.

<a id="central-angle-sector"></a>
## 4. Arcs and sectors

> **Definitions — central angle and sector.** A central angle has its vertex at the circle's centre and arms along two radii. A sector is the region bounded by those radii and a specified connecting arc, including its boundary. Specify the intended arc: the same endpoint pair can bound a smaller or larger sector.

Our sector formulas use the intended central-angle degree reading θ, with **0 < θ < 360** for an ordinary sector. A reflex reading selects the larger sector. A full turn gives the whole disk as a separate boundary case.

> **Accepted arc-measurement facts E-MC3.** Consecutive non-overlapping arcs have additive lengths, and rotations preserve those lengths. We accept continuous extension of the angle-fraction formulas from whole/fractional-degree partitions to arbitrary real angle readings. Area additivity and rotation invariance already come from F06.

### Theorem T-M03-03 — arc length and sector area follow the same turn fraction

For an equal partition into n central angles, rotation makes the n arcs equal in length and the n sectors equal in area. A selection of k consecutive pieces therefore has k/n of the full circumference and disk area. This proves the formulas for rational fractions of a turn; E-MC3 supplies the stated extension.

Writing **L** for the intended arc length,

$$L=\frac{\theta}{360}\,2\pi r,\qquad A_{\text{sector}}=\frac{\theta}{360}\,\pi r^2.$$

The complete boundary of an ordinary sector includes **two radii**, so

$$P_{\text{sector}}=L+2r\qquad(0<\theta<360).$$

The full disk at θ = 360 has boundary C alone; the radii are no longer boundary edges. The arc and area fraction formulas extend to full/zero turns, but the ordinary-sector perimeter expression must not be carried over unchanged to those cases.

### Worked example 3 — keep arc, area and perimeter separate

For r = 6 cm and θ = 120, the turn fraction is **1/3**. Thus:

- Arc length **L = (1/3) × 12π = 4π cm**.
- Sector area **A = (1/3) × 36π = 12π cm²**.
- Sector perimeter **P = 4π + 12 cm**.

![A sector with radius 6 and central angle 120 degrees has arc length 4 pi, area 12 pi and perimeter 12 plus 4 pi in the appropriate units.](../../diagrams/measurement/03-sector-arc.svg)

*Figure 3. The highlighted arc is only one part of the sector boundary. The straight radius segments each contribute 6 cm to perimeter, while area uses square centimetres. Schematic.*

<a id="curved-composites"></a>
## 5. Half-disks, rings and composite boundaries

A **semicircular arc** is half the circle boundary and has length πr. A **half-disk** has area πr²/2 and total boundary length **πr + 2r**, because its diameter is exposed. Be explicit when everyday language uses “semicircle” for either the arc or the filled region.

> **Definitions — concentric circles; annulus.** Concentric circles have the same centre. An annulus is the ring region between two such circles of radii R > r > 0, including its inner and outer boundaries.

By area subtraction, **A = π(R² − r²)**. Its total boundary length is **2πR + 2πr**. The outer perimeter alone is 2πR; do not add or subtract the wrong boundaries for the question being asked.

### Worked example 4 — a rectangle with a half-disk attached

A 12 cm by 6 cm rectangle has a half-disk attached along a full 6 cm side. The half-disk radius is **3 cm**. The pieces' interiors do not overlap, so

$$A=\left(12\times6+\frac12\pi(3^2)\right)\text{ cm}^2=\left(72+\frac92\pi\right)\text{ cm}^2\approx86.14\text{ cm}^2.$$

The joined diameter lies inside the final region. Count the other three rectangle sides and the curved arc:

$$P=(12+12+6+3\pi)\text{ cm}=(30+3\pi)\text{ cm}\approx39.42\text{ cm}.$$

![A half-disk is attached along a rectangle's short side; the shared diameter is an internal join rather than an outer boundary.](../../diagrams/measurement/03-composite-circle.svg)

*Figure 4. Dimensions are in centimetres. The dashed join contributes no outer perimeter. Adding both separate perimeters would count that internal diameter twice. Schematic.*

## 6. Exercises

Give exact answers containing π unless a decimal is requested. State length or square units and identify all exposed boundary pieces. [Full solutions](../../solutions/measurement/03-measuring-circles.md) distinguish the measurement and limiting assumptions.

1. Express the fraction of a full turn for (a) 120°, (b) 45°, (c) 270°.
2. A circle has radius 7 cm. Find circumference and disk area exactly, then to two decimal places.
3. Repeat for diameter 10 cm, explaining the first conversion.
4. A circle has circumference 18π m. Find radius and diameter.
5. A disk has area 64π cm². Find radius and diameter.
6. **Error analysis.** A circle's diameter is 6 cm, and a learner writes A = π × 6² = 36π cm². Give the correct area and the multiplicative size of the error.
7. A regular hexagon has perimeter 24 cm and apothem 2√3 cm. Use its central triangle fan to find the exact area without the circle-area formula.
8. Explain why finite inscribed polygons do not, by themselves, prove the exact disk-area formula. Name the accepted limiting facts used here.
9. Find arc length, area and complete perimeter for a sector of radius 6 cm and central angle 120°.
10. Repeat for a sector of radius 4 m and central angle 90°.
11. For radius 3 cm, find a semicircular arc's length, a half-disk's area and the half-disk's complete boundary length.
12. A larger sector has radius 2 cm and central angle 270°. Find arc length, area and perimeter. Explain why the 90° arc is not the one requested.
13. A radius-6 circle has a sector arc of length 2π in the same length unit. Find its central angle and sector area.
14. An annulus has outer radius 5 cm and inner radius 3 cm. Find material area, outer boundary length and total boundary length. Explain any equal numerical coefficients with reference to units.
15. Find Figure 4's exact area and outer perimeter, then round each to two decimal places.
16. Compare two **separate** quarter-disks of radius 4 cm with one half-disk of radius 4 cm. Do their total areas agree? Do their total boundary lengths agree? State what happens to internal joins if the quarters are fitted together.
17. A learner substitutes θ = 360 and r = 6 into L + 2r and calls 12π + 12 the full disk's perimeter. Explain the boundary error and give the correct perimeter.
18. **Optional challenge.** In a unit circle, an inscribed square has vertices at the top, right, bottom and left radius endpoints. Compare its area and that of a surrounding square of side 2 with the disk area. Deduce the rough bound 2 < π < 4, explaining why both inequalities are strict. This is a consistency bound, not a proof of π's decimal expansion.

## 7. Recap and exit check

π is the accepted universal circumference-to-diameter ratio. Disk area follows from triangle fans with explicitly accepted limiting facts. Arc length and sector area use the central-angle fraction of a full turn. Complete boundaries may also contain radii, diameters or hole boundaries; draw and count the exposed pieces.

E1. Give the circumference of a radius-3 circle exactly.  
E2. Give its disk area exactly.  
E3. Find the arc length for radius 6 cm and central angle 60°.  
E4. Why is a full disk's perimeter not C + 2r?

[Check the exit answers](../../solutions/measurement/03-measuring-circles.md#exit-check).

[Next: solids, nets and prisms](04-solids-nets-and-prisms.md) · [Topic roadmap](../../CURRICULUM.md)
