# Intent: proto-kit

Date: 2026-11-07. Status: approved. Amended 2026-11-30 (market check, flow diagram, design library).

## Problem

Validating a new product idea means seeing it and clicking through it early. Current tools don't cover that.

spec-kit and the method in the "AI-native SDLC playbook" article take an idea to production through written documents approved step by step. Neither helps you explore fast, and neither shows you anything visual. spec-kit asks few questions on purpose and fills the rest with assumptions.

BMAD, Superpowers and GSD ask guided questions before coding, but they ask them about text. Claude Design builds prototypes, and edge cases only show up if you remember to ask for them.

When this was written, none of them asked you about the prototype while you used it. (December 2026: Superpowers now shows mockups when a question is visual. The README has the current comparison.) So the doubts about what each screen should do come up late, once there is production code.

## Proposed outcome

A kit that asks its questions on the prototype itself.

1. At the start it asks the minimum. What problem the product solves, who has it, how they solve it today, what goes in and what comes out, what you will be able to do with it, what it will not do, and what you would need to see to say it works.
2. It runs a quick market check. It asks whether you know a competitor and proposes some if you don't. It answers in one sourced sentence per point: competitors, how you differ, why this has not been done before, whether the person can pay for it and use it, and what switching costs them. It is a warning, never a gate. You decide whether to go on.
3. It draws the main flow as a diagram of boxes and arrows, with its branches. You approve it or correct it.
4. In one or two minutes it generates a static HTML prototype with fake data.
5. It walks you through it step by step, and at each step it asks "what did you expect here?".
6. You say OK, or you say what you want instead. Claude changes the HTML and the browser reloads on its own.
7. You choose the depth, by level or by number of rounds. The order is idea, main flow, features and variants, edge cases and connections. The shortest stop is the idea and the market check alone, with no prototype, for sorting through many ideas quickly.
8. It closes with six criteria adapted from spec-kit's `assess` extension, using what came up in the walkthrough as evidence.

The kit is a single Claude Code skill, started with `/proto-kit`. Its folder holds the output templates, the question catalog and the reload script. In the MVP you answer in the Claude Code terminal. The next planned version puts the questions in a panel inside the prototype.

The kit leaves a folder with `idea.md`, `flows.md`, `spec.md`, `decisions.md`, `for-the-team.md` and `prototype/`. The market check goes in `idea.md`. If the product has an agent, it adds `agent.md`. If you ask for a longer competitor study, it adds `competitors.md`. `spec.md` follows the spec-kit format, with each criterion pointing to its flow step, so a technical team can continue with spec-kit.

It works if a real product idea goes through the kit end to end, and the per-step questions surface cases that were not in the initial idea.

## Affected users and systems

- Users. The author first, who tests it alone before showing it. Then anyone who wants to validate a new product idea before building it.
- Systems. Claude Code, where the kit runs, with web search for the market check. A local auto-reload server while the prototype is being built. spec-kit as the destination of `spec.md`, with no direct dependency.

## Constraints

- New products and throwaway prototypes only. It does not cover features of existing products and does not reach production.
- Its own tool, not a spec-kit extension. It borrows ideas and templates from spec-kit, BMAD, Kiro and the article. `assess` is not installed. Its questions and criteria are borrowed and credited.
- The output is static HTML that opens with a double click, with no backend and no database. The local server only exists while building.
- No Claude Design. No design system of its own. The prototype is built on an existing component library, Basecoat UI, copied next to it so it works offline. The user can set their preferences: brand color, a reference product, the style they want.
- The flow diagram is drawn with Mermaid, loaded from the network. It is only needed while building.
- The kit asks and writes its output in the language the user speaks to it. This repo is in English.
- If the product has an agent, the prototype simulates it.
- Each product's output goes in that product's own folder, never inside this repo.
- MVP first, no over-engineering. Each step (intent, spec, plan) is approved before moving on.

## Open questions

1. Categories and questions for each level. Closed on 2026-12-22: the five levels are in `categories.md`, defined by the author.
