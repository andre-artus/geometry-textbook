# Solutions — C02: triangle congruence criteria

[Return to the chapter](../../chapters/congruence/02-triangle-congruence-criteria.md)

## Exercises

1. **(a) Angle BAC at A. (b) Angle ABC at B.** The side included between angles A and C is **AC**. Included information joins the two given sides or vertices in the specified way.
2. **SAS**, accepted E-C1, gives **ABC ≅ DEF**. The given angle is between the known side pairs at A/D.
3. **SSS**, T-C02-01, gives **ABC ≅ DEF**. All three corresponding length pairs agree; the side labels follow one consistent vertex match.
4. **ASA** applies directly because AB/DE lies between the known A/B and D/E angles. The third angles are **63°**, since $180-46-71=63$.
5. **AAS** applies directly. First infer C/F = 63° by the triangle sum; BC/EF is then included between the known B/C and E/F angles, so **ASA** is another valid route.
6. **AC and DF are the hypotenuses**, opposite B/E. The right-angle conditions, equal hypotenuses and equal corresponding leg AB/DE meet **RHS**. Do not call AB/DE the hypotenuses merely because they were listed first.
7. AB/DE and BC/EF are the two leg pairs. Their included angles at B/E are right and therefore equal. **SAS** applies. RHS instead requires a known hypotenuse pair, which these givens do not supply.
8. **No.** Existing equilateral triangles of side 3 cm and side 6 cm have equal base-angle pairs by the SAS-based lemma; applying it to their equal sides gives all three angles equal. Their 180° sum makes each 60°. The side lengths differ, so no rigid motion makes them coincide. Equal angles alone have not fixed size.
9. Compare **BCX with BXC**. The 40° angles at C and X swap, and CX/XC is the shared included side. **ASA** yields the swapped correspondence and hence BC = BX. The larger triangle ABX has **30°, 110°, 40°**; the smaller ABC has **30°, 10°, 140°**, since BCA supplements BCX = 40°.
10. The matched sides are AB with AB and BC with BX. The known shared angle is at **A**, opposite BC/BX. The angle included between AB and BC is at **B**, not A. Therefore this is SSA. Equal opposite-side data plus that non-included angle do not meet SAS.
11. With AB = AC, compare **ABC and ACB**: the side pair AB/AC is equal, the side pair AC/AB is equal, and the included angle at A is the same non-reflex angle under reversed outside letters. **SAS** gives the B ↔ C correspondence and equal base angles. Identity ABC ≅ ABC would match B to B and C to C, giving no new equality between them.
12. If CF crosses line AB outside the base segment, A and B lie on the same side of CF. The original angle is therefore the **difference** of the two base-angle pieces, not their union. The isosceles lemmas give the same two readings at C and F, so their differences agree. If CF passes through A, **ACF is degenerate** and cannot use the lemma; the non-degenerate isosceles triangle BCF supplies the needed equality directly.
13. After placing the third vertices on opposite sides of AB, both BC and BF are perpendicular to AB at B, so ray placement makes them opposite rays of one line. Equal hypotenuses AC = AF make ACF isosceles, giving equality of its base angles at C and F. Each original triangle has a right angle at B and the common leg AB, so **AAS** finishes the proof. BC = BF was not assumed.
14. **No.** SSS is an implication about two triangles already known to exist and be non-degenerate. It establishes uniqueness up to congruence under matching side lengths; it does not establish existence for every numerical list. Construction and existence conditions need separate justification.
15. The given angles are **not included** between AB/AC and DE/DF, so the stated SAS hypothesis is absent. The data have the general **SSA** arrangement. Renaming them AAS does not create a second known angle pair; a new fact would be required.
16. It uses **SSS itself to obtain a fact needed to prove SSS**, creating a circular argument. Replace that step with **L-C02-01**, the isosceles base-angle lemma already proved from SAS. Apply it only to non-degenerate isosceles triangles, with the endpoint case handled as stated in the proof.

<a id="exit-check"></a>
## Exit check

- **E1:** Equal angles BAC and EDF, at the shared endpoints A and D.
- **E2:** Yes; AAS, obtained by inferring the third angle and applying ASA.
- **E3:** The hypotenuse.
- **E4:** No. RHS supplies a specific additional right-angle condition and has its own valid proof.
