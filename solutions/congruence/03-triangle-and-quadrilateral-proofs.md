# Solutions — C03: triangle and quadrilateral proofs

[Return to the chapter](../../chapters/congruence/03-triangle-and-quadrilateral-proofs.md) · [Theorem register](../../reference/theorems.md)

## Exercises

1. **B = C = 70°.** T-C03-01 gives equal base angles opposite AB/AC. Their total is $180^\circ-40^\circ=140^\circ$, so each is 70°. The triangle sum alone would not have established their equality.
2. **AB = AC**, by the equal-angle converse. **A = 84°**, since $180-48-48=84$.
3. Equal sides give equality of their opposite angles by T-C03-01. All three angles therefore agree and their sum makes each 60°. Conversely, equality of the three angles gives the three opposite-side equalities by the same theorem's converse.
4. **ABM ≅ ACM by SSS:** AB = AC, BM = CM and AM is shared. The corresponding angles BAM/MAC agree, giving the apex bisection. AMB/AMC also agree and form a linear pair, so both are 90°. Thus AM ⟂ BC.
5. With AB ∥ CD and BC ∥ AD, alternate angles give BAC = DCA and BCA = DAC. Shared AC is included between those pairs, so **ASA gives ABC ≅ CDA**. Hence AB = CD and BC = DA. Since a rectangle is a parallelogram, this proves the equal-opposite-side fact previously accepted in F05; that equality was not a premise of the ASA proof.
6. **CD = 8 cm; DA = 5 cm. B = D = 113°, C = 67°.** Opposite lengths and angles agree; adjacent angles are supplementary. Check: $67+113+67+113=360$.
7. **AC = 12 cm, BD = 8 cm, CO = 6 cm, DO = 4 cm.** The diagonals bisect each other, so double their half-lengths. Here they are explicitly unequal; the parallelogram definition does not force equal diagonals.
8. **BAO = DCO** by alternate angles on AB ∥ CD with AC as transversal. **ABO = CDO** by alternate angles with BD as transversal. **AB = CD** from T-C03-03 is the included side pair. ASA gives ABO ≅ CDO, hence AO = CO and BO = DO.
9. Shared AC and the two given opposite-side equalities give **SSS: ABC ≅ CDA**. The corresponding equal alternate pairs BAC/DCA and BCA/DAC establish AB ∥ CD and BC ∥ AD respectively. The two proved parallel pairs meet the parallelogram definition.
10. Vertical equality at O, AO = CO and BO = DO give **SAS: AOB ≅ COD**. Corresponding alternate angles establish AB ∥ CD. Apply the same reasoning to **BOC and DOA** to obtain BC ∥ AD. One pair alone could describe a trapezium with no second parallel pair, so it would not meet the parallelogram definition.
11. Given AB ∥ CD gives BAC = DCA. With AB = CD and shared AC, **SAS: ABC ≅ CDA**. Hence BCA = DAC, proving BC ∥ AD by the alternate-angle converse. Combined with the given pair, the figure is a parallelogram.
12. The parallel pair is **AB/CD**, while the equal pair is **BC/AD**. Test (c) needs the **same** opposite pair to satisfy both conditions. A parallelogram would also require AB = CD by T-C03-03, contrary to the given unequal bases. Thus it is not a parallelogram.
13. The right angles give AB ⟂ BC and CD ⟂ BC, hence AB ∥ CD by the common-perpendicular test. They also give AD ⟂ AB and BC ⟂ AB, hence AD ∥ BC. These establish a parallelogram; its four right angles then meet F03's rectangle definition.
14. Let M be the midpoint of AC. Isosceles triangles ABC and ADC give BM ⟂ AC and DM ⟂ AC by T-C03-02, putting B/M/D on one perpendicular line. **RHS on ABM and ADM** uses equal hypotenuses AB/AD, common leg AM and right angles at M to give BM = DM. If B and D lay on the same ray from M, equal positive distances would make them the same point, contradicting the four distinct vertices. Hence M is between them and is midpoint of BD too. The bisected-diagonal test establishes a parallelogram, and its four equal sides make it a rhombus.
15. **SSS: ABC ≅ BAD**, using common AB, opposite lengths BC = AD and the given AC = BD. The corresponding adjacent angles ABC/BAD agree. They are supplementary in the given parallelogram, so each is 90°; the opposite angles are right too. Thus it is a rectangle. Without **parallelogram membership**, neither BC = AD nor the adjacent-angle supplementary rule is available from those givens.
16. **B = D = 112°, C = 68°.** AC halves A into **34° and 34°**; BD halves B into **56° and 56°**. The four diagonal intersection angles are **90°**. Parallel-line angle results supply the full vertex angles; the rhombus diagonal theorem supplies the halves and perpendicularity.
17. A parallelogram's diagonals bisect, so AO = CO. BO is shared, and AOB/COB are right. **SAS gives AOB ≅ COB**, hence AB = CB. Opposite-side equalities give CD = AB and DA = BC, so all four sides agree and it is a rhombus. **Perpendicularity alone is insufficient:** Figure 4's kite does not have both diagonals bisected and is not a parallelogram.
18. **AC = 8 units; BD = 8 units.** AC's parts are 3 and 5, so **AC is not bisected**. BD's parts are 4 and 4, so **BD is bisected** by AC. If it were a parallelogram both diagonals would bisect by T-C03-04. The unequal AC parts therefore rule that out, regardless of the equal total diagonal lengths and right-angle crossing.
19. In convex kite ABCD, **SSS gives ABC ≅ ADC** from the adjacent side equalities and common AC. Thus AC bisects A/C and B = D. With O the internal crossing, **SAS gives ABO ≅ ADO**, using AB = AD, AO shared and equal included angle halves at A. Hence BO = DO and AOB = AOD. The latter linear pair is therefore 90°/90°, proving AC is the perpendicular bisector of BD. The proof does **not** give AO = CO. Convexity supplies the internal intersection and the intended interior rays; a concave kite needs its reflex/interior choices handled separately.
20. Figure 4 has **equal perpendicular diagonals of 8 units**, yet its 3/5 split means it is not a parallelogram and hence not a square. A valid repaired statement is: **a parallelogram is a square if and only if its diagonals are equal and perpendicular**. Forward: a square is both rectangle and rhombus, giving equal and perpendicular diagonals. Reverse: within a parallelogram, equal diagonals give rectangle and perpendicular diagonals give rhombus; together these give a square. The starting-family hypothesis is essential.

<a id="exit-check"></a>
## Exit check

- **E1:** 74°, since $(180-32)/2=74$, with base equality justified by the isosceles theorem.
- **E2:** 10 cm; AO = OC = 5 cm.
- **E3:** A square, by the parallelogram diagonal test T-C03-10.
- **E4:** AC perpendicularly bisects BD. The converse bisection is not guaranteed for a general kite.
