# M04 — Solids, nets and prisms

[Previous: measuring circles](03-measuring-circles.md) · [Home](../../README.md) · [Solutions](../../solutions/measurement/04-solids-nets-and-prisms.md)

**Place in the book:** Part IV, measurement in the plane and in space.  
**Prerequisites:** [plane figures](../foundations/03-figures-and-classification.md), [length units](../foundations/05-length-and-perimeter.md#2-metric-length-units), [polygon angles](../angles/04-quadrilateral-and-polygon-angles.md), and [M01's area formulas](01-area-by-rearrangement.md). The cubic-unit and capacity refresher is supplied here.\
**You will learn to:** describe three-dimensional objects precisely, interpret nets and views, calculate surface area and volume of right prisms, and distinguish outside dimensions from capacity.

**CAPS reference:** the Senior Phase notes distinguish identifying the five Platonic solids, using nets, and measuring prisms. These are separate treatments, not one introduction grade for this chapter. See the [solid-measurement notes](../../reference/caps-cross-reference.md#solids-nets-and-spatial-measurement).

## Diagnostic — choose your route

1. Does a cube's face area measure how much space its interior occupies?
2. How many 1 cm cubes fit in a 2 cm by 3 cm by 4 cm box?
3. Must any connected arrangement of six squares fold to a cube?

**Answers:** no, area measures surface while volume measures occupied space; 24; no, face placement and closure matter. If these are familiar, read the spatial conventions and volume proof, then attempt Exercises 9–18.

<a id="solid-vocabulary"></a>
## 1. From plane figures to solids

> **Definitions — solid and surface.** A solid is a three-dimensional region, including its boundary. Its surface is that boundary. Surface area measures the boundary in square units; volume measures the occupied region in cubic units.

> **Definitions — polyhedron, face, edge and vertex.** A polyhedron is a solid bounded by finitely many flat polygonal faces. An edge is a segment where adjacent faces meet, and a vertex is a corner where edges meet. Our examples have simple boundaries with no self-intersections.

A curved surface is **not** a polygonal face in this book's terminology. A cylinder has two flat circular base regions and a curved lateral surface; it is not a polyhedron. We call the circular boundary joins *rims*, rather than counting them as polyhedron edges. A cone's tip is its apex. This convention avoids applying polyhedron counts to curved objects under a different meaning of “face” or “edge”.

The earlier meaning of **[convex](../foundations/03-figures-and-classification.md#convex-and-concave-polygons)** extends to solids: every segment joining two points of the solid must stay within it. Convexity describes the spatial region, not the outline from just one viewing direction.

![A cuboid shows a flat face, a straight edge and a vertex, with hidden edges dashed.](../../diagrams/measurement/04-solid-vocabulary.svg)

*Figure 1. A perspective picture makes some rectangular faces look like sloping parallelograms. The object is stated to be a cuboid; the screen angles are not its spatial angle measures. Dashed segments are hidden edges, not additional faces.*

<a id="spatial-foundations"></a>
### Accepted elementary spatial facts E-S1

We use ordinary Euclidean three-dimensional space. Intersecting non-parallel lines determine a plane. Parallel planes do not meet. A line perpendicular to a plane meets every line in that plane through its foot at a right angle; an external point has a unique perpendicular foot on the plane. Parallel planes have a constant positive perpendicular separation. These spatial existence and distance facts are accepted here, not inferred from a perspective sketch.

The perpendicular segment between base planes supplies a solid's **height**. Its length may differ from a sloping edge. Movement and reflection without distortion preserve lengths, angles, surface area and volume in our spatial measurement model.

<a id="prism"></a>
## 2. Prisms and their bases

> **Definitions — prism and right prism.** A prism has two congruent parallel polygonal bases, with corresponding vertices joined so that its lateral faces are parallelograms. A right prism has its joining edges perpendicular to the base planes; its lateral faces are rectangles. An oblique prism has sloping joining edges instead.

The **lateral surface** excludes the two designated bases; its area is the lateral area. Which regions are bases is part of the prism description, rather than whichever faces happen to be horizontal on the page.

The bases are not necessarily the faces at the top and bottom of a drawing. A triangular prism has triangular bases, even when it rests on a rectangular lateral face. We work with convex polygon bases in the main examples. The formulas derived below are explicitly for **right prisms**.

> **Definitions — cuboid and cube.** A cuboid is a rectangular right prism with six rectangular faces. A cube is a cuboid whose three adjacent edge lengths are equal, so all six faces are congruent squares.

For a prism whose base is an n-sided polygon:

- **Faces:** n lateral faces plus two bases, giving n + 2.
- **Vertices:** n on each base, giving 2n.
- **Edges:** n on each base plus n joining edges, giving 3n.

These are complete counts, not guesses from visible lines. A triangular prism therefore has **5 faces, 6 vertices and 9 edges**. A cuboid has **6 faces, 8 vertices and 12 edges**.

<a id="platonic-solids"></a>
## 3. The five Platonic solids

> **Definition — Platonic solid.** A Platonic solid is a convex polyhedron whose faces are congruent regular polygons, with the same arrangement of faces at every vertex. These are the regular convex polyhedra.

We record the classical classification of exactly five as an **accepted classification** here. The optional final exercise gives a local angle restriction; that restriction alone is not a proof that every listed global solid exists.

| Solid | Face shape | Faces | Edges | Vertices |
| --- | --- | --- | --- | --- |
| Tetrahedron | Equilateral triangle | 4 | 6 | 4 |
| Cube, also called a regular hexahedron | Square | 6 | 12 | 8 |
| Octahedron | Equilateral triangle | 8 | 12 | 6 |
| Dodecahedron | Regular pentagon | 12 | 30 | 20 |
| Icosahedron | Equilateral triangle | 20 | 30 | 12 |

![The five Platonic solids are shown with congruent regular polygon faces and their face counts.](../../diagrams/measurement/04-platonic-solids.svg)

*Figure 2. The models are tetrahedron, cube, octahedron, dodecahedron and icosahedron. Some faces and edges are hidden. Use the table for complete counts rather than counting only the visible picture.*

The table's pattern faces − edges + vertices = 2 is worth investigating, but five successful examples do not prove a theorem about all polyhedra. A later optional treatment will address Euler's relation and its domain.

<a id="net"></a>
## 4. Nets describe a surface before folding

> **Definition — net of a polyhedron.** A net is a connected arrangement of its polygonal faces in the plane that can be folded along specified joins to cover its surface exactly once, without overlapping face interiors or leaving missing faces. Gluing tabs are not faces.

![A valid cube net has four squares in a strip and two closing squares, while a straight strip of six squares does not close into a cube.](../../diagrams/measurement/04-cube-nets.svg)

*Figure 3. Both arrangements have six equal squares and the same total area. Only the left arrangement is a cube net. Area equality does not establish that folding places each face correctly.*

Surface area is the sum of exposed face areas. An ideal net preserves those face areas during folding. In a real cut-out, tabs, material thickness and cutting waste require separate allowances; they are not additional mathematical surface faces.

### Worked example 1 — a triangular-prism net

A right triangular prism has base sides 3 cm, 4 cm and 5 cm, with the 3/4 sides perpendicular, and prism height 10 cm. Its base area is **6 cm²**. Its lateral rectangles have areas **30, 40 and 50 cm²**. A closed surface adds both triangular bases, giving **132 cm²**.

![A right triangular-prism net consists of three rectangles with widths 3, 4 and 5 and common length 10, plus two congruent right triangles.](../../diagrams/measurement/04-prism-net.svg)

*Figure 4. The 10 cm direction joins the two triangular bases. It is different from either perpendicular leg of a triangle. Dashed lines are folds, not exposed extra faces. Schematic.*

<a id="views"></a>
## 5. Plan, front and side views

> **Definitions — orthographic views.** A plan is a view directly from above; front and side views look perpendicular to their respective viewing planes. Each projects the object into a plane without perspective depth scaling. Fix the viewing directions before interpreting a view.

Views can hide recesses or blocks behind other blocks. A silhouette alone may not determine the solid uniquely. A height table supplies extra information beyond an unlabelled plan.

![A two-row height table for stacks of unit cubes is compared with plan, front and right-view silhouettes.](../../diagrams/measurement/04-views-height-table.svg)

*Figure 5. The front row heights are 1, 2, 1; the back row heights are 2, 3, 0. Stacks are solid from the ground up. The plan has five occupied cells; the front silhouette heights are 2, 3, 1; the right silhouette, ordered front to back, is 2, 3. Height numbers are supplied data, not heights visible in an ordinary plan.*

There are **1 + 2 + 1 + 2 + 3 = 9 unit cubes**. Counting only the five occupied plan cells would miss cubes above the first layer. Conversely, adding silhouette column counts would count some cubes more than once and still conceal others.

<a id="volume-units"></a>
## 6. Cubic units and a volume model

> **Definitions — unit cube and volume.** A unit cube has all edges one chosen length unit and volume one cubic unit. Volume measures occupied space relative to that unit. Write 1 cm³ for one cubic centimetre, the volume of a cube with 1 cm edges.

The exponent 3 means three length factors: **cm³ = cm × cm × cm**. It does not mean three centimetres. We accept non-negative volume, invariance under rigid movements, and finite additivity for pieces with disjoint interiors. Shared surfaces add no volume.

### Theorem T-M04-01 — cuboid volume is lwh, with the stated real-length extension

A cuboid with whole-number lengths l/w/h contains lw unit cubes in each layer and h layers, hence **V = lwh**. For fractional lengths sharing a common subdivision into q parts per unit, a unit cube contains q³ small cubes. The same count proves the product formula for those fractional lengths.

**Accepted extension E-V1:** the cuboid product formula holds for arbitrary positive real lengths as well. The finite subdivision proof does not claim to establish that extension by itself. For a cube of side s, it gives **V = s³**.

![A metre cube is subdivided into ten decimetres in each direction, giving one thousand cubic decimetres.](../../diagrams/measurement/04-cubic-units.svg)

*Figure 6. The grid on each visible face has 10 × 10 squares. The full cube has 10 × 10 × 10 small cubes. A face count alone is not the volume count. Schematic.*

Length conversion acts in all three directions:

$$1\text{ m}^3=1\,000\text{ dm}^3=1\,000\,000\text{ cm}^3,\qquad1\text{ cm}^3=1\,000\text{ mm}^3.$$

Compare 1 m = 100 cm, 1 m² = 10 000 cm² and 1 m³ = 1 000 000 cm³. The conversion multiplier depends on the quantity's dimension.

<a id="right-prism-measurement"></a>
## 7. Right-prism surface area and volume

### Theorem T-M04-02 — closed right-prism surface area is 2B + ph

Let **B** be one base's area, **p** its perimeter and **h** the perpendicular prism height. Each lateral rectangle has height h and width one base side. Adding their areas gives **ph**. The two base regions add **2B**, so

$$S=2B+ph.$$

S denotes surface area. B has square units, p/h have length units, and both terms on the right have square units. An open prism omitting one base has exposed area **B + ph**; omitting both leaves **ph**, provided those are exactly the surfaces being counted.

### Theorem T-M04-03 — right-prism volume is Bh

First, a right prism with a right-triangle base of perpendicular legs u/v is half a cuboid u × v × h: the vertical cut above the base diagonal produces two congruent triangular prisms. Volume invariance and additivity give **uvh/2**, the triangular base area times h.

For an arbitrary triangle base, split or subtract the right triangles using its altitude as in [M01](01-area-by-rearrangement.md#3-every-triangle-has-area-bh2), and extend each piece through the same prism height. Volume addition/subtraction gives that triangle's area times h, including an outside altitude foot. Finally partition a convex polygon base into triangles and extend them through h. Their areas sum to B, so their prism volumes sum to **Bh**. This is a finite decomposition argument; it does not assume a volume scale law from the later similarity part.

![A cuboid is layered into unit cubes, and a triangular prism is half a corresponding cuboid along a vertical diagonal cut.](../../diagrams/measurement/04-prism-volume.svg)

*Figure 7. The cuboid count illustrates lwh. The diagonal cut illustrates the first step in the general right-prism proof. The perpendicular prism height is measured between its base planes. Schematic.*

### Worked example 2 — use the same base consistently

For the 3–4–5 right triangular prism of height 10 cm, **B = 6 cm²**, **p = 12 cm**. Thus **V = 6 × 10 = 60 cm³** and **S = 2 × 6 + 12 × 10 = 132 cm²**. Removing one triangular end from the surface count gives **126 cm²**, not a different geometric volume for the same bounded interior.

The same-looking formulas must not silently be used with a sloping edge as h in an oblique prism. This chapter proves the right-prism case; the later spatial discussion accepts a broader comparison principle explicitly.

<a id="capacity"></a>
## 8. Capacity measures the usable interior

> **Definition — capacity.** A container's capacity is the volume it can hold under the stated filling conditions. Use internal dimensions, allowing for wall thickness or unusable space when relevant. Capacity is commonly reported in litres or millilitres.

The unit relationships are **1 L = 1 dm³**, **1 mL = 1 cm³**, **1 L = 1 000 mL**, and therefore **1 m³ = 1 000 L**. These convert volume units; they do not give a mass unless a material's density is also supplied.

### Worked example 3 — an interior box

A rectangular container has **internal** dimensions 40 cm × 25 cm × 30 cm. Its capacity is **30 000 cm³ = 30 000 mL = 30 L**. Its outside dimensions would measure a different cuboid. A maximum capacity also differs from a specified partial fill.

## 9. Exercises

State the base, the perpendicular height and whether a requested area is closed or open. Use the [full solutions](../../solutions/measurement/04-solids-nets-and-prisms.md) to check reasoning as well as numbers.

1. Distinguish a polyhedron face from a curved surface. Under this book's convention, why is a cylinder not a polyhedron?
2. Give the face, edge and vertex counts for a triangular prism and a cuboid. Explain the counting method rather than relying on visible edges.
3. Find those counts for a pentagonal prism from n + 2, 3n and 2n.
4. Name all five Platonic solids, their face shapes and their numbers of faces. Does every solid with triangular faces have to be a Platonic solid?
5. Explain why six equal squares in a straight strip do not make a cube net, despite having the correct total face area.
6. Draw the valid cube net in Figure 3 on a square grid. A cube edge is 2 cm. Find its surface area and volume, explaining the different units.
7. For the 3–4–5 triangular prism with height 10 cm, list every face area and add them. Then find the area when just one triangular end is omitted.
8. A right prism has base area 15 cm², base perimeter 18 cm and height 7 cm. Find volume and closed surface area.
9. Explain why the perpendicular prism height is not generally a sloping edge length. Which case has actually been proved in this chapter?
10. A cuboid is 3 cm × 2 cm × 4 cm. Find volume and closed surface area. Explain the unit-cube layer count.
11. Convert (a) 2.5 m³ to L, (b) 3 600 cm³ to L, (c) 0.004 m³ to cm³, (d) 7 cm³ to mm³.
12. Find the capacity of the internal 40 cm × 25 cm × 30 cm box. Why can larger outside dimensions not be used for the same answer?
13. A container has maximum capacity 12 L and is filled to three-quarters of that capacity. How much is in it, and how much space remains?
14. Use Figure 5's height table to find the number of unit cubes, plan occupancy and front/right silhouette heights. Distinguish given height numbers from a plain plan view.
15. Change the front-left stack in Figure 5 from height 1 to height 2. Show that the unlabelled plan and both silhouettes remain the same, but the cube count changes. What uniqueness claim does this disprove?
16. Compare cuboids 3 × 2 × 4 and 6 × 2 × 2 in common length units. Do equal volumes force equal surface areas or congruence?
17. Explain the proof of V = Bh for a right prism by beginning with a right-triangle base and then a polygon partition. Which volume properties are used?
18. **Optional challenge — a local restriction.** Accept the spatial fact that at least three faces meet at a convex polyhedron vertex and their face angles total less than 360°. Use regular-polygon angles to show that possible pairs (sides per face, faces at a vertex) are only (3,3), (3,4), (3,5), (4,3) and (5,3). Explain why local permission alone does not construct a complete solid.

## 10. Recap and exit check

Solids require spatial conditions, not just perspective appearances. A net must fold correctly, and views can hide information. Surface area sums exposed regions in square units; volume adds occupied regions in cubic units. For right prisms, S = 2B + ph and V = Bh, with internal dimensions used for capacity.

E1. Find the volume of a cuboid 5 cm × 3 cm × 2 cm.  
E2. A closed right prism has B = 8 cm², p = 12 cm and h = 5 cm. Find its surface area.  
E3. Convert 1 500 cm³ to litres.  
E4. Does an unlabelled plan view alone give every stack height?

[Check the exit answers](../../solutions/measurement/04-solids-nets-and-prisms.md#exit-check).

[Next: cylinders, pyramids, cones and spheres](05-cylinders-pyramids-cones-and-spheres.md) · [Definitions index](../../reference/definitions.md)
