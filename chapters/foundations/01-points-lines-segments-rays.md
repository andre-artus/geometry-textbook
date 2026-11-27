# F01 — Points, lines, segments and rays

[Home](../../README.md) · [Roadmap](../../CURRICULUM.md) · [Definitions](../../reference/definitions.md) · [Solutions](../../solutions/foundations/01-points-lines-segments-rays.md)

**Place in the book:** Part I, language, objects and reasoning; chapter F01.  
**Prerequisites:** no prior formal geometry. The optional generalisation uses basic algebra, which its solution explains.  
**You will learn to:** distinguish four basic geometric objects, name them, interpret endpoint and arrow marks, and explain a complete list of segments.  
**You will need:** paper and a pencil; a ruler or straight edge is useful for drawing. You will not need to measure the diagrams.

**CAPS reference:** explicit definitions of segments, rays and straight lines appear in Grade 7. This dates that definitional treatment, rather than first informal experience of lines. See the [source note](../../reference/caps-cross-reference.md#lines-angle-relationships-and-triangle-criteria). The introduction grade of a point is not assigned here.

## Diagnostic — choose your route

1. Do $\overline{AB}$ and $\overline{BA}$ name the same object? Give a reason.
2. Do $\overrightarrow{AB}$ and $\overrightarrow{BA}$ name the same object, when A and B are distinct?
3. A problem gives $AB = 6\text{ cm}$. What does this measure, and does resizing its picture change that value?

**Answers:** (1) Yes: both specify the segment with endpoints A and B. (2) No: the endpoints differ. (3) It gives the distance between A and B; resizing the picture does not change the stated distance.

If you can explain all three answers, review the notation table in Section 3, attempt the reasoning task in Section 5, then try Exercises 9, 10 and 12 and the exit check. Otherwise read the chapter in full. The purpose is to establish precise language that later proofs can use.

## 1. A drawing represents an idea

A geometric diagram represents ideal objects. A dot marks a position, but its visible size is a feature of the drawing. Distinguishing the object from its representation prevents several common errors in geometric arguments.

### Point

> **Basic idea — point.** A point is an exact position. It has no length, width or thickness. We represent it with a small dot and usually name it with a capital letter, such as A.

A larger dot does not mean a larger mathematical point. Place its letter beside the dot so that you can still see the position clearly.

### Line

> **Basic idea — line.** A line is straight and continues without end in both directions. It has no thickness.

We cannot draw all of a line on a page. We draw part of it and put an arrowhead at each end of the drawing to show that the line continues. Those arrowheads are not endpoints.

**Starting rule:** through any two distinct points, there is exactly one straight line. Here **distinct** means that the points are at different positions. This is a rule we accept as a foundation of the geometry in this book.

Points and lines are *primitive objects*: starting objects described by the relationships and rules the geometry accepts. The descriptions here explain how to picture them. They are not definitions in terms of simpler geometric objects. F04 will develop the distinction between primitive objects, definitions and accepted foundations.

## 2. Segments stop; rays continue one way

### Endpoint

> **Definition — endpoint.** An endpoint is a point where a segment ends, or where a ray starts.

<a id="segment"></a>
### Line segment

> **Definition — line segment.** A line segment, or simply a segment, is the part of a line between two endpoints, including both endpoints.

In this lesson the endpoints are distinct. A segment can have a finite length, such as 4 centimetres. The edges of a ruler can help you draw segments, but a segment is a mathematical object with no thickness.

### Ray

> **Definition — ray.** A ray is the part of a line that starts at an endpoint and continues without end in one direction.

A ray contains its endpoint and all the points along its continuing direction. A point labelled farther along the ray is not a second endpoint.

![A line through A and B continues both ways; a segment from C to D stops at both dots; a ray starts at E and continues through F.](../../diagrams/foundations/01-line-segment-ray.svg)

*Figure 1. Arrowheads mean continuation. The dots A and B lie on the line; C and D are the segment's endpoints; E is the ray's endpoint and F lies along it. The drawing is schematic and has no measurement scale.*

| Object | Number of endpoints | How far it continues |
| --- | --- | --- |
| Line | 0 | Without end in both directions |
| Segment | 2 | Stops at both endpoints |
| Ray | 1 | Without end in one direction |

The orientation does not change the type of object. A segment may be drawn across the page, up the page or on a slant. Look for endpoints and continuation marks.

## 3. Reading the names

Letters identify points. A mark above the letters identifies the object. You can revisit these symbols in the **[notation guide](../../reference/notation.md#lines-segments-and-rays)**.

| Notation | Say it aloud | What it names |
| --- | --- | --- |
| $\overline{AB}$ | “segment A B” | The segment with endpoints A and B. |
| $\overleftrightarrow{AB}$ | “line A B” | The line through A and B, continuing both ways. |
| $\overrightarrow{AB}$ | “ray A B” | The ray starting at A and passing through B. |

For a segment, swapping the endpoint names changes nothing: $\overline{AB}$ and $\overline{BA}$ name the same segment. Likewise, the line through A and B is the line through B and A.

For a ray, **the first letter names the endpoint**. The rays $\overrightarrow{AB}$ and $\overrightarrow{BA}$ are different: the first starts at A and the second starts at B.

When we write $AB = 4\text{ cm}$, the unbarred $AB$ means the **length** of the segment. Say: “the length of A B equals four centimetres.” The equals sign says that the values agree, and cm means centimetres.

The segment is an object; 4 cm is its measurement. Some schoolbooks use AB for either the object or the length. In this book, the bar helps make the distinction clear when needed.

## 4. Worked examples

### Example 1 — read a diagram

**Question.** In Figure 1, which object has exactly one endpoint? Name the endpoint and another point on the object.

**Reasoning.** The [ray](#ray) has one endpoint. Its drawing stops at E and has an arrowhead beyond F, so it continues through F.

**Answer.** It is $\overrightarrow{EF}$. E is the endpoint; F is another point on the ray.

**Check.** F is marked with a dot, but the drawing continues beyond it. A dot alone does not make a point an endpoint.

### Example 2 — compare two names

**Question.** A and B are distinct. Do $\overline{AB}$ and $\overline{BA}$ name the same object? Do $\overrightarrow{AB}$ and $\overrightarrow{BA}$?

**Reasoning.** Both segment names choose exactly the part of the line between A and B, including those endpoints. The ray names choose different starting endpoints.

**Answer.** The segments are the same object. The rays are different objects.

**Check.** Read each ray's first letter aloud. If its endpoint changes from A to B, its name cannot describe the same ray.

### Example 3 — use a supplied length

**Question.** The question states that $PQ = 6\text{ cm}$. What is $QP$? May we instead use the length that the picture happens to have on a screen?

**Reasoning.** Going from P to Q or Q to P gives the same distance. The given numerical length describes the geometry; changing the screen size changes only the drawing.

**Answer.** $QP = 6\text{ cm}$. Use the stated length.

**Check.** The answer has a length unit. No ruler measurement of the screen is needed.

## 5. A first reasoning task — have we found them all?

![Three distinct points A, B and C with the three segments AB, AC and BC joining them.](../../diagrams/foundations/01-three-points.svg)

*Figure 2. Three points joined in pairs. The drawing has no measurement scale; the positions help us track the names.*

**Question.** How many different segments have both endpoints chosen from A, B and C? Use two different points for each segment. Explain why your list is complete.

First make your own list. Do not count a reversed name twice.

**Worked reasoning.** Start with A. Pair it with B and then with C, giving $\overline{AB}$ and $\overline{AC}$. There is only one pair left that does not use A: B with C, giving $\overline{BC}$. Every pair either uses A or does not use A, so we have covered every possibility. There are **three** different segments.

This is a small **[proof](../../reference/reasoning-and-proof.md#proofs)** by complete listing. The explanation matters: a list proves the count only if we know it includes all possibilities without repeats.

**A mistake to avoid.** Counting AB, BA, AC, CA, BC and CB as six segments counts each segment twice. Reversing its two endpoint names does not make a new segment.

## 6. Exercises

For drawing questions, label the points and make endpoints and continuation marks clear. For explanation questions, write at least one sentence giving a reason. [Full solutions](../../solutions/foundations/01-points-lines-segments-rays.md) are separate so you can try the questions first.

### Core distinctions

1. Name the object in each description: (a) an exact position; (b) straight and continuing without end both ways; (c) straight with two endpoints; (d) straight with one endpoint and continuation in one direction.
2. How many endpoints does each have: (a) a line; (b) a segment; (c) a ray?
3. In Figure 1, identify the object containing C and D. Are A and B endpoints of the line? Explain.
4. Draw (a) $\overline{JK}$; (b) $\overleftrightarrow{LM}$; (c) $\overrightarrow{NP}$. In part (c), which point is the endpoint?

### Use the notation

5. A and B are distinct. Which pairs name the same object? Give a reason for each: (a) $\overline{AB}$ and $\overline{BA}$; (b) $\overleftrightarrow{AB}$ and $\overleftrightarrow{BA}$; (c) $\overrightarrow{AB}$ and $\overrightarrow{BA}$.
6. A problem states that $UV = 8\text{ cm}$. Write $VU$ with its unit. Does $UV$ here name the line or give a segment's length?
7. Draw a ray that starts at S and passes through T. Write its name. Explain why T is not its endpoint.

### Explain and investigate

8. Assess this claim: “A slanting segment becomes a ray because it points upwards.” Explain the error.
9. Assess this claim: “Every dot drawn on a straight object must be an endpoint.” Use Figure 1 to give a counterexample and explain it. A **[counterexample](../../reference/reasoning-and-proof.md#counterexamples)** is a case that makes an “every” claim fail.
10. Choose three distinct points X, Y and Z. List all segments with two different endpoints chosen from them. Explain why you have counted each segment once.
11. A photograph makes a segment look twice as long on one screen as on another. Its stated length is 5 cm. What length should you use in the problem, and why?
12. **Optional challenge.** Choose four distinct points A, B, C and D. List all segments with two different endpoints chosen from them. Explain why your list is complete. If some points lie on the same line, does that change the number of segments identified by different endpoint pairs? **Generalisation:** if you are comfortable with basic algebra, let $n$ be the number of distinct points, with $n$ at least 2. Explain why the number of segments is $n(n-1)/2$.

## 7. Recap

- A point gives a position. A line continues both ways.
- A segment has two endpoints. A ray has one endpoint and continues one way.
- The first letter of a ray's name gives its endpoint.
- A segment and its length are different kinds of things.
- A complete list needs a reason that nothing was missed or repeated.

## 8. Exit check — try without notes

E1. Name a straight object with no endpoints.  
E2. In $\overrightarrow{GH}$, which point is the endpoint?  
E3. Do $\overline{GH}$ and $\overline{HG}$ name two different segments? Explain.  
E4. How many segments can you make by choosing two different endpoints from three distinct points? Explain how you avoid repeats.

Check your answers in the [exit-check solutions](../../solutions/foundations/01-points-lines-segments-rays.md#exit-check). If E1 or E2 is difficult, reread Sections 1–3. If E3 or E4 is difficult, retry Example 2 and the complete-list argument in Section 5.

[Next: angles and directions](02-angles-and-directions.md). The next chapter uses points as vertices and rays as angle arms. You can also read [Reasoning and proof: the first steps](../../reference/reasoning-and-proof.md).
