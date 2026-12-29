---
name: ux-web-animation
description: "Animate SVG, HTML, and CSS: draw a line, morph a shape, move along a path, scroll effects, hover and press feedback, page transitions, frosted glass, Lottie, ASCII, 60 fps, and reduced motion. Use for /ux-web-animation."
argument-hint: "<what to animate, and in which file>"
disable-model-invocation: true
---

# Web animation

Nine guides. Read the one that fits the task, and a second one only when the task needs it.

| Task | Guide |
| --- | --- |
| Draw a line, morph a shape, move something along a path, animate an icon, a gradient, or a filter in SVG | [svg-animation.md](references/svg-animation.md) |
| Hover, press, toggle, toast, drawer, or list | [micro-interaction.md](references/micro-interaction.md) |
| Timelines, scroll effects, or split text with GSAP | [gsap-web.md](references/gsap-web.md) |
| The change from one page or route to the next | [page-transition.md](references/page-transition.md) |
| Frosted or liquid glass | [glassmorphism.md](references/glassmorphism.md) |
| An animation exported from After Effects | [lottie-animation.md](references/lottie-animation.md) |
| Motion made of text characters, in a page or a terminal | [ascii-animation.md](references/ascii-animation.md) |
| An animation that stutters | [60fps-animation.md](references/60fps-animation.md) |
| Reduced motion, or a finding from an accessibility audit | [accessible-animation.md](references/accessible-animation.md) |

- **Start with plain CSS and SVG.** Take a library when the project already has it, or when CSS can't do the job.
- **Every animation respects `prefers-reduced-motion`.**
- **Where a value differs from the one in `~/.agents/skills/ux-better-motion/SKILL.md`**, such as a duration, an easing, or a bounce, take the one there.
- **Look at the result in a browser**, at the start, in the middle, and at the end. Each guide says how to freeze a frame.
