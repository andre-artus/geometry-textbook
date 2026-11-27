# S04 — Length, area and volume scale

[Previous: midpoints, medians and right triangles](03-midpoints-medians-and-right-triangles.md) · [Home](../../README.md) · [Theorems](../../reference/theorems.md) · [Solutions](../../solutions/similarity/04-length-area-and-volume-scale.md)

**Place in the book:** Part V, similarity and proportional geometry.  
**Prerequisites:** [S01's dilation properties](01-similarity-and-enlargement.md#theorem-t-s01-01--a-positive-dilation-scales-every-distance-by-k-and-preserves-angles), [M01's triangle area proof](../measurement/01-area-by-rearrangement.md#3-every-triangle-has-area-bh2), [M02's Pythagoras](../measurement/02-pythagoras-and-its-converse.md), [M03's circle measurement](../measurement/03-measuring-circles.md), [M04's spatial/volume foundations](../measurement/04-solids-nets-and-prisms.md), and [M05's Cavalieri principle and solid formulas](../measurement/05-cylinders-pyramids-cones-and-spheres.md).\
**You will learn to:** distinguish linear, area and volume factors, recover an unknown length factor, justify the one-third pyramid/cone factor and ball volume, and handle scale drawings and models.

This is a longer chapter. Suggested sessions: Sections 1–3 for plane scaling; Sections 4–6 for spatial reasoning and volume proofs; Sections 7–8 for applications. The volume proofs explain formulas already usable in M05; do not treat a familiar formula as a premise in its own proof.

**CAPS reference:** proportional effects on area/perimeter are mapped to Grade 8, and effects of dimension changes on solid measures to Grade 10. These are scoped curriculum entries, not an introduction date for every proof here. See the [source notes](../../reference/caps-cross-reference.md#midpoints-medians-right-triangle-relationships-and-scale).

## Diagnostic — choose your route

1. If every side of a rectangle doubles, does its area double or quadruple?
2. How many centimetres are in a metre, and how many square centimetres in a square metre?
3. Does equal base area and height alone prove that two arbitrary solids have equal volume?

**Answers:** quadruple; 100 and 10 000; no, Cavalieri needs equal areas at **every corresponding level**. If secure, attempt the worked applications, then study the proofs of the scale laws and solid formulas.

<a id="powers-and-roots"></a>
## 1. Powers, roots and the direction of comparison

Use a **positive length scale factor k = image length/original corresponding length**, with compatible units. The product k × k is written k²; k × k × k is k³. For k = 3/2, k² = 9/4 and k³ = 27/8. Reversing the comparison replaces k by 1/k, not by −k. Negative factors are outside the positive-dilation convention of this part.

<a id="cube-root"></a>
### Positive cube root

> **Definition — [positive cube root](#positive-cube-root).** For u > 0, $\sqrt[3]{u}$ is the unique positive number whose cube is u. For example, ∛216 = 6, ∛0.008 = 0.2 and ∛(27/8) = 3/2. The small 3 indicates a cube root; it is not a multiplier.

Once the laws below are proved, an area ratio q > 0 gives **k = √q**, while a volume ratio q > 0 gives **k = ∛q** for similar figures or solids. Square/cube roots undo the respective powers. Equal area or volume alone does not establish similarity.

<a id="perimeter-scale"></a>
## 2. Length and perimeter

### Theorem T-S04-01 — polygon perimeter factor k

Each corresponding side length is multiplied by k, by [T-S01-01](01-similarity-and-enlargement.md#theorem-t-s01-01--a-positive-dilation-scales-every-distance-by-k-and-preserves-angles). If the original polygon perimeter is s₁ + ⋯ + sₙ, the image perimeter is ks₁ + ⋯ + ksₙ = **kP**. Rigid motions add no change. The same argument applies to finite boundaries consisting of segments and circular arcs: radii scale by k, angles are preserved, and M03's arc formula gives arc factor k.

<a id="area-scale"></a>
## 3. Why area has factor k²

### Theorem T-S04-02 — plane area factor k²

For a triangle, choose any base b and its perpendicular height h. The dilation sends the perpendicular foot to the image foot: it maps lines to lines and preserves right angles and point order. Both lengths become kb and kh, including when the foot is outside the base segment. Thus

$$A'=\frac12(kb)(kh)=k^2\frac12bh=k^2A.$$

A convex polygon can be divided into a finite triangle fan, and a concave simple polygon uses the [accepted triangulation fact from A04](../angles/04-quadrilateral-and-polygon-angles.md#a-supporting-geometric-fact-stated-separately). A dilation is a bijection, so the pieces still cover the image without interior overlap. Finite area addition gives the same factor k². Subtract holes when present.

Disks, sectors and annuli also obey the law: their M03 formulas involve a squared radius and, for a sector, an unchanged angle fraction. Finite composites of these regions inherit the law by addition/subtraction. This proves the law for the elementary regions used here; no theory of arbitrary irregular sets is being assumed.

![A three-four-five right triangle and its factor-three-halves image have perimeters 12 and 18 and areas 6 and 13.5.](../../diagrams/similarity/04-plane-scaling.svg)

*Figure 1. Every length has factor 3/2, but the areas have factor 9/4. One common drawing scale is used for both triangles. Schematic.*

### Worked example 1 — forward and reverse factors

A 3 cm by 4 cm rectangle is enlarged by k = 3/2. Its new sides are 4.5 cm and 6 cm. Perimeter goes from 14 cm to **21 cm**, while area goes from 12 cm² to **27 cm²**. Conversely, if two known-similar plane figures have image/original area ratio 25/9, then k = √(25/9) = **5/3**, not 25/9. An original 6 cm segment becomes 10 cm.

<a id="spatial-dilation"></a>
## 4. Moving the definition into space

<a id="similar-solids"></a>
### Spatial dilation and similar solids

> **Definition — [positive spatial dilation](#4-moving-the-definition-into-space).** With a fixed centre O in space and k > 0, keep O fixed and send each P ≠ O to P′ on ray OP with OP′ = kOP. **[Similar solids](#spatial-dilation-and-similar-solids)** are solids related by a finite sequence of spatial rigid motions and positive spatial dilations. Correspondence follows those maps.

### Theorem T-S04-03 — spatial distances, angles and heights

For any O, P, Q not all collinear, the three points lie in a plane, by [M04's spatial foundation E-S1](../measurement/04-solids-nets-and-prisms.md#accepted-elementary-spatial-facts-e-s1). Restrict the spatial dilation to that plane: it is exactly the planar map proved in S01. Hence P′Q′ = kPQ. Collinear cases use the same length-sum/difference argument as S01. The inverse is the spatial dilation with factor 1/k.

Lines go to lines with the same direction; the image can coincide with the original, in particular when it contains O or k = 1. To see that a plane goes to a plane, choose two intersecting lines through a point A in it. They determine the image plane through their image lines. Each other point X can be reached as the intersection of parallels to those two directions through points of the chosen lines. These parallel constructions map into the image plane; the inverse proves that every point of that plane is obtained. Thus distinct parallel planes remain parallel, since a bijection preserves whether they intersect.

Intersecting rays retain their respective directions. Translating the image vertex back makes the image rays coincide with the original rays, as in S01; angles are preserved. In particular, a line perpendicular to a plane stays perpendicular: its right angle to **every** line in the plane through its foot is preserved. A perpendicular height h between parallel planes therefore becomes **kh**. This establishes the height fact needed next, without assuming any volume law.

<a id="pyramid-sections"></a>
## 5. Proving the pyramid and cone volume factor

The [one-third factor E-V3](../measurement/05-cylinders-pyramids-cones-and-spheres.md#1-state-the-additional-measurement-facts) was accepted when first needed in M05. We now prove it from similarity, finite prism decomposition and **accepted Cavalieri E-V2**. Neither E-V3 nor a general volume scale law is a premise in this proof.

### Lemma L-S04-01 — sections and equal-volume comparison

Let a pyramid have apex V, base area B and perpendicular height h. Cut by a plane parallel to its base at distance th from V, where 0 < t < 1. Spatial dilation about V with factor t takes the base plane to that cut plane: their perpendicular separations from V have that ratio, by T-S04-03. It takes the base boundary to the pyramid's cut boundary along its generating segments. The section is therefore a factor-t image of the base and has area **t²B** by T-S04-02. At the endpoints t = 0 and t = 1 the areas are 0 and B.

For a cone the same argument gives a disk section with radius tr, hence area t²B. Consequently any two pyramids, or a pyramid and cone, with the **same B and h** have equal volumes by Cavalieri: align their base planes, orient the apices to the same side, and compare every level. Apex positions above the plane need not match horizontally. This is a comparison of all sections, not merely of the bases.

### Read the height coordinate consistently

The expanded [Cavalieri explanation](../measurement/05-cylinders-pyramids-cones-and-spheres.md#cavalieris-principle) used $z$ measured **up from the base**, while this lemma used a fraction $t$ measured **from the apex**. At the same cut, $t=1-z/h$, so a pyramid or cone has profile

$$A(z)=B(1-z/h)^2,\qquad 0\le z\le h.$$

| Height above base | Fraction from apex | Section area |
| --- | --- | --- |
| $z=0$ | $t=1$ | $B$ |
| $z=h/4$ | $t=3/4$ | $9B/16$ |
| $z=h/2$ | $t=1/2$ | $B/4$ |
| $z=3h/4$ | $t=1/4$ | $B/16$ |
| $z=h$ | $t=0$ | $0$ |

The table illustrates the formula; the dilation argument establishes it for **all** levels. Equal $B$ and $h$ imply equal profiles here because the objects are pyramids or cones. They do not imply equal profiles for arbitrary solids. In particular, the prism with the same $B,h$ has constant profile $B$, so Cavalieri does not equate that prism with its pyramid.

![A pyramid's parallel section halfway from the apex to its base has half the linear dimensions and one-quarter the base area.](../../diagrams/similarity/04-spatial-section.svg)

*Figure 2. Here t is measured from the apex: at t = 1/2 the section area is B/4. The perspective drawing illustrates the cut; it is not an area measurement.*

<a id="pyramid-cone-volume-proof"></a>
### Theorem T-S04-04 — pyramid and cone volume Bh/3

Take a right triangular prism with lower base ABC, upper base A₁B₁C₁, base area B and height h. Cut it into these three **tetrahedra** (triangular pyramids):

$$T_1=[A,B,C,A_1],\qquad T_2=[B,C,A_1,B_1],\qquad T_3=[C,A_1,B_1,C_1].$$

The cut through B, C, A₁ separates T₁ from the remaining piece. Within that piece, the cut through C, A₁, B₁ separates T₂ and T₃. Their interiors are disjoint and together they fill the prism. The planes cut lateral rectangles along diagonals; no gaps are left.

![Three views of one triangular prism highlight the three tetrahedra that partition it, each with volume 10 when the prism volume is 30.](../../diagrams/similarity/04-three-tetrahedra.svg)

*Figure 3. The three panels show separate pieces in the same enclosing prism, not three additional prisms to add. The example has B = 6 square units and h = 5 units. Perspective schematic.*

T₁ and T₂ can be viewed with respective bases ABA₁ and BA₁B₁, the equal-area triangular halves of lateral rectangle ABB₁A₁. They share apex C and have the same perpendicular height to that rectangle's plane. L-S04-01 gives **V₁ = V₂**.

T₁ also has base ABC and apex A₁, while T₃ has base A₁B₁C₁ and apex C. These bases have the same area B and the perpendicular heights are both h. A rigid motion/reflection puts their bases in the same comparison plane, with apices to the same side; L-S04-01 gives **V₁ = V₃**. Equality here is a volume conclusion, not a congruence claim.

The [independently proved right-prism formula](../measurement/04-solids-nets-and-prisms.md#7-right-prism-surface-area-and-volume) gives V₁ + V₂ + V₃ = Bh. Hence each volume is **Bh/3**. Compare any triangular pyramid with a right-prism T₁ having the same base area and perpendicular height: L-S04-01 gives the same formula. Triangulate a polygonal pyramid's base and add the resulting triangular pyramids to obtain **V = Bh/3** for the whole pyramid. Finally compare a cone with a pyramid of the same base area and height to obtain **V = πr²h/3**. The bases need not have the same shape.

### Worked example 2 — a proved formula, with remaining assumptions named

A pyramid with B = 36 cm² and h = 4 cm has volume 48 cm³. A cone with r = 3 cm and h = 4 cm has volume 12π cm³. The one-third factors now follow from T-S04-04. The proof still rests on accepted Cavalieri, just as a proof of a parallel-line theorem rests on its stated Euclidean foundations.

<a id="ball-volume-proof"></a>
## 6. Proving ball volume by matching every section

### Theorem T-S04-05 — ball volume 4πr³/3

Consider a hemisphere of radius r lying above its flat base plane. At height z above that plane, 0 ≤ z ≤ r, a meridian right triangle gives section radius x with **x² + z² = r²** by Pythagoras. Its disk section area is therefore **π(r² − z²)**.

Now take a cylinder of radius r and height r. Remove the cone whose **apex is at the bottom centre** and whose disk base is the whole top disk. At height z, the cone section has radius z: its radius grows linearly from 0 to r over height r. The material remaining in the cylinder has annular section area **πr² − πz²**. This agrees with the hemisphere's disk area at every level, including the endpoints (zero-area boundaries do not change volume).

![Meridian views of a hemisphere and a cylinder with an upward-opening cone removed; their horizontal sections at height z have equal disk and annulus areas.](../../diagrams/similarity/04-hemisphere-cavalieri.svg)

*Figure 4. The comparison is of the full horizontal **areas**, not of the lengths of the drawn meridian cuts. In the illustrated r = 3, z = 2 case both areas are 5π square units. Schematic.*

For $r=3$, check the disk and annulus at three heights: $z=0$ gives $9\pi$ in each, $z=2$ gives $5\pi$ in each, and $z=3$ gives zero. These samples make the configuration easier to read; the identity $\pi(r^2-z^2)=\pi r^2-\pi z^2$ proves agreement at **every** height. At the top the hemisphere section is a point and the annulus has zero width; both have area zero. Their volumes, once compared, are cylinder minus cone: $27\pi-9\pi=18\pi$ for this half-ball, then $36\pi$ for the whole ball. Surface areas have not been compared.

By Cavalieri and finite volume subtraction,

$$V_{\text{hemisphere}}=\pi r^2r-\frac13\pi r^2r=\frac23\pi r^3.$$

Two congruent hemispheres form a ball, so **V = 4πr³/3**. This proves the volume portion of M05's E-SM2 from earlier results. The sphere **surface-area formula S = 4πr² remains accepted** in this book; matching solid sections has not proved a surface-area formula.

<a id="solid-scale-laws"></a>
## 7. Surface area and volume factors

### Theorem T-S04-06 — factors k² and k³ for the elementary solids

For a polyhedron, each face is a plane region, so its area scales by k². Adding the exposed faces gives **S′ = k²S**. For a convex polyhedron, choose an interior point and divide it into pyramids with the faces as bases. These fill the solid with disjoint interiors. Each volume Bᵢhᵢ/3 becomes (k²Bᵢ)(khᵢ)/3 = k³Bᵢhᵢ/3, by the now-proved pyramid formula. Addition gives **V′ = k³V**.

For cylinders, cones and balls, substitute scaled dimensions into their established formulas: πr²h, πr²h/3 and 4πr³/3 each acquire factor k³. Cylinder and cone surface formulas acquire factor k² because both products rh and rl, as well as r², do so. The accepted sphere surface formula 4πr² also acquires k². Finite composites add/subtract volumes and count the corresponding exposed surfaces. Thus the laws cover the standard solids and their finite assemblies studied here; we have not assumed a general volume scaling axiom to prove the one-third factor.

![Cubes of edge lengths two and three have surface areas 24 and 54 and volumes 8 and 27.](../../diagrams/similarity/04-solid-scaling.svg)

*Figure 5. k = 3/2, surface factor 9/4, volume factor 27/8. Perspective cubes use proportionally scaled projected edges. Schematic.*

### Worked example 3 — reductions and inverse questions

If a known-similar solid has image/original volume ratio 64/125, then **k = ∛(64/125) = 4/5**. Its surface-area ratio is (4/5)² = **16/25**. A reduction to half every length has a quarter of the original surface area and an eighth of the volume. Halving just one dimension does not preserve similarity; for example, a 2 × 2 × 2 cube changed to 1 × 2 × 2 has half the volume and surface area 16 instead of 24 square units.

<a id="scale-drawings-models"></a>
## 8. Scale drawings, models and units

A drawing scale **1 : n** means one length unit in the drawing represents n of the **same** unit in reality. It is a length ratio; use n² for areas and n³ for volumes when going from model to actual object.

### Worked example 4 — plan area

A 1 : 500 plan shows a rectangular plot 6 cm by 4 cm. Actual sides are 3000 cm by 2000 cm, or 30 m by 20 m. Actual area is **600 m²**. Alternatively, 24 × 500² = 6 000 000 cm², then divide by 10 000 to obtain 600 m². Multiplying 24 cm² by only 500 would apply a length factor to an area.

![A plan rectangle measuring six by four centimetres at scale one to five hundred represents a thirty by twenty metre plot of area six hundred square metres.](../../diagrams/similarity/04-scale-drawing.svg)

*Figure 6. The labelled plan dimensions are supplied data. Display size depends on the reader; measuring the screen does not recover the drawing scale.*

### Worked example 5 — a consistent solid model

A cube-shaped tank has internal side 2 m. A geometrically similar model has scale 1 : 20, so its internal side is 0.1 m = 10 cm. Its capacity is 10³ = **1000 cm³ = 1 L**, compared with the original 8 m³ = 8000 L. The volume factor is 1/8000. For corresponding **closed cube boundaries**, areas are 24 m² and 0.06 m² = **600 cm²**, factor 1/400. If tanks are open, omit the corresponding top face in both; specify that boundary before comparing surface areas.

### Error analysis — equal measure is not equal shape

Rectangles 3 × 4 and 2 × 6 have equal area 12 square units, but their long/short side ratios are 4/3 and 3. They are not similar. Likewise a cube 2 × 2 × 2 and a cuboid 1 × 2 × 4 both have volume 8 cubic units but are not similar. Inverse square/cube-root reasoning requires a known similarity or a separate proof of it.

## 9. Exercises

Use image/original factors and compatible units throughout. Exercises 1–9 provide applications; 10–20 examine conditions and proofs. [Full solutions](../../solutions/similarity/04-length-area-and-volume-scale.md) give all calculations and arguments.

1. For k = 3/2 find the area and volume factors. Find all three factors for the reverse comparison.
2. Enlarge a right triangle with legs 3, 4 cm and hypotenuse 5 cm by k = 2. Find the sides, perimeter and area of the image.
3. Enlarge a 3 cm by 4 cm rectangle by k = 3/2. Find the new dimensions, perimeter and area.
4. Known-similar figures have image/original area ratio 25/9. Find k and the image of a 6 cm side.
5. Known-similar solids have image/original volume ratio 64/125. Find k and the corresponding surface-area ratio.
6. A cube edge changes from 2 cm to 3 cm. Find both surface areas and volumes and check the predicted factors.
7. In one plane-figure problem an original area is 80 cm²; in a separate solid problem an original volume is 80 cm³. Each is reduced with k = 1/2. Find the two image measures.
8. A 1 : 500 plan rectangle measures 6 cm by 4 cm. Find actual dimensions and area in metres and square metres by two methods.
9. Model a cube with internal side 2 m at scale 1 : 20. Find model internal side, capacity in litres and the area of its corresponding closed six-face boundary in cm².
10. Give equal-area non-similar rectangles and equal-volume non-similar cuboids. Explain why roots of the measure ratios cannot establish their similarity.
11. Prove the triangle area scale law. Explain why an exterior altitude foot causes no exception.
12. Explain why a spatial dilation scales all distances and perpendicular plane separations. Which facts are planar and which are supplied by E-S1?
13. A pyramid has base area 36 cm². Find its section areas at fractions t = 1/2 and t = 3/4 measured from the apex. Why do these two checks alone not prove a Cavalieri comparison?
14. A right triangular prism has base area 6 cm² and height 5 cm. It is partitioned into T₁, T₂, T₃ as in Section 5. Find the volumes and justify both equalities without assuming Bh/3.
15. Find volumes of a pyramid with B = 36 cm², h = 4 cm and a cone with r = 3 cm, h = 4 cm. Outline why the one-third factor is now a theorem rather than an additional premise.
16. In the hemisphere comparison r = 3 cm and z = 2 cm. Find both cut areas, then the hemisphere and ball volumes.
17. Which portion of M05's sphere/ball formulas remains accepted after Section 6? Explain why a Cavalieri proof of volume has not supplied it.
18. A closed right cylinder has radius 2 cm and height 3 cm. Enlarge it by k = 3. Find both volumes and closed surface areas, and check the factors.
19. A learner says: “The corresponding surface area is nine times as large, so the lengths and volume are each nine times as large.” Correct the statement for known-similar solids. What fails if similarity is not known?
20. **Optional challenge.** Explain the interior-point pyramid partition for a convex polyhedron and prove its volume factor k³. Identify where the one-third pyramid formula is used and why the proof order avoids circular reasoning.

## 10. Recap and exit check

For corresponding similar elementary figures/solids, length, area and volume factors are k, k² and k³. Reverse questions use positive square or cube roots. Spatial dilation and plane-area scaling give section profiles; a prism decomposition plus accepted Cavalieri proves pyramid/cone volume, then a second Cavalieri comparison proves ball volume. Sphere surface area remains an explicit accepted formula.

E1. Every length doubles in a similar solid. State its area and volume factors.  
E2. Known-similar plane figures have area ratio 49/16. Find their length factor in the same direction.  
E3. Known-similar solids have volume ratio 27/8. Find their length and surface-area factors.  
E4. Is equal volume enough to prove that two solids are similar?

[Exit answers](../../solutions/similarity/04-length-area-and-volume-scale.md#exit-check).

[Next: isometries](../transformations/01-isometries.md).
