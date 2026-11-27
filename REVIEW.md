# First complete edition: coverage and review

[Home](README.md) · [Topic roadmap](CURRICULUM.md) · [Editorial standards](AUTHORING.md)

**First edition: 24 November 2026; revised 27 November 2026.** All 48 chapters and their matching solution files are complete. The book follows a topic sequence for an older independent learner, with arithmetic and algebra bridges at first use. Grade information is supplementary.

## Coverage

| Part | Chapters | Numbered exercises or assessment questions | SVG diagrams |
| --- | --- | --- | --- |
| I — Language, objects and reasoning | 6 | 89 | 16 |
| II — Angle relationships | 4 | 64 | 12 |
| III — Congruence and constructions | 5 | 90 | 21 |
| IV — Measurement and solids | 5 | 104 | 28 |
| V — Similarity and scale | 4 | 78 | 21 |
| VI — Transformations and symmetry | 4 | 80 | 22 |
| VII — Coordinates | 5 | 112 | 30 |
| VIII — Circle geometry | 6 | 152 | 41 |
| IX — Trigonometry | 5 | 104 | 30 |
| X — Synthesis and modelling | 4 | 100 | 23 |
| **Total** | **48** | **973** | **244** |

Every numbered question has a matching answer in its chapter's solution file. Each chapter also has a diagnostic with answers and four exit-check questions with answers: **192 exit questions** in total. P04 supplies **40 cumulative assessment questions**, included in the 973, plus **four optional extension checks** with answers. The theorem register contains **174 named theorems and lemmas**, including the explicitly conditional optional Euler argument.

## Checks completed

- **Sequence and navigation:** the roadmap contains 48 unique chapter IDs, each linked to an existing chapter; its prerequisite entries point backwards in the sequence. All local Markdown links and anchors resolve. Every chapter has a corresponding solution file.
- **Answer coverage:** numbered exercise sequences match their solutions without gaps or duplicates. Exit checks have all four answer labels. The cumulative assessments and optional checks were reviewed separately.
- **References:** theorem IDs used in chapters and solutions appear in the register and in their home chapters. The register's explicit theorem-ID dependency edges are acyclic. Definitions link to explanations, and the notation and proof references cover all ten parts. Obsolete installment-status notes were reconciled.
- **Diagrams:** all 244 SVGs parse, have accessible titles and descriptions, and use the Cambria font families. Visible labels were checked for raw mathematical commands and spelled-out symbol names. Local SVG resources resolve, with no scripts or external dependencies. Diagrams were rendered and inspected during the installments; geometric checks compared supplied coordinates, lengths and angles with their claims where applicable.
- **Mathematics:** installment reviews checked proof hypotheses and dependencies, exceptional cases, units and rounding. Independent numerical and geometric checks exercised constructions, angle configurations, congruence, similarity, scale laws, transformations, coordinates, circle theorems, trigonometric identities, SSA branches, spatial projections and modelling constraints. These checks supplement the written reasoning; they are not machine verification of every proof.

The portable [book checker](tools/check_book.py) repeats the structural checks using Python 3 and its standard library. Run `python tools/check_book.py` from the book folder. It checks local files and conventions; it does not test remote source availability or prove the mathematics.

## Explicit starting facts and scope

The book distinguishes definitions, accepted foundations and proved results. The [theorem register](reference/theorems.md) records accepted Euclidean, construction, measurement and spatial facts separately from theorems. In particular, continuity and limiting facts are stated when used; Cavalieri's principle supports the later volume arguments; sphere surface area remains accepted. P04's optional Euler proof states its planar embedding and separation assumptions. No required chapter depends on an optional extension.

The [CAPS cross-reference](reference/caps-cross-reference.md) is selective. Verified entries name the particular treatment and official source location. Unverified first-introduction grades and enrichment topics remain unassigned. Completion of the textbook does not assert a comprehensive CAPS alignment.

The delivered format is Markdown with separate editable SVGs. Use a reader supporting relative links, SVG, heading links and LaTeX mathematics. A paginated print edition or interactive website would require its own layout work.

## Revision: 25 November 2026 — Cavalieri

M05 adds a detailed section-area treatment, finite slab reasoning, a sheared-prism proof, counterexamples, an optional conditional limiting proof and ten solved exercises. S04 now relates base height to apex fraction and explains its disk/annulus comparison at several levels. Four new SVGs were rendered and reviewed; focused mathematical checks and the portable book checker passed.

## Revision: 25 November 2026 — circle angles

O02 expands central/inscribed language and arc notation, and proves the interior chord-intersection half-sum. O04 proves the tangent–chord arc form and all three exterior half-difference cases, distinguishing them from polygon exterior angles. Eighteen solved exercises and four calibrated SVGs accompany the additions. The [focused expansion checks](tools/check_expansions.py) cover section profiles and generated circle configurations, including obtuse angles and major intercepted arcs; the portable book checker verifies updated coverage and references.

To repeat the focused revision checks, run `python tools/check_expansions.py` from the book folder. The checks exercise the numerical identities and actual SVG point/arc geometry; the written proofs supply the general arguments.

## Revision: 25 November 2026 — light/dark diagrams

All 244 SVGs now contain a shared, self-contained screen dark-mode stylesheet, with the original light paint attributes retained. Removing the inserted style blocks reproduces the original SVG artwork exactly; diagram geometry, labels, fonts, accessibility information and mathematical metadata are unchanged. The [comparison page](DIAGRAM-THEMES.html) shows the same files in both schemes.

Headless Microsoft Edge 158 checked all 244 files in light, dark and print modes: 41,190 computed paint values matched the palettes, and text bounds/fonts stayed unchanged. External-image tests covered light/dark parent schemes under both system preferences, automatic switching and light printing from a dark host. The static SVG rasteriser also produced identical light-mode pixels before and after the change for all 244 files. Representative diagrams with line labels, shaded areas and solids were visually inspected. These checks verify the tested renderers; other Markdown readers may need to expose their chosen colour scheme to embedded images.

Run `python tools/check_diagram_themes.py` for palette coverage and text-colour contrast checks, and `python tools/theme_diagrams.py --check` for stylesheet consistency. The [palette tool](tools/theme_diagrams.py) reapplies the shared stylesheet after diagrams are regenerated. Primary text has at least 7.21:1 contrast against the palette’s background and shaded-face colours; this palette check does not claim to assess every possible overlap of drawn objects.

## Revision: 26 November 2026 — triangle-angle labels

A03 now uses Greek symbols for angle quantities, with degree symbols on explicit numerical measures. The exterior-angle label is delta; connected-triangle unknowns are alpha, beta and gamma. The [notation guide](reference/notation.md#angle-labels-and-degree-symbols) and authoring conventions distinguish these from numerical parameters such as x in x°. Chapter equations, captions, exercises, solutions and accessible SVG descriptions were updated together. The three SVGs retain their geometric/style attributes and both colour themes. All three were rendered and inspected in light and dark modes; book, theme and triangle/polygon mathematical checks passed.

## Revision: 26 November 2026 — Greek-letter reference

The [Greek-letter table](reference/greek-letters.md) lists all 24 letters in order, with genuine Greek upper/lower-case characters, Latin transliterations and friendly English pronunciation guides. It explains selected pronunciation variants, mathematical glyph variants, final sigma, lookalikes and the distinction between a letter’s name and its locally defined meaning. University and Unicode sources support the linguistic reference. Navigation from the home page, notation guide, definitions index and A03 makes it available at first use. The alphabet order, character identities, table structure and local links were checked.

## Revision: 27 November 2026 — portable internal links

The reported links to earlier transformation entries, similarity notes and perpendicular lines targeted custom HTML IDs. The earlier source checker accepted those IDs, which did not establish compatibility with readers that ignore them. Internal links now target actual Markdown headings. The migration added 64 definition/term headings and updated 906 fragment links throughout the book, including incoming links from the definitions and theorem indexes. Legacy HTML aliases are retained where they do not duplicate heading IDs; no active book link needs them.

The checker now requires heading-based destinations, ignores fenced examples and accounts for repeated headings. Regression checks cover all three reported links with HTML anchors removed. Chapter, solution and reference body text/equations were checked against the previous revision: the migration changed headings, aliases and link targets rather than the mathematical content. The diagram files and their themes were untouched.

A separate Markdown render with every custom HTML anchor removed resolved all 1,802 local document/resource links, including 1,058 heading fragments and all 203 links in the definitions index. Browser click-and-scroll checks passed for the three reported examples and cross-file links to the point and perpendicular-line definitions. The whole-book, focused mathematical and diagram-theme checks also passed.
