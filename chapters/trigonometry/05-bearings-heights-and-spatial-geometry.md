# T05 — Bearings, heights and spatial geometry

[Previous: general triangle rules](04-general-triangle-rules.md) · [Home](../../README.md) · [Solutions](../../solutions/trigonometry/05-bearings-heights-and-spatial-geometry.md)

**Place:** Part IX. **Prerequisites:** [T01–T04 trigonometry](04-general-triangle-rules.md), [M04 spatial planes and views](../measurement/04-solids-nets-and-prisms.md), [M05 solids](../measurement/05-cylinders-pyramids-cones-and-spheres.md), and [K03 coordinates](../coordinates/03-slope-lines-and-intersections.md).  
**Goals:** interpret bearings and vertical angles, choose useful plane sections in space, and calculate bounds under stated measurement assumptions.

**CAPS reference:** spatial trigonometric applications have a Grade 12 treatment; the book's particular models and bounds are not separately graded. See the [notes](../../reference/caps-cross-reference.md#trigonometry-separately-scoped-treatments).

## Diagnostic

1. Does a bearing start from east or north? 2. Is horizontal distance the same as a sloping sight-line distance? 3. Can an angle in a perspective picture be measured to obtain its true spatial value?

**Answers:** north; generally no; no. Read each definition, then identify the plane in each worked example before calculating.

<a id="bearings"></a>
## 1. Bearings use their own direction convention

> **Definition — bearing.** A bearing is a clockwise horizontal angle from a stated north direction, reported between 000° inclusive and 360° exclusive, usually with three digits. Use the same north reference throughout a problem. Bearing AB means the direction from A to B, not from B to A.

North, east, south and west have bearings 000°, 090°, 180°, 270°. The reverse bearing differs by 180°, reduced to [0°, 360°). Bearings are clockwise from north; standard-position trigonometric angles are counterclockwise from east. They must not be interchanged without conversion.

![A compass shows clockwise three-digit bearings from north and the four cardinal directions.](../../diagrams/trigonometry/05-bearings.svg)

*Figure 1. All directions are in the horizontal plane. Schematic.*

### Theorem T-T05-01 — east and north components

For horizontal displacement length d at bearing β, its signed components are **east = d sin β**, **north = d cos β**. Indeed its standard-position angle is 90° − β modulo a full turn, so the coordinate rule gives x = d cos(90° − β), y = d sin(90° − β); T03 reduces these to the stated expressions. West and south components are negative.

### Worked example 1 — two journey legs

Travel 12 km at bearing 040°, then 9 km at bearing 130°. The legs differ in direction by 90°, so the displacement length is **√(12² + 9²) = 15 km**. Its components are **E = 12 sin 40° + 9 sin 130° ≈ 14.608 km**, **N = 12 cos 40° + 9 cos 130° ≈ 3.407 km**. Both are positive. The resultant bearing is **arctan(E/N) ≈ 76.87°**, reported as approximately **076.87°**. The travelled distance is 21 km, not the displacement 15 km.

For other quadrants, a principal arctan(E/N) alone is insufficient. Use the signs and a compass sketch to select the bearing; handle N = 0 directly. If E = N = 0 there is no non-zero displacement direction and no bearing.

![Two perpendicular horizontal journey legs and their resultant are drawn in a plan view.](../../diagrams/trigonometry/05-journey.svg)

*Figure 2. Add signed components; do not add the two direction angles. Schematic.*

<a id="elevation-depression"></a>
## 2. Elevation and depression are vertical-plane angles

> **Definitions — angle of elevation and angle of depression.** The angle of elevation is an upward sight-line opening from a horizontal ray at the observer. Depression is the corresponding downward opening. Each is measured in the vertical plane containing the observer and target.

Parallel horizontals make the depression from a higher observer equal the elevation from the lower target, provided both refer to the same sight line. They are not bearings. Height difference is measured between the observation points, so eye or instrument height may need to be added.

### Worked example 2 — two stations on level ground

Two eye-level observations of a vertical tower top are made along one line toward its base. The nearer station is 10 m closer. Elevations are 30° at the farther station and 45° at the nearer. Let h be the rise above their common eye level and x the nearer horizontal distance. Then **h = x tan 45°** and **h = (x + 10)tan 30°**. Hence

$$10=h(\cot30^\circ-\cot45^\circ)=h(\sqrt3-1),$$

so **h = 5(√3 + 1) m ≈ 13.66 m**. If both eyes are 1.5 m above the tower's base level, total tower height is **15.16 m**. Unequal ground levels would require a different model.

![Two level observation stations ten metres apart share one vertical tower plane.](../../diagrams/trigonometry/05-two-stations.svg)

*Figure 3. The common eye-level rise h differs from total tower height. Schematic.*

<a id="line-plane-angle"></a>
## 3. Find the appropriate triangle in space

> **Definition — angle between a line and a plane.** For a line not perpendicular to the plane, use its acute or zero angle with its orthogonal projection onto the plane. A perpendicular line makes 90°. A line parallel to the plane makes 0°. A sloping line and an arbitrary line in the plane do not generally give the line–plane angle.

### Worked example 3 — a box diagonal

A rectangular box is 8 m long, 6 m wide and 3 m high. The projection of a bottom-to-opposite-top diagonal onto the floor is the floor diagonal, length **√(8² + 6²) = 10 m**. A vertical section through that floor diagonal has legs 10 and 3, so the space diagonal is **√109 m ≈ 10.44 m**, and its floor angle is **arctan(3/10) ≈ 16.70°**. Using 8 instead of 10 would select a different line.

![A box plan locates the floor diagonal, while a true vertical section supplies a ten-by-three right triangle.](../../diagrams/trigonometry/05-box-section.svg)

*Figure 4. The plan and section carry true perpendicular relationships. A perspective view alone would not justify measuring an angle. Schematic.*

### Worked example 4 — different sections of a pyramid

A right square pyramid has base side 10 cm and perpendicular height 12 cm. From base centre O to a side midpoint M is 5 cm; the apex-to-M face altitude is **√(12² + 5²) = 13 cm**. From O to a corner V is **5√2 cm**, so the apex-to-corner edge is **√194 cm ≈ 13.93 cm** and its base-plane angle is **arctan(12/(5√2)) ≈ 59.49°**. The face altitude and sloping edge belong to different vertical sections.

![Two pyramid sections use different horizontal distances: five to a side midpoint and five square-root-two to a corner.](../../diagrams/trigonometry/05-pyramid-sections.svg)

*Figure 5. Each panel is a true section. Do not substitute the face slant height for the corner edge. Schematic.*

<a id="measurement-bounds"></a>
## 4. Measurement bounds are model assumptions

Suppose eye height is exactly 1.6 m in the model, horizontal distance lies in **[19.8, 20.2] m**, and elevation lies in **[31.5°, 32.5°]**. For h = 1.6 + d tan θ, both d and tan θ are positive and increasing on these intervals. Therefore the smallest and largest possible model heights occur at the paired endpoints:

$$1.6+19.8\tan31.5^\circ\le h\le1.6+20.2\tan32.5^\circ.$$

Numerically these bounds are approximately 13.73346 and 14.46882 m. An outward-rounded enclosure is **13.73 m ≤ h ≤ 14.47 m**. Rounding the lower bound down and the upper bound up preserves enclosure. This is not a statistical confidence interval; it follows from the supplied bounds and model. It does not include unmodelled slope, instrument bias or a non-vertical tower.

![A bounded-input model gives lower and upper height estimates rather than one falsely exact value.](../../diagrams/trigonometry/05-bounds.svg)

*Figure 6. The bounds come from monotonicity on the specified acute interval. A few sampled inputs alone would not prove them.*

## 5. Exercises

Use degree mode, two-decimal reported lengths/angles unless exact values are requested, and full intermediate precision. [Solutions](../../solutions/trigonometry/05-bearings-heights-and-spatial-geometry.md) identify the model and plane.

1. Give reverse bearings for 035°, 210° and 090°.
2. Find east/north components of a 10 km displacement at bearing 120°.
3. A displacement is 8 km east and 6 km north. Find length and bearing.
4. A displacement is 5 km west and 5 km south. Find length and bearing.
5. Reproduce the 12 km/9 km journey calculation in Worked example 1. Distinguish path length from displacement.
6. Explain why a principal arctan alone cannot determine all bearings, and why zero displacement has no bearing.
7. A target is 30 m horizontally away and viewed at a depression of 40°. Find the vertical drop between observer and target.
8. Eye height 1.6 m, horizontal tower distance 20 m, elevation 32°. Find tower height under the level-ground model.
9. Reproduce the two-station proof and find the rise h exactly before adding eye height.
10. Two stations have different eye-level elevations. Explain which assumption in Worked example 2 would fail.
11. A box is 8 by 6 by 3 units. Find the floor diagonal, space diagonal and the space diagonal's floor angle.
12. A box is 12 by 5 by 4 units. Find those same three quantities.
13. A right square pyramid has base side 10 and height 12. Find face altitude, sloping edge and edge/base-plane angle.
14. A right cone has radius 5 and height 12. Find its generator length and its angle to the base plane.
15. Define the line–plane angle and identify the correct projection in the box-diagonal problem.
16. Explain why a perspective drawing cannot supply the true angle by protractor measurement.
17. Using Section 4's bounded inputs, calculate the endpoint bounds and an outward-rounded two-decimal enclosure.
18. If the distance is fixed at 20 m and elevation is between 30° and 35°, with eye height 1.6 m, give a guaranteed model-height enclosure to two decimals.
19. Why would checking only five sample angle values not establish a guaranteed bound without a monotonicity or other extremum argument?
20. **Optional challenge.** In the two-station level-eye model, farther elevation α and nearer elevation β satisfy 0° < α < β < 90°, and station separation s > 0. Derive h = s/(cot α − cot β) and prove the denominator is positive.

## 6. Recap and exit check

Bearings are clockwise from north, with signed components d sin β east and d cos β north. Vertical angles use horizontal references in a specified vertical plane. Spatial problems often need a plan calculation followed by a true section. Bounded measurements produce guaranteed model bounds only when the extremum argument and assumptions are stated.

E1. Reverse of 300°? E2. Which horizontal side is used under the 8–6–3 box diagonal? E3. Face altitude or corner edge: which uses the base half-diagonal? E4. In a guaranteed enclosure, which way is a lower bound rounded?

[Exit answers](../../solutions/trigonometry/05-bearings-heights-and-spatial-geometry.md#exit-check). **Part IX is complete.** [Next: further proof methods](../synthesis/01-further-proof-methods.md).
