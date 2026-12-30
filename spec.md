# Spec: proto-kit

Date: 2026-12-22. Status: approved. Amended 2026-12-23 after the first real test (one question per message, server, tablet and phone). Amended again the same day: requirement 14, levels 3 to 5 in `SKILL.md`, and a flow diagram with colors and a legend. Amended 2026-12-30 after the first idea through all five levels: requirements 4, 6, 8, 9, 10 and 15. Builds on `intent.md` and `categories.md`.

## What the user does

1. Types `/proto-kit` in Claude Code, with an idea in mind. The kit asks for a short name and the depth: idea only, up to a level (main flow, features, edge cases, connections), or a number of rounds.
2. Answers the level questions in the terminal, in their own language. The kit asks them in the order of `categories.md`.
3. Opens the prototype once, in the browser. From then on the browser reloads on its own after every change.
4. At the end, gets the folder with the files below, and the verdict: go on, clarify first, or drop.

## Requirements

1. When the kit starts, it creates the idea folder in the place the user names (default: `~/Documents/GitHub/protos/<name>/`), runs `git init` there, and writes nothing inside the kit's own folder.
2. When a level closes, the kit commits the folder with the level's name. The history of the idea is the git log.
3. When the user stops halfway and later runs `/proto-kit` in the same folder, the kit reads the files, says which level it reached, and continues from there.
4. The kit follows `categories.md` level by level and does not skip a question the catalog marks as fixed. Limits and brakes (five edge cases per flow, the warning at three features) are as the catalog says. In levels 4 and 5 each question comes with a proposed answer, written down only after an OK.
5. The market check uses web search. Each point is one sentence with a link. Anything without a source is marked as an assumption.
6. Before the first screen, the kit draws the main flow in Mermaid and waits for OK. Each feature gets its own diagram. Connections (level 5) are added as boxes linked to their step, in every diagram that needs them.
7. The prototype is static HTML that works with a double click: `prototype/index.html`, one section per screen, navigation by hash (`#upload`, `#result`), Basecoat UI copied into `prototype/vendor/`, fake data inline. No build step, no framework.
8. Screens with accepted edge cases carry a state switcher (normal, empty, loading, error, limit), with one block per state, or marks on the data that changes. A simulated agent answers from a list of answers written in advance.
9. `prototype/flow.html` shows the diagrams, one section per flow, and does not use the styles of the prototype. It is the only page that needs the network, for Mermaid.
10. While building, `serve.py` (Python standard library, no installs) serves `prototype/` on localhost and reloads the open page when a file changes. It runs as its own process and stops after three days with no page open. Each folder has one server: starting it again gives the one already running. The reload code is added by the server, so the delivered HTML stays clean.
11. In the walkthrough, the kit names the screen to look at, says why it exists in one line, and asks "what did you expect here?" and then, in another message, the one question for that type of step. An OK becomes an EARS line in `spec.md`. A change is applied to the HTML before the next screen.
12. Answers that belong to "for the team" or "for later" are written down at once and the walkthrough moves on.
13. The close rates the six criteria with evidence from the walkthrough. Without at least sufficient evidence, the verdict is never "go on".
14. Before building the screens, the kit looks at how the closest competitor solves the key screen, from public pages only, and asks what to keep and what to do differently. If it cannot see the screen, it says so.
15. From level 3 on, a level closes only when every feature on the list has a version. Late ones get a proposal, and the user decides.

## What it writes

| File | Content | From level |
|---|---|---|
| `idea.md` | The seven answers, the market check, the six criteria and the verdict | 1 |
| `flows.md` | A Mermaid diagram and the steps of each flow | 1 |
| `spec.md` | spec-kit format: user stories by priority, EARS requirements, each pointing to its flow step | 2 |
| `decisions.md` | Each change asked for in the walkthrough: what was there, what the user wanted, why | 2 |
| `for-the-team.md` | The flow in three sentences, technical limits, features by version, QA checks, the connections table | 2 |
| `agent.md` | The three definition questions, the written answers, the agent cases | 3, if there is an agent |
| `competitors.md` | The longer study, only if asked for | 1, optional |
| `prototype/` | `index.html`, `flow.html`, `vendor/` | 1 (diagram), 2 (screens) |

## Skill layout

```
skill/
  SKILL.md          the run: start, levels, walkthrough, close, resume
  categories.md     the question catalog
  templates/        one file per output above
  basecoat.md       cheat sheet: real variants and markup, read before writing a screen
  prototype/        index.html shell, layout.css, app.js (screens and states), flow.html, vendor/ (Basecoat 1.3.0)
  serve.py          the reload server
```

Installed with a link: `ln -s <repo>/skill ~/.claude/skills/proto-kit`. `intent.md`, `spec.md` and the README stay at the root.

## Out of scope

Publishing the prototype, the question panel inside the prototype, a real agent, a backend, features of existing products.

## Plan

Each step ends with something the author can check.

1. **Basecoat check.** Build the prototype shell and two real screens of a sample idea by hand from Claude. Check: the class names are right and it opens with a double click. If not, add a cheat sheet to the skill, or switch to daisyUI.
2. **Reload server.** `serve.py`. Check: edit a screen and the browser reloads with no click.
3. **Templates.** The eight outputs above, empty, in English. The kit writes them in the user's language.
4. **SKILL.md.** The run, levels 1 and 2 first. Check: a dry run of the idea level and the market check, with no prototype.
5. **Levels 3 to 5** in SKILL.md: features, state switcher, agent, connection boxes.
6. **End-to-end test** with the maths tutor idea, in `~/Documents/GitHub/protos/maths-tutor/`, all five levels. Note which questions surfaced something new and which ones added nothing. Fix the catalog with that.
7. **README**: the step before spec-kit, credit to `assess`, install line.
8. **Remote and push**, only when the author says so.
