# Notes

Last updated: 2026-12-30.

## First session through all five levels

Method Marks went through levels 3 to 5 between 2026-12-27 and 2026-12-30, and closed with "clarify first". What got in the way, and what changed:

1. The prototype locked the scroll and `flow.html` inherited it. It no longer loads `layout.css`.
2. The server stopped after three hours and the author had to ask for it. Now it is three days, the skill starts it again on resume, and says what to do if a page does not load.
3. `flow.html` had room for one diagram. Now there is one section per flow.
4. Nothing asked for the main button to stay in view on long pages. It is part of the first UX rule, with an `actions` bar.
5. Level 4 asked for each case with no proposal, one per message. Now each case comes with a proposed answer, and a flow is answered in one message. Level 5 proposes its answers too. It was much faster that way.
6. When only the data changed between states, the screen needed empty blocks. Now there are `data-states` and `data-in`.
7. Features that came up in level 5 had no moment to get a version. Now no level from 3 on closes without one.

None of the seven has been through a full session yet.

## How levels 3 to 5 got into the skill

Features and variants, edge cases, and connections went into `SKILL.md` on 2026-12-23, from the closed catalog. They were on hold for part of that day, until a second idea asked for them; the author chose to finish them. An agent with clean context and a made-up user took an idea through all five the same day. They got to the end, and what failed is fixed: states with no normal one, an agent in the main flow with no definition, labels that broke the diagram.

## Done

- `intent.md` amended: market check by default, flow diagram before the first screen, Basecoat UI as the component library, Mermaid for the diagram, an idea-only depth, output in the user's language.
- `categories.md`: all five levels closed with the author. Idea, main flow, features and variants, edge cases, connections. Level 3 gained a block to define an agent; the agent is simulated in the prototype.
- Library research (2026-11-29): Basecoat UI 1.3.0, copied next to the prototype (CSS 295 KB, JS 56 KB). Runner-up: daisyUI on Tailwind. Mermaid loaded from the network with the classic script, since the ESM build does not render from `file://`.

## Pending

1. Done 2026-12-22: `spec.md` approved. Follow its plan, starting with the Basecoat check.
2. Done 2026-12-23. Build the skill: `SKILL.md`, output templates, the reload script.
3. Done 2026-12-22: Basecoat check (step 1 of the plan). Basecoat stays, with a cheat sheet. From memory, Claude writes the pre-1.0 variant classes and Tailwind utilities that the standalone CSS does not include. `skill/basecoat.md` and `layout.css` cover both. Sample in `~/Documents/GitHub/protos/basecoat-check/`. `serve.py` (step 2) and `flow.html` done the same day. `flow.html` pins Mermaid 13.0.0 with an integrity hash; that version also puts the `mermaid` class on the SVG, so its styles target `pre.mermaid`. Templates (step 3) approved. `SKILL.md` (step 4) covers levels 1, 2 and the close, linked as `/proto-kit`. Two dry runs by agents with clean context and a made-up user (idea only, and main flow) got to the end; what failed is fixed in `SKILL.md`: listed cases that got lost, preferences not saved, buttons that opened the wrong item, a close that assumed a prototype. The fixes have not been run again. Five UX rules added to `basecoat.md` (main action, few choices, feedback, waits, focus), with `main-action` and `data-done` in the shell; not yet used in a full session. Levels 3 to 5 (step 5) went in on 2026-12-23.
4. Done 2026-12-23 for levels 1 and 2, with a real idea. Fixed after it: the server no longer dies halfway through a session, one question per message in the walkthrough, "what should it NOT have?" asked on its own, a shell for tablet and phone, a warning about class names that Basecoat already uses, and the kit says how to change the diagram. The fixed kit has not been run in a full session yet. The original item: end-to-end test with a real idea, in a folder outside this repo (`~/Documents/GitHub/protos/<idea>/`, one local git repo per idea).
5. Done 2026-12-23. README, with the line that says this is the step before spec-kit and credits `assess`.
6. Done 2026-12-23. Public repository at https://github.com/masalopezjorge/proto-kit.
7. Done 2026-12-23. The kit looks at the closest competitor's key screen before building. In the first test the marking screen was built without the student's written answer, and the author remembered that a competitor shows it. Not run in a session yet.

## Out of the MVP

- Sharing the prototype with other people (publishing it somewhere).
- The question panel inside the prototype (level 2 of live change).
