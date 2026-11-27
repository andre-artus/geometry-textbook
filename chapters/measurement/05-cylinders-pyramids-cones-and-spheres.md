# M05 — Cylinders, pyramids, cones and spheres

[Previous: solids, nets and prisms](04-solids-nets-and-prisms.md) · [Home](../../README.md) · [Theorems](../../reference/theorems.md) · [Solutions](../../solutions/measurement/05-cylinders-pyramids-cones-and-spheres.md)

**Place in the book:** Part IV, measurement in the plane and in space.  
**Prerequisites:** [M04's spatial facts, volume model and right prisms](04-solids-nets-and-prisms.md), [circle and sector measurement](03-measuring-circles.md), and [Pythagoras](02-pythagoras-and-its-converse.md).  
**You will learn to:** distinguish height from slant height, select exposed surfaces, calculate composite volumes and capacities, and use Cavalieri's principle with its exact hypotheses, and identify which formulas are derived or accepted.

**CAPS reference:** Grade 10 includes measurement of spheres, right pyramids, right cones and composites, while revising right prisms and cylinders. This dates the specified treatment, not first recognition of these shapes. See the [source notes](../../reference/caps-cross-reference.md#solids-nets-and-spatial-measurement).

## Diagnostic — choose your route

1. Does a cone's sloping length generally equal its perpendicular height?
2. When two solids join along a full disk, is that disk necessarily exposed surface?
3. Does knowing one base area prove that two solids have equal volume?

**Answers:** no; no, the join is internal; no, their other sections or volume formulas must also be justified. If these are familiar, review the accepted comparison/measurement facts, then attempt Exercises 10–30. Section 1 contains a longer Cavalieri study; its limiting argument is optional.

<a id="solid-measurement-foundations"></a>
## 1. State the additional measurement facts

The right-prism proof used a finite partition. Curved surfaces and general pyramids require further facts; we do not describe every familiar formula as already proved from that argument.

### Cross section

> **Definition — cross-section.** A plane cross-section is the region where a cutting plane meets a solid. Its area is a two-dimensional measurement within that plane. A parallel cross-section is taken in a plane parallel to the reference base planes.

<a id="cavalieri-principle"></a>
### Cavalieri's principle

> **Accepted comparison E-V2 — Cavalieri's principle.** Suppose two ordinary bounded solids lie between parallel planes with the same height. If every plane parallel to those planes cuts equal cross-sectional areas from the two solids at the same level, they have equal volumes. Equality at only the base, or at finitely many sample cuts, is not enough.


### 1.1 What must match, and at which height?

Imagine placing both solids on the same horizontal reference plane, with their tops in a second plane a perpendicular distance $h>0$ above it. The solids can stand beside one another. A single horizontal cutting plane at height $z$ cuts both. Here **$z$ is height above the bottom plane**, with $0\le z\le h$.

### Section area profile

> **Definition — section-area profile.** Write $A(z)$ for the area of the solid's section at height $z$. Read this as “A at height z”; the brackets indicate which height supplies the area, not multiplication. The complete assignment of areas to heights is the section-area profile. An empty section has area zero.

For two solids use $A_1(z)$ and $A_2(z)$; the subscripts distinguish the solids. Cavalieri's hypothesis is

$$A_1(z)=A_2(z)\quad\text{at every corresponding height }0\le z\le h.$$

“Corresponding” means the **same distance from the aligned bottom planes**, not half-way up one solid and one-quarter up the other. The slices must be parallel to those planes. A sloping side length is not the height $h$. Cross-sections may sit in different horizontal positions and have different shapes: their **areas**, in common square units, must match. A section can even have a hole or several pieces; count its whole occupied area.

The principle gives **equal volumes**, in cubic units. It does not assert congruence, equal surface areas or identical section shapes. We use it for ordinary bounded solids with well-defined areas and volumes, including the prisms, pyramids and round solids in this book.

### 1.2 Sliding layers: an exact finite model, then a solid

Take four identical rectangular slabs, each with horizontal area $12\text{ cm}^2$ and thickness $0.5\text{ cm}$. Their total volume is exactly $4(12)(0.5)=24\text{ cm}^3$, by the [prism formula and additivity](04-solids-nets-and-prisms.md#7-right-prism-surface-area-and-volume). Sliding slabs horizontally without overlaps of their interiors does not change any slab's volume. The stack may lean sideways in steps while keeping its volume.

This is an exact argument about finitely many solid slabs. A sloping solid has continuously changing slice positions; it is not literally a finite stack of those slabs. Cavalieri supplies the extension to all levels.

<a id="sheared-prism"></a>
### Theorem T-M05-04 — horizontally sheared prism volume

Start with a right rectangular prism of base sides $a,b>0$ and perpendicular height $h>0$. At height $z$, move the whole horizontal rectangle sideways by distance $sz/h$, where $s\ge0$ is the chosen total top displacement, without changing its size or turning it out of its horizontal plane. The resulting solid is a **sheared prism**; when $s>0$ in this direction it is oblique.

**Proof:** at every height its section is still an $a$ by $b$ rectangle, only translated sideways. Translation preserves area, so both it and the original prism have profile $A(z)=ab$. Their heights are both $h$. Accepted E-V2 gives equal volumes; the right-prism formula gives **$V=abh$**. We did not treat the sideways shear as a rigid motion of the whole solid.

![A right prism and a horizontally sheared prism have equal rectangular sections at every common height.](../../diagrams/measurement/05-cavalieri-shear.svg)

*Figure C1. Both bases are 3 cm by 4 cm and both perpendicular heights are 5 cm, so both volumes are 60 cm³. The highlighted horizontal sections have area 12 cm². Perspective views; the drawn polygons are not planar area measurements.*

### 1.3 Equal section areas do not require equal section shapes

Compare a radius-2 right circular cylinder with a right rectangular prism whose base sides are 4 and $\pi$, all dimensions in centimetres, and whose height is 5 cm. At **every** height the cylinder section is a disk of area $\pi(2)^2=4\pi\text{ cm}^2$. The prism section is a rectangle of area $4\pi\text{ cm}^2$. Cavalieri gives equal volumes, so the cylinder has the prism's volume **$20\pi\text{ cm}^3$**. This derives that cylinder volume without using the cylinder formula as a premise.

![A disk of radius two and a four-by-pi rectangle have equal areas but different shapes.](../../diagrams/measurement/05-cavalieri-equal-area.svg)

*Figure C2. These are horizontal sections, drawn at a common planar scale, not front views of the solids. Matching area is enough; a disk need not be congruent to a rectangle.*

Their closed surface areas need not agree. After Section 2, check that they are $28\pi\text{ cm}^2$ for the cylinder and $(40+18\pi)\text{ cm}^2$ for the prism. Volume equality has supplied no surface-area equality.

### 1.4 What the principle does not allow

**Matching only the bases fails.** A cylinder and a cone can share base area and height but have different intermediate sections. A cone narrows; a cylinder does not. Their equal base is one matching level, not all levels.

**Matching a few samples fails too.** Start with a 2 cm by 2 cm by 4 cm cuboid. Attach a rectangular bulge, 1 cm wide, 2 cm deep and 0.5 cm high, to one side between heights 1 cm and 1.5 cm. Its interior does not overlap the original cuboid. The new solid and old cuboid have matching area $4\text{ cm}^2$ at heights 0, 2 and 4 cm. Between heights 1 and 1.5 cm, however, the new section area is $6\text{ cm}^2$. Its extra volume is $1(2)(0.5)=1\text{ cm}^3$: the volumes are 17 and 16 cm³, despite all three sample matches. Any finite collection of sample levels leaves an interval in which a similar bulge could be placed.

![Two solids match at three sampled heights, while one has an extra side bulge between the samples.](../../diagrams/measurement/05-cavalieri-sampling.svg)

*Figure C3. True front profiles; both solids have constant 2 cm depth perpendicular to the page. Dashed sample heights miss the added material. The profile alone is not a cross-sectional area; the supplied depth completes it.*

**The converse fails.** Equal volume does not force matching profiles. For a concrete example, take two 4 cm-high stepped solids. In the first, the lower 2 cm is a prism of section area 6 cm² and the upper 2 cm a prism of section area 2 cm². Reverse those two pieces vertically to make the second solid. Each volume is $6(2)+2(2)=16\text{ cm}^3$, but at height 1 cm their areas are 6 and 2 cm². Cavalieri's condition is **sufficient**, not necessary, for equal volume.

### 1.5 Optional: why thin-layer reasoning becomes exact

A plane section has no thickness and contributes no three-dimensional volume by itself. We do not prove Cavalieri by adding a finite number of zero-thickness plane regions, nor by declaring a curved layer to be an exact prism.

Divide the height into $n$ equal intervals, each of thickness $\Delta z=h/n$; read $\Delta$ (“delta”) as a change or interval width. Choose a sample height $z_i$ in interval $i$. A constant-area prism approximation to that layer has volume $A(z_i)\Delta z$. Add these approximations:

$$S_n=A(z_1)\Delta z+A(z_2)\Delta z+\cdots+A(z_n)\Delta z
=\sum_{i=1}^{n}A(z_i)\Delta z.$$

The symbol $\sum$ (“sigma”) means add the listed terms, with $i$ taking the integers 1 through $n$. The subscript in $S_n$ records the number of intervals. Each term has units area × height, hence volume.

![A changing layer is compared with a constant-area prism approximation; refining the height intervals improves the volume sums.](../../diagrams/measurement/05-cavalieri-layers.svg)

*Figure C4. A section has area; a layer has thickness and volume. For a varying solid, one sampled area times the layer thickness is generally an approximation. The profile is schematic.*

> **Accepted limiting fact E-V2L — optional foundation for the slicing argument.** For the ordinary solids considered here, with bounded piecewise-continuous section-area profiles, these sums approach the solid's volume as the interval thickness tends to zero, independently of the sample choices. “Piecewise-continuous” permits a profile continuous on each of finitely many height intervals, with finite jumps at their joins. This convergence is an additional fact from volume theory/calculus, not a consequence of finite additivity alone.

**Conditional proof of Cavalieri from E-V2L:** use exactly the same intervals and sample heights for both solids. If $A_1(z)=A_2(z)$ at every level, every term in the first sum equals its counterpart in the second sum. The sums therefore agree for **every $n$**. By E-V2L each sequence approaches its solid's volume; equal sequences have the same limit, so the volumes are equal. The only infinite-step assertion used here was stated explicitly in E-V2L. On the main route, E-V2 remains an accepted comparison; this argument explains one way a later course justifies it.

For a calculus treatment of the slicing limit, see [OpenStax, Calculus Volume 1, §6.2](https://openstax.org/books/calculus-volume-1/pages/6-2-determining-volumes-by-slicing). Calculus is not a prerequisite for the applications here.

### 1.6 Where the later proofs use it

After similarity, [S04's pyramid/cone sections](../similarity/04-length-area-and-volume-scale.md#5-proving-the-pyramid-and-cone-volume-factor) prove that equal base area and height give **the same entire section-area profile within that family**. This supplies the missing all-level hypothesis; equal bases alone did not do so. [S04's ball proof](../similarity/04-length-area-and-volume-scale.md#6-proving-ball-volume-by-matching-every-section) compares disk sections with annular sections. The holes and outer shapes differ, but their areas agree at every height. Those proofs use Cavalieri; they do not prove it by using the volume formulas it is meant to establish.

> **Accepted volume fact E-V3 — pyramids and cones.** A pyramid with base area B and perpendicular height h has volume Bh/3. A cone with disk base area B and perpendicular height h also has volume Bh/3. The general one-third factor is accepted here; it is not proved just by drawing one pyramid in a prism. Similarity later explains cross-section scaling, but is not silently used as an earlier prerequisite.

**Later proof:** [S04, T-S04-04](../similarity/04-length-area-and-volume-scale.md#theorem-t-s04-04--pyramid-and-cone-volume-bh3) now derives both formulas from section-area scaling, a three-tetrahedron prism partition and accepted Cavalieri. Read it after similarity; M05's first reading may use the explicit acceptance above.

> **Accepted surface facts E-SM1.** Cutting a right circular cylinder along a joining straight line allows its lateral surface to unroll into a rectangle without stretching. A right circular cone's lateral surface similarly develops into a circular sector. These developments preserve surface area, and the sector's joining arc equals the cone base circumference.

### Surface development

> **Definition — surface development.** A surface development is a flat layout of pieces obtained by cutting and flattening the surface without stretching, where that is possible. A cylinder or cone development can include curved-boundary pieces; it is not a polygonal net of a polyhedron. Flat base disks are shown separately.

The sphere's two measurement formulas will be stated as accepted facts in Section 5. All these statements supplement [M04's volume model](04-solids-nets-and-prisms.md#6-cubic-units-and-a-volume-model); they are not conclusions from approximate physical paper models.

<a id="cylinder"></a>
## 2. Right circular cylinders

> **Definition — right circular cylinder.** A right circular cylinder has two equal disk bases in parallel planes and a circular lateral surface joining corresponding boundary points along lines perpendicular to the bases. Its axis joins the base centres; the positive height h is the perpendicular separation and the positive base radius is r.

Unless stated otherwise, “cylinder” in this chapter means this right circular case. It has no polyhedron faces or straight polyhedron edges under our earlier terminology.

### Theorem T-M05-01 — cylinder volume and surface area, with the stated accepted facts

Every section parallel to a base is a disk of area **B = πr²**. Compare with a right prism of the same base area and height: each of its corresponding sections also has area B. By **E-V2**, their volumes agree, so

$$V=Bh=\pi r^2h.$$

By **E-SM1**, the unrolled lateral rectangle has height h and width the base circumference 2πr, giving lateral area **2πrh**. A closed cylinder adds both disk bases:

$$S=2\pi rh+2\pi r^2.$$

![A cylinder is compared with its surface development: a rectangle of width 2 pi r and height h, with two disk bases.](../../diagrams/measurement/05-cylinder-development.svg)

*Figure 1. The development displays surface pieces, not a polygonal net of a polyhedron. The rectangle width is circumference, not diameter. Circle drawings need not fit a common physical scale in this schematic.*

### Worked example 1 — closed and open versions

For r = 3 cm and h = 10 cm, **V = 90π cm³ ≈ 282.74 cm³**. Lateral area is **60π cm²**, and each base is **9π cm²**. Thus closed surface area is **78π cm²**, while omitting one base gives **69π cm²**. The bounded interior's maximum volume is unchanged by deciding not to count a lid.

For an interior radius 0.5 m and height 1.2 m, capacity is **0.3π m³ = 300π L ≈ 942.48 L**. Wall thickness would matter if only outside dimensions were supplied.

<a id="pyramid"></a>
## 3. Pyramids: face heights and perpendicular height

> **Definition — pyramid.** A pyramid has a polygonal base and triangular lateral faces meeting at one apex outside the base plane. Its height is the perpendicular distance from apex to base plane. A right regular pyramid has a regular polygon base with the apex directly above its centre.

> **Definition — slant height of a right regular pyramid.** Its slant height l is the altitude of a triangular lateral face, from apex to the midpoint of the corresponding base side. It is not the lateral edge from apex to a base vertex.

For a general pyramid, lateral faces may have different altitudes; sum their individual triangle areas. In the right regular case all these face heights are the same l.

### Theorem T-M05-02 — right regular pyramid surface area is B + pl/2

If the base perimeter is p, the sum of lateral triangle areas is one-half × l × the sum of base-side lengths, giving **pl/2** by M01. A closed pyramid adds base area B:

$$S=B+\frac12pl.$$

Its volume, by **accepted E-V3**, is **V = Bh/3**. The different letters h/l matter: use perpendicular height for volume and the triangular-face altitude for lateral area.

![A right square pyramid is paired with its apex-centre-side-midpoint section, showing perpendicular height 4, half-side 3 and slant height 5.](../../diagrams/measurement/05-pyramid-heights.svg)

*Figure 2. The base side is 6. The section through apex, base centre and side midpoint is a right triangle with legs 4/3. The 5-unit segment lies in a lateral face and is its altitude. The lateral edge goes to a corner instead. Schematic.*

### Worked example 2 — a right square pyramid

With base side 6 cm and height 4 cm, the base centre-to-side-midpoint distance is 3 cm. Pythagoras in that section gives **l = √(4² + 3²) = 5 cm**. Then **B = 36 cm²**, **p = 24 cm**, so **S = 36 + 24 × 5 / 2 = 96 cm²** and **V = 36 × 4 / 3 = 48 cm³**.

The calculation derives the required slant height and sums face areas. It uses, rather than proves, the accepted one-third volume factor.

<a id="cone"></a>
## 4. Right circular cones and their sector developments

> **Definitions — right circular cone and slant height.** A right circular cone has a disk base and an apex directly above its centre, joined to its circumference by straight generators. Its perpendicular height is h. Its slant height l is the common length from apex to a base-circle point. The radius r, height h and slant height l are positive.

In a section through the axis, half the section is a right triangle, so **l² = r² + h²** by Pythagoras. In particular l > r when h > 0.

### Theorem T-M05-03 — cone lateral area is πrl; closed area is πrl + πr²

By E-SM1 the lateral development is a sector of radius **l**, with arc length **L = 2πr**. M03's degree-fraction formulas give sector area **Ll/2**: substituting L = (θ/360)2πl into that expression gives exactly (θ/360)πl². Therefore the cone lateral area is **(2πr)l/2 = πrl**. Add its disk base for the closed total.

![A cone section has perpendicular legs r and h and hypotenuse l; its lateral surface develops into a sector of radius l and arc length 2 pi r.](../../diagrams/measurement/05-cone-development.svg)

*Figure 3. A cone of radius 3 and height 4 has slant height 5. Its development is a 216° sector of radius 5, because its arc must have length 6π. The sector radius is not the base radius. Schematic.*

The development's degree reading is **θ = 360r/l**, from its arc fraction. This is strictly between 0 and 360 for a non-degenerate cone. Its volume is **V = πr²h/3** by accepted E-V3.

**Example:** for r = 3 cm, h = 4 cm, **l = 5 cm**. Lateral area is **15π cm²**, closed area **24π cm² ≈ 75.40 cm²**, volume **12π cm³ ≈ 37.70 cm³**. Using 5 instead of 4 in the volume formula would substitute the wrong height.

<a id="sphere-ball"></a>
## 5. Spheres, balls and hemispheres

> **Definitions — sphere, ball and hemisphere.** A sphere is the surface of points at a fixed positive distance r from a centre in space. The ball includes that surface and its interior. A plane through the centre divides the ball into congruent half-balls; each has a curved hemispherical surface and a flat disk base.

Ordinary phrases such as “volume of a sphere” mean the enclosed ball volume. State whether a hemisphere question asks for curved area alone or the complete boundary of a half-ball. A sphere has no flat polygonal faces or polyhedron edges.

> **Accepted sphere formulas E-SM2.** A radius-r sphere has surface area **S = 4πr²**, and its enclosed ball has volume **V = 4πr³/3**. We accept these formulas here. No finite flat net or outline drawing is presented as their proof.

**Later proof:** [S04, T-S04-05](../similarity/04-length-area-and-volume-scale.md#6-proving-ball-volume-by-matching-every-section) now proves the **ball volume** by Cavalieri after proving cone volume. The sphere's **surface area remains accepted**; the volume comparison does not establish it.

Reflection symmetry and finite additivity give half the ball volume, **2πr³/3**. The hemispherical curved area is **2πr²**; adding its exposed disk base gives complete half-ball surface area **3πr²**.

![A sphere and a half-ball distinguish the curved hemispherical surface from its flat circular base.](../../diagrams/measurement/05-sphere-hemisphere.svg)

*Figure 4. A sphere's outline is a drawing of its surface, not a flat disk with the same area. The half-ball's disk base is an extra exposed surface when it stands alone. Schematic.*

For r = 2 cm, the full sphere area is **16π cm²**, ball volume **32π/3 cm³**, half-ball volume **16π/3 cm³**, and complete half-ball area **12π cm²**.

<a id="composite-solids"></a>
## 6. Composite solids: volume and exposed surfaces

### Worked example 3 — a cylinder with a hemispherical top

A solid has common radius 2 cm, cylindrical height 5 cm, and a hemispherical top. The complete height is **5 + 2 = 7 cm**. The parts meet along a full disk and their interiors do not overlap.

Volume adds:

$$V=\left(\pi\times2^2\times5+\frac23\pi\times2^3\right)\text{ cm}^3=\frac{76\pi}{3}\text{ cm}^3\approx79.59\text{ cm}^3.$$

The exposed surface includes cylinder lateral area, its bottom disk and the hemisphere's curved area:

$$S=\left(2\pi\times2\times5+\pi\times2^2+2\pi\times2^2\right)\text{ cm}^2=32\pi\text{ cm}^2\approx100.53\text{ cm}^2.$$

![A cylinder of height 5 and radius 2 has a hemispherical top; the common disk is an internal join and the total height is 7.](../../diagrams/measurement/05-composite-solid.svg)

*Figure 5. The cylinder height is 5, not the whole 7. The shared disk is internal and contributes no exposed surface area. Bottom disk, curved wall and curved dome are counted once each. Schematic.*

### Worked example 4 — material in a hollow pipe

A straight hollow cylinder has outer radius 3 cm, inner radius 2 cm and length 10 cm, open through both ends. Its material volume is **π(3² − 2²) × 10 = 50π cm³**. If all material surfaces are exposed, count outer curved area **60π**, inner curved area **40π**, and two annular end areas totalling **10π**, giving **110π cm²**. The bore is empty; an end ring is not a full disk.

## 7. Formula roles and checking conditions

| Object | Volume | Closed exposed surface area | Status here |
| --- | --- | --- | --- |
| Right cylinder | πr²h | 2πrh + 2πr² | Volume derived using accepted E-V2; lateral development uses E-SM1. |
| Right regular pyramid | Bh/3 | B + pl/2 | Volume accepted E-V3; face-area sum derived. |
| Right circular cone | πr²h/3 | πrl + πr² | Volume accepted E-V3; lateral sector derivation uses E-SM1. |
| Sphere/ball | 4πr³/3 | 4πr² | Both accepted E-SM2. |
| Standalone half-ball | 2πr³/3 | 3πr² | Symmetry and exposed base, using E-SM2. |

Check radii versus diameters, perpendicular versus slant heights, units, positive dimensions and the actual exposed boundary. A model may specify an ideal thin wall; otherwise interior capacity cannot automatically be read from outside measurements. Volume and surface-area scale laws are proved later in S04 rather than assumed as a new shortcut here.

## 8. Exercises

Give exact expressions first; use π and retain roots until rounding is requested. State accepted facts when your argument needs them. [Full solutions](../../solutions/measurement/05-cylinders-pyramids-cones-and-spheres.md) list exposed surfaces and proof dependencies.

1. Distinguish the shapes and relevant surfaces of a right cylinder, right regular pyramid, right circular cone and sphere. Which are polyhedra?
2. A cylinder has radius 3 cm and height 10 cm. Find volume, lateral area, closed area and area with one base omitted.
3. A cylindrical container has interior radius 0.5 m and height 1.2 m. Find capacity exactly in litres and to two decimal places.
4. Explain why the rectangle in a cylinder's lateral development has width 2πr rather than 2r. What is the seam's role before cutting?
5. A cone has radius 3 cm and perpendicular height 4 cm. Find slant height, lateral area, closed area, volume and the development sector's angle.
6. A cone has radius 3 cm and slant height 5 cm. Find its perpendicular height before calculating volume. Why is π × 3² × 5 / 3 the wrong volume?
7. A right square pyramid has base side 6 cm and perpendicular height 4 cm. Find face slant height, closed surface area and volume.
8. A pyramid's lateral faces have different altitudes. Explain why one common l in pl/2 is unjustified and give the correct general area method.
9. Compare a right prism and pyramid with common base area B and height h. Then compare a cylinder and cone with the same r/h. What are the volume ratios, and which accepted fact supplies the one-third factor?
10. Find a radius-2 sphere's surface area and enclosed ball volume, using centimetres.
11. For a radius-2 standalone half-ball, find curved area, complete boundary area and volume. Identify the extra planar piece in the boundary.
12. Find the volume and exposed area of Figure 5's cylinder-plus-hemisphere solid. List every included piece and every omitted join.
13. The same kind of solid has overall height 7 cm and radius 2 cm. Determine its cylindrical height before using the formulas. Explain the error in substituting h = 7 for the cylinder.
14. For the open-through pipe of outer radius 3 cm, inner radius 2 cm and length 10 cm, find material volume and all exposed area. Why are the end surfaces annuli?
15. Explain the surface-area difference between a standalone half-ball and the same hemisphere joined to a matching cylinder. Does its volume contribution change?
16. State Cavalieri's principle. Why does equal base area and height alone not prove that a cylinder and a cone have equal volume?
17. Separate the formulas derived here from their accepted supporting facts: cylinder volume, cylinder lateral area, pyramid volume, cone lateral area and sphere area/volume.
18. A cylinder has radius 20 cm and height 1 m. Find volume in litres exactly and to two decimal places, showing a common-unit calculation.
19. A radius-3 sphere has area 36π cm² and volume 36π cm³. Explain why the matching numerical coefficients do not make those measurements the same quantity.
20. **Optional challenge — reverse a development.** A sector of radius 10 cm and angle 144° forms a cone's lateral development. Find the cone's base radius, perpendicular height exactly, and closed surface area. Explain why the sector radius is the slant height and why a positive height exists.


21. **Cavalieri conditions.** In your own words, explain “same height”, “parallel sections”, “corresponding level” and “equal areas”. Must the sections be congruent? Must the solids have equal surface areas?
22. A right prism has a 3 cm by 4 cm base and height 5 cm. Its horizontal sections are shifted sideways so that the top displacement is 2.5 cm. Find its volume, and state why the sloping side length is not the height used.
23. A radius-3 right cylinder and a right prism with base sides 3 cm and $3\pi$ cm both have height 7 cm. Derive the cylinder's volume by comparison with the prism; do not begin with the cylinder formula.
24. In Figure C3 find (a) each area at height 2 cm, (b) each area at height 1.25 cm, (c) each whole volume. Explain why the three sample matches do not justify Cavalieri.
25. **Counterexample to the converse.** Calculate the volumes and the areas at height 1 cm of the two reversed stepped solids in Section 1.4. Which implication is disproved?
26. A solid has perpendicular height 8 cm and section area $15\text{ cm}^2$ at every parallel level. Prove its volume by comparing it with a right prism. What if only its bottom and top areas are given as $15\text{ cm}^2$?
27. A 6 cm-high solid is approximated by three layers of thickness 2 cm. Their chosen section areas are 4, 9 and 16 cm². Calculate the layer sum. May it be reported as the exact volume without further information? Explain.
28. **Explain the limiting proof.** If the profiles agree at every height, why do the two sampled sums agree for any number of intervals? Which accepted fact is still needed to identify their common limit as volume?
29. **Error analysis.** A learner compares two solids at the same fractions of their heights. The heights are 4 cm and 8 cm, and every section in both solids has area 6 cm². Find the two volumes and explain the failed Cavalieri hypothesis.
30. **Optional challenge — finite slabs and boundaries.** A stack consists of 100 equal slabs, each with horizontal area 10 cm² and thickness 0.2 cm. Find its volume before and after the slabs slide sideways without interior overlaps. At a shared boundary height, can the section of a stepped stack include parts of two offset slab faces? Explain why the finite additivity proof still works, even though a careless claim that every boundary section has area 10 cm² might fail.

## 9. Recap and exit check

Cavalieri compares complete section-area profiles at common heights; a finite set of samples is insufficient, and its converse fails. Finite flat-face sums, accepted spatial comparisons, developable-surface facts and accepted sphere formulas have distinct roles. Volume uses perpendicular height; cone and regular-pyramid lateral area use slant height. Composite volumes add or subtract occupied regions, while surface area counts only the exposed pieces specified.

E1. Find the volume of a cylinder with radius 2 cm and height 3 cm.  
E2. Find the volume of a cone with those same dimensions.  
E3. A hemisphere is joined to a matching cylinder. Is their common disk exposed?  
E4. Have this chapter's sphere formulas been proved from a flat net?

[Check the exit answers](../../solutions/measurement/05-cylinders-pyramids-cones-and-spheres.md#exit-check).

[Next: similarity and enlargement](../similarity/01-similarity-and-enlargement.md). This begins Part V; see the [roadmap](../../CURRICULUM.md).
