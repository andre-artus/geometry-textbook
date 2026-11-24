# P03 — Solutions: loci, design and modelling

[Chapter](../../chapters/synthesis/03-loci-design-and-modelling.md) · [Home](../../README.md)

1. A **constraint** is keeping the bed disk inside the clear-border region. An **objective** might be maximum area or minimum cost for required area. **Validation** checks whether a rectangular plot, constant border width and supplied prices represent the intended situation; the equations alone do not verify those assumptions.
2. Outer area **108 m²**, usable area **70 m²**, border area **38 m²**. Both dimensions lose twice the border width.
3. **(h, 4.5) with 4.5 ≤ h ≤ 7.5**, all in metres. Radius is **3.5 m**. This includes the endpoint placements touching one vertical usable boundary.
4. The usable vertical width is 7, so a contained diameter satisfies 2r ≤ 7. Thus r ≤ 3.5. At r = 3.5, k = 4.5 and any h in [4.5, 7.5] satisfies all four side-distance inequalities. The upper bound is therefore achievable, with a family of centres.
5. Area **12.25π ≈ 38.48 m²**; edging **7π ≈ 21.99 m**. Cost = 12(12.25π) + 30(7π) = **357π ≈ 1121.55 cost units**. Use exact π expressions before rounding.
6. Area **35 m²**, edging **24 m**, cost **12 × 35 + 30 × 24 = 1140**. This exceeds budget 1130 by 10, despite geometrically fitting the usable region.
7. Circular area ≥ 35 requires r ≥ √(35/π). Cost strictly increases for positive r because both terms increase. Choose **r = √(35/π) ≈ 3.34 m** (retain its full value in cost), giving **area 35**, cost **420 + 60√(35π) ≈ 1049.16**. The unrounded radius is below 3.5, so feasible centres exist. Do not replace the exact radical by its rounded value when claiming area is exactly 35; the radical is the design value.
8. **12 cm by 9 cm**, border **1 cm**, diameter **7 cm**. These are physical drawing sizes for the named scale, independent of how a screen preview resizes the SVG.
9. Minimum run **9 m**; sloping length **√(81 + 0.5625) ≈ 9.03 m**. The horizontal run satisfies the slope constraint at equality.
10. Footprint area **(9 + 1.8) × 1.2 = 12.96 m²**. Paved surface **1.2√(81.5625) + 2(0.9)(1.2) ≈ 13.00 m²**. The latter uses the sloping ramp, so its unrounded value 12.99744 exceeds the horizontal area.
11. **No:** required straight footprint length is 10.8 > 10.5. This excludes the specified straight arrangement, not all possible redesigned ramps or turning layouts. A different layout would require its own constraints and analysis.
12. Required run is at least **12 × 0.6 = 7.2 m**. Since 8 ≥ 7.2, it meets that supplied geometric constraint; actual rise/run is 0.075 ≤ 1/12.
13. Gross **0.648π m³ = 648π L ≈ 2035.75 L**. Usable **0.594π m³ = 594π L ≈ 1866.11 L**. Internal radius and the correct respective fill heights enter both calculations.
14. Material = π(0.65² × 1.9 − 0.6² × 1.8) = **0.15475π m³ ≈ 0.49 m³**. The subtracted void is the **complete internal cylinder**, including the space above the usable water level. Its more precise material value is about 0.48616 m³.
15. Difference = (0.648 − 0.594)π m³ = **54π L ≈ 169.65 L**. It is part of the internal void, empty under the fill specification, and must not be counted as solid wall or base material.
16. C = 65° and AC = 40 m. Coordinates are **(40cos 50°, 40sin 50°) ≈ (25.71, 30.64) m**. The other distance is **BC = 40sin 50°/sin 65° ≈ 33.81 m**. The northern sign is selected by the stated side condition.
17. **Two**, reflected across AB. In each half-plane the two positive base-angle rays meet uniquely because their sum 115° is below 180°; their reflection has the same undirected angles. No other solution in either half-plane exists by that uniqueness, and collinear positions cannot have these non-zero angles.
18. Both volumes multiply by **2³ = 8** under a full geometric scale change. Inner/outer radii, inner/outer heights, base thickness and specified usable fill height must all scale; doubling only one dimension changes a different model and need not give factor 8.
19. A finite sample leaves unsampled values and does not establish extrema. Supply justified input bounds and an all-input argument such as T05's monotonicity on the relevant acute interval, or analyse the full constrained range by another valid method. State which physical assumptions those bounds cover.
20. For rectangle area A = xy ≥ 35, (x + y)² = (x − y)² + 4xy ≥ 4A. Its perimeter is at least **4√A**, with equality at a square. Cost is therefore at least **12A + 120√A**, increasing with A > 0. The least rectangle cost occurs at **A = 35**, **x = y = √35 ≈ 5.92 m**, and equals **420 + 120√35 ≈ 1129.93**. Its side is below 7 and 10, so it fits, and its exact cost is below 1130. The optimised circle of equal area costs about **1049.16**, less within these two analysed shape families. No claim about every possible boundary shape has been proved.

<a id="exit-check"></a>
## Exit check

E1. **3.5 m.** E2. **No.** E3. **Idealised material volume.** E4. **No.**
