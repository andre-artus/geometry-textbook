# Writing and diagram conventions

[Home](README.md) · [Roadmap](CURRICULUM.md) · [Chapter template](templates/chapter-template.md)

## Language and lesson structure

Write for an older student studying independently. Address the reader directly in plain English, with a mature tone and concise introductions to familiar material. Explain an idea before compressing it into symbols. Do not infer mathematical fluency from age: supply targeted refreshers, full worked examples and complete solutions. Use metric units, a decimal point, and spaces between values and units: 5 cm, 12 cm². Explain decimal commas as an alternative notation when decimals first appear.

Organise chapters, solutions and diagrams by topic, using identifiers from the roadmap. Use the chapter template as a guide, adjusting section length to the chapter. Put substantial answers in a matching file under `solutions/`. Include a short diagnostic and its answers, plus directions for moving quickly through familiar material. Number exercises consistently; give multi-part answers the same labels as their questions.

## CAPS reference notes

Keep curriculum information subordinate to the topic sequence. Follow the [CAPS cross-reference](reference/caps-cross-reference.md): use the first introduction of the specific concept or skill, with its level of treatment and an official source location. Distinguish recognition or application from formal proof. A chapter spanning several concepts may need several notes. Do not infer a first-introduction grade from its position in this book, a later revision entry or a textbook's year label. Until checked, say that a mapping is unverified or omit its grade. Mark enrichment separately where appropriate.

An exercise labelled **Explain** requires a reason. An exercise labelled **Prove** requires an argument valid for all the stated cases. Challenges may stretch the learner, but their solutions may not secretly require untaught theorems.

## Definitions and links

Give the first full explanation a descriptive Markdown heading and link to its generated heading ID:

```markdown
### Line segment

> **Definition — line segment.** The part of a line between two endpoints,
> including both endpoints, is a line segment.
```

Highlight an important later occurrence as `**[line segment](relative-path.md#line-segment)**`. Link the first substantial occurrence in a section, then avoid making every sentence visually busy. Add the term to the definitions index with a link to its heading. Use the same heading-based targets for local links and links from other files. Custom HTML IDs may be retained as legacy aliases, but active book links must not depend on them: some readers strip or do not recognise those IDs. The book checker requires a real Markdown heading, ignores fenced examples, and disambiguates repeated headings. Changing a heading also changes its target and requires updating incoming links. Do not move its home without updating incoming links.

Points, lines and planes are primitive objects in the eventual axiomatic treatment. Describe them intuitively at first and mark that distinction honestly. A glossary must not pretend that all mathematical objects can be defined using earlier ones.

Choose inclusive classifications: a square is a rectangle and a rhombus; an equilateral triangle is isosceles. When introduced, define a kite using two pairs of equal adjacent sides, allowing rhombi as special cases. Use **trapezium** for a quadrilateral with at least one pair of parallel sides and explain the alternative name **trapezoid** and the competing exactly-one-pair convention. Keep those choices consistent in exercises and answers.

## Notation

Use `$...$` for inline mathematics and `$$...$$` for displayed mathematics. Read new notation in words. Use $\overline{AB}$ for the segment and $AB$ for its length; use $\overrightarrow{AB}$ and $\overleftrightarrow{AB}$ when the object matters. Explain common school alternatives, such as using AB for either a segment or its length when context is clear.

Introduce point labels before angle notation; state the vertex of $\angle ABC$. Explain the distinction between an angle and its measure before relying on abbreviated angle equations. Define congruence, similarity and implication symbols at first use rather than assuming the learner knows them. Update the notation guide only for symbols already taught.

For symbolic angle measures, prefer Greek labels such as $\alpha,\beta,\gamma,\delta$ without an appended degree symbol; write $\alpha=60^\circ$ and $\alpha+\beta+\gamma=180^\circ$. Keep upper-case Latin point labels distinct. A Latin letter explicitly defined as a numerical parameter retains degree expressions such as $x^\circ$ or $(2x+10)^\circ$. State local meanings, apply them consistently in diagrams, equations and solutions, and follow the [angle-label convention](reference/notation.md#angle-labels-and-degree-symbols). Reusing Greek letters in separate figures is allowed when their meanings are local. At first substantial use, give the letter’s name and link the [Greek-letter reference](reference/greek-letters.md) when useful. Distinguish a Latin transliteration from the English pronunciation of a letter name; neither fixes the symbol’s mathematical meaning.

## Reasoning and proof

Keep a visible distinction between **definition**, **accepted foundation**, **investigation**, **conjecture**, **theorem**, **proof** and **counterexample**. Establish the terms as the reader needs them. Use short, precise arguments from the beginning; introduce formal language progressively and explain what it contributes.

Record dependencies before writing a proof. State the accepted Euclidean parallel-line and congruence foundations before their first use, even though the later foundations chapter revisits them more formally. Where a proof is deferred, name that fact explicitly and do not describe the result as already proved. Mark advanced formulas accepted without proof.

Give theorem statements their hypotheses, conclusions, stable anchors and links to proofs. Add a theorem register when the first theorem chapter is written. When using a theorem later, link to its statement and check that its hypotheses hold. Theorem and converse need separate justifications.

## SVG diagrams

- Store each SVG separately under the chapter's topic directory in `diagrams/`. Use meaningful numbered filenames.
- Set a `viewBox`, an explicit white background as the light-mode fallback, `role="img"`, and linked `title` and `desc` elements. Include useful Markdown alt text and a caption.
- Use readable labels, clear line weights, high contrast and generous space. Colour may reinforce meaning; line patterns, labels or marks must carry it without colour.
- Embed the shared light/dark palette with `python tools/theme_diagrams.py` after creating or regenerating diagrams. It adds a self-contained `prefers-color-scheme` stylesheet while preserving every original paint attribute, label, font and geometric value. The palette lives in [tools/theme_diagrams.py](tools/theme_diagrams.py); add a deliberate dark counterpart there when introducing a new colour. Avoid automatic colour inversion.
- Keep dark overrides inside `@media screen and (prefers-color-scheme: dark)`. Printing retains the original light palette. Viewers that ignore the stylesheet retain the light fallback. Run `python tools/theme_diagrams.py --check` and `python tools/check_diagram_themes.py`, and inspect the [theme comparison](DIAGRAM-THEMES.html) in a browser. The book checker also rejects missing or stale theme styles.
- Set ordinary diagram text, point labels, measurements and headings in `Cambria, Cambria Math, STIX Two Text, DejaVu Serif, serif`. Cambria is the preferred family; the fallbacks cover other readers. The installed Cambria regular and bold fonts include subscript digits ₀–₉ and the subscript letters used here, so indexed labels such as A₁ and Xᵢ keep a consistent appearance. Check rendered subscripts whenever changing fonts; do not substitute normal-height digits for indices.
- Match mathematical symbols to the chapter text: use the actual character ℓ for `$\ell$`, and α, β, γ for the corresponding Greek letters. SVG text does not interpret LaTeX. Keep spoken names such as “ell” in pronunciation explanations or accessible descriptions, rather than substituting them for visible symbol labels. Check the rendered glyphs in the diagram font.
- Set line labels in conventional mathematical lettering: looped ℓ with mathematical italic 𝑘, 𝑡, 𝑝 and 𝑞, using `Cambria Math, STIX Two Math, DejaVu Serif, serif`. Use the same glyphs in diagram equations containing those labels. Keep explanatory sentences and numerical measurements in the ordinary diagram font. The approved comparison is a looped ell with mathematical italic lowercase variables, not script versions of every letter.
- Use arrowheads for continuation of lines/rays, dots for specified points, matching ticks for equal lengths, matching arrow marks for parallelism, a square for a right angle and arcs for specified angles. Explain each convention when first introduced.
- State whether the drawing is to scale. Even a scale drawing gives measurement evidence rather than a theorem proof. If measurement is required, supply a scale bar or grid and account for display/print resizing.
- Check that every claimed equality or right angle is stated or marked. Perspective does not establish a length or angle in a solid.
- For solids, distinguish a perspective model, an orthographic view, a true planar section and a flat net/development. Mark hidden edges consistently. A height table is extra data, not automatically an ordinary plan view. Count internal joins separately from exposed surfaces and do not let a drawing imply a curved-surface development is a flat polygonal net.
- Keep the SVG self-contained, without scripts, remote fonts or external images. Prefer standard fonts and basic SVG shapes.

## Review before delivery

Check the mathematics, prerequisites, solution coverage, links, anchors and diagram labels. Inspect rendered diagrams at reading size. Read the chapter as a learner who has only the stated prerequisites. Update the roadmap status only when the chapter and its answers meet the project standard.

## Reader colour-scheme integration

The chapter images remain ordinary external SVG images. Browsers can pass the embedding element’s `color-scheme` into the SVG’s `prefers-color-scheme` query; a reader that uses its own theme switch should set `color-scheme: light` or `dark` on the relevant page/image container. A dark background by itself does not communicate that choice. Standalone SVGs can follow the browser/system preference. This behaviour is specified in [CSS Color Adjustment](https://drafts.csswg.org/css-color-adjust/#color-scheme-prop) and illustrated in [MDN’s embedded SVG example](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@media/prefers-color-scheme#embedded_elements).

The implementation uses a media query rather than requiring `light-dark()` or CSS custom properties. Literal light colours remain available to simpler SVG renderers. Raster exports capture whichever palette the exporting tool renders; they cannot switch themes afterwards. No scripts, remote stylesheets or external fonts are added to the diagrams.

## Checking internal navigation

Run `python tools/check_book.py` and `python tools/test_markdown_links.py` after changing headings or links. Heading targets follow common [GitHub-style section links](https://docs.github.com/en/get-started/writing-on-github/getting-started-with-writing-and-formatting-on-github/basic-writing-and-formatting-syntax#section-links): lower case, punctuation removed, spaces replaced by hyphens, and numbered suffixes for duplicate IDs. The checker deliberately rejects a destination provided only by an HTML anchor. Rendered navigation should also work with custom HTML anchors removed.

## Project styling and LaTeX macros (`rubrikator`)

When the textbook folder is opened in `rubrikator`, each Markdown document automatically loads the nearest `rubrikator.css` and `macros.tex` walking up to the project root (no YAML front matter is required, keeping every chapter and solution compatible with `tools/check_book.py`):

- [rubrikator.css](rubrikator.css) and [macros.tex](macros.tex) style chapters, reference guides and root pages with the textbook's light/dark navy-blue palette (matching [tools/theme_diagrams.py](tools/theme_diagrams.py)) and blue `\boxed{...}` highlights.
- [solutions/rubrikator.css](solutions/rubrikator.css) and [solutions/macros.tex](solutions/macros.tex) style all files under `solutions/` with a distinct sage/emerald answer-key theme (including emerald math ink and emerald `\boxed{...}` highlights) so solutions are immediately distinguishable from chapters in both light and dark mode.
- Both macro files share geometry helpers (`\seg`, `\ray`, `\lineab`, `\mang`, `\tri`, `\degval`, `\unit`, `\ans`, `\reason`) alongside `\boxed{...}`. Prefer standard LaTeX (`\boxed{...}`) in prose that should also render cleanly on GitHub.
