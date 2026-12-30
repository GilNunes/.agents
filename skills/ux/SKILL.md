---
name: ux
description: "Build, animate, or review a web page, an HTML or CSS component, or an SVG. Picks the guides that fit for looks, motion, SVG drawing, and usability. Not for documentation that a tool such as Sphinx turns into HTML. Use for /ux."
argument-hint: "<what to build, animate, or review>"
---

# UX

For work that ends in HTML, CSS, or SVG. The guides are in this folder. Read the one that the request needs, and another one only when the work gets to it.

| The request is about | Guide |
| --- | --- |
| Colours of any page, deck, explorer, chart, or diagram | [palette](brand/palette.md) |
| Looks: corners, shadows, alignment, icons | [better-ui](better-ui/guide.md) |
| A menu, dialog, button, or list that opens, closes, or changes | [better-motion](better-motion/guide.md) |
| An SVG that draws itself, changes its shape, or moves along a path | [svg-animation](web-animation/svg-animation.md) |
| Hover, toggle, toast, or drawer in plain CSS | [micro-interaction](web-animation/micro-interaction.md) |
| Loading states, gestures, and feedback in React | [interaction-design](interaction-design/guide.md) |
| Timelines, scroll effects, or split text with GSAP | [gsap-web](web-animation/gsap-web.md) |
| The change from one page or route to the next | [page-transition](web-animation/page-transition.md) |
| Frosted or liquid glass | [glassmorphism](web-animation/glassmorphism.md) |
| An animation exported from After Effects | [lottie-animation](web-animation/lottie-animation.md) |
| Motion made of text characters, in a page or a terminal | [ascii-animation](web-animation/ascii-animation.md) |
| An animation that stutters | [60fps-animation](web-animation/60fps-animation.md) |
| Reduced motion, or a finding from an accessibility audit | [accessible-animation](web-animation/accessible-animation.md) |
| Whether people find, understand, and can use something | [usability-foundations](usability-foundations/guide.md) |

- **Colours come from the company [palette](brand/palette.md)**, including presentations and their diagrams, unless the project ships its own design tokens. Follow its contrast table: navy text on Tier 01 fills except blue.
- **A whole new page** needs three things, in this order: better-ui while you build it, better-motion or an animation guide for what should move, and the [checklists](usability-foundations/references/checklists.md) before you call it done.
- **A review changes nothing.** better-ui, better-motion, and usability-foundations each say how to report.
- **Use what the project has.** Without a framework or a design to follow, write one HTML file with plain CSS and SVG, and take a library only when CSS can't do the job.
- **Every animation respects `prefers-reduced-motion`.**
- **Where two guides give different values**, such as a duration, an easing, or a bounce, better-motion wins.
- **Look at the result in a browser**, and at an animation at its start, in its middle, and at its end. The animation guides say how to freeze a frame. If you can't open a browser, say so.
