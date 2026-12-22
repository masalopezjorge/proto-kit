# Notes

Last updated: 2026-12-22.

## Done

- `intent.md` amended: market check by default, flow diagram before the first screen, Basecoat UI as the component library, Mermaid for the diagram, an idea-only depth, output in the user's language.
- `categories.md`: all five levels closed with the author. Idea, main flow, features and variants, edge cases, connections. Level 3 gained a block to define an agent; the agent is simulated in the prototype.
- Library research (2026-11-29): Basecoat UI 1.3.0, copied next to the prototype (CSS 295 KB, JS 56 KB). Runner-up: daisyUI on Tailwind. Mermaid loaded from the network with the classic script, since the ESM build does not render from `file://`.

## Pending

1. Done 2026-12-22: `spec.md` approved. Follow its plan, starting with the Basecoat check.
2. Build the skill: `SKILL.md`, output templates, the reload script.
3. Done 2026-12-22: Basecoat check (step 1 of the plan). Basecoat stays, with a cheat sheet. From memory, Claude writes the pre-1.0 variant classes and Tailwind utilities that the standalone CSS does not include. `skill/basecoat.md` and `layout.css` cover both. Sample in `~/Documents/GitHub/protos/basecoat-check/`. `serve.py` (step 2) and `flow.html` done the same day. `flow.html` pins Mermaid 13.0.0 with an integrity hash; that version also puts the `mermaid` class on the SVG, so its styles target `pre.mermaid`. Templates (step 3) written, waiting for the author's review on the filled example in the same folder. `spec.md` headings stay in English for spec-kit. Next: `SKILL.md` (step 4); it must keep the diagram in `flows.md` and `flow.html` in step.
4. End-to-end test with a real idea, in a folder outside this repo (`~/Documents/GitHub/protos/<idea>/`, one local git repo per idea).
5. README, with the line that says this is the step before spec-kit and credits `assess`.
6. No remote yet. Create it and push only when the author says so.

## Out of the MVP

- Sharing the prototype with other people (publishing it somewhere).
- The question panel inside the prototype (level 2 of live change).
