# Solutions — A04: quadrilateral and polygon angles

[Return to the chapter](../../chapters/angles/04-quadrilateral-and-polygon-angles.md) · [Theorem register](../../reference/theorems.md)

## Exercises

1. **$x=85$**, since $360-90-85-100=85$. This uses the quadrilateral interior sum, not equal-angle assumptions.
2. **200°:** $360-40-55-65=200$. Count the **reflex interior turn** at that vertex. Its smaller outside opening is 160°, which is not the interior angle being summed.
3. **Three diagonals, four triangles, sum 720°.** For n = 6, the boundary-vertex fan uses $n-3=3$ diagonals and yields $n-2=4$ triangles. Convexity ensures those fan diagonals lie in the polygon.
4. **1260°**, since $(9-2)\times180^\circ=7\times180^\circ$. The same sum applies to a simple concave non-degenerate nine-sided polygon, using the explicitly accepted **existence of a vertex triangulation** and the proved count of n − 2 triangles. The direct fan proof does not cover a fan that passes outside a concave polygon.
5. **$x=100$**, since $540-(90+110+115+125)=100$. The readings are not equal; $540\div5=108$ would find their average, not the missing value.
6. **Interior 150°; exterior 30°.** The exterior is $360^\circ\div12$, and its supplementary interior is $180^\circ-30^\circ$. Check: the interior sum is $12\times150^\circ=1800^\circ=(12-2)\times180^\circ$.
7. **15 sides; interior 156°.** Equal exterior turns give $n=360\div24=15$. The adjacent interior is $180^\circ-24^\circ=156^\circ$.
8. **Exterior 36°; ten sides.** Subtract 144° from 180°, then $n=360\div36=10$.
9. **No.** The equal exterior turns would each be 35°, giving $n=360\div35=72/7$, not a whole number. An exact side count cannot be rounded to repair incompatible data.
10. Each angle is **90°**, since $360^\circ\div4=90^\circ$. **Regularity does not follow:** a 6 cm by 4 cm rectangle is a convex equiangular quadrilateral but lacks four equal side lengths. The regular definition needs side equality as well.
11. **B = 107°, C = 73°, D = 107°.** Co-interior sums along the two parallel side pairs give B and D as supplements of A. The quadrilateral sum gives C, or another co-interior sum does. Check: $73+107+73+107=360$.
12. **No.** The inference $n=360\div30$ would require **all** exterior turns to be 30°, not merely one of them. A triangle with interiors 150°, 10° and 20° is convex and has a 30° exterior at its 150° vertex, yet it has three sides. Its other exterior turns are 170° and 160°; all three still total 360°.
13. The interior sum is **720°**, since $5\times90^\circ+270^\circ=720^\circ$, agreeing with $(6-2)\times180^\circ$. The boundary traversal has **five turns in one sense and one in the opposite sense**. Adding their positive magnitudes gives 540°, but the net turn is $5\times90^\circ-90^\circ=360^\circ$. The polygon is concave, so the all-positive convex-turn convention cannot be applied unchanged.
14. A rhombus is a parallelogram with four equal side lengths by the [nested definition](../../chapters/foundations/03-figures-and-classification.md#rhombus). Its four given equal angles total 360°, so each is 90°. As a parallelogram with four right angles, it is a rectangle. As a rectangle with four equal sides, it is a square. The angle equality was an additional hypothesis; it was not assumed for an arbitrary rhombus.
15. With $n=8$, substitute $d=t-1$ in $3t=8+2d$ to obtain $3t=8+2t-2$, hence **t = 6** and **d = 5**. Check: $6=5+1$ and $3\times6=8+2\times5=18$. This count uses the supplied vertex triangulation; it does not assume every choice of fan works in a concave polygon.
16. The n triangles each have sum 180°, so all their angles total $n\times180^\circ$. At each polygon vertex the two neighbouring triangle sectors partition that polygon interior angle. At the additional point O, all triangle sectors fill one full turn, totalling 360°. Therefore

    $$n\times180^\circ=S_n+360^\circ,\qquad S_n=(n-2)\times180^\circ.$$

    Convexity and O's strictly interior position ensure the joins stay inside and the triangles cover the polygon without overlap in their interiors. The count differs from a boundary fan because this construction adds an **interior vertex**, whose 360° contribution must be subtracted. A boundary fan has no such extra vertex and directly gives n − 2 triangles.

<a id="exit-check"></a>
## Exit check

- **E1:** 1080°, since $(8-2)\times180^\circ=1080^\circ$.
- **E2:** Nine sides, since $360\div40=9$.
- **E3:** 215°, since $360-145=215$; this is the reflex interior angle.
- **E4:** No. Equal side lengths do not by themselves supply equal angle measures. A non-square rhombus is an example; dividing equally requires an equiangular hypothesis.
