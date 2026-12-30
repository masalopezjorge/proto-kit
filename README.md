# proto-kit

Having ideas is easy now. Knowing which one makes sense, and saying clearly what it is, is the hard part.

proto-kit is a Claude Code skill that takes any product idea to a clickable prototype, through a product lens. It asks the questions a product person would ask, looks at who already does it, draws the flow, builds the screens, and then asks you about each screen while you look at it.

> The process is the product, and the product is the process of creating things.

## What it is for

- **Define the idea.** Turn a brainstorm into a clear, short definition: what problem, for whom, what goes in, what comes out, and what it will not do.
- **Prototype it through a product lens.** The main flow first, then features, edge cases and connections, only as deep as you need.
- **Know if it makes sense.** Existing competitors, how you would do it better, and a verdict based on what came up in the session.

It is a guide and a judge. It tells you once when something does not add up, and then it respects your decision.

## How a session goes

1. **The idea.** Seven short questions.
2. **The market.** Who already does this, how you differ, why now, who pays, what it costs to switch. Each claim has a link, or is marked as an assumption.
3. **The flow.** A diagram, with a color for who acts at each step. You say OK, or what you want instead.
4. **The key screen.** How the closest competitor solves the screen that matters most. You say what to keep and what to do differently.
5. **The prototype.** Static HTML with made-up data, for a computer, a tablet or a phone. The browser reloads on its own after each change.
6. **The walkthrough.** One screen at a time: *what did you expect here?* An OK becomes a line in the spec. A change is made before you go on, and is noted with your words.
7. **The verdict.** Six criteria: go on, clarify first, or drop. Without enough evidence, it never says "go on".

The technical side stays out of the way. File sizes, accounts, latency and data sources go to a separate list for the team, so you can keep thinking about the product.

## An example: Method Marks

Something I wish I had had as a student: doing every maths past paper by hand on a tablet, with a tutor that gives hints and marks each line like an examiner. This is its flow, drawn with the kit:

```mermaid
flowchart TD
  s1("1. Picks a past paper"):::person --> s2["2. Opens the paper and starts the clock"]:::product
  s2 --> s3("3. Reads the question, its marks and the suggested time"):::person
  s3 --> s4("4. Writes the solution by hand"):::person
  s4 --> s5{"5. Stuck?"}:::decision
  s5 -->|Yes| s6["6. The tutor gives a hint"]:::product
  s6 --> s4
  s5 -->|No| s7("7. Finishes the question and the clock stops"):::person
  s7 --> s8["8. Reads the handwriting, sketches and crossings-out included"]:::product
  s8 --> s9{"9. Any doubt?"}:::decision
  s9 -->|Yes| s10("10. Clears up the doubt or corrects the reading"):::person
  s10 --> s11
  s9 -->|No| s11["11. Marks it: where each mark goes, why, and the syllabus topic"]:::product
  s11 -->|Spots a misreading| s10
  s11 --> s12{"12. Full marks?"}:::decision
  s12 -->|No| s13("13. Works out the lost marks with the tutor"):::person
  s13 --> s14{"14. More questions?"}:::decision
  s12 -->|Yes| s14
  s14 -->|"Yes, and the clock goes on"| s3
  s14 -->|No| s15(["15. Sees the summary: score, grade, what to improve"]):::result
  classDef person fill:#DCEBFF,stroke:#2563EB,color:#172554
  classDef product fill:#EDE4FF,stroke:#7C3AED,color:#2E1065
  classDef decision fill:#FFF0C2,stroke:#D97706,color:#451A03
  classDef result fill:#D6F5E3,stroke:#15803D,color:#052E16
  classDef connection fill:#F4F4F5,stroke:#71717A,color:#3F3F46,stroke-dasharray:5 4
```

Blue is what the student does, purple what the app and its tutor do, yellow a decision, and green the result.

## Five levels of depth

Each one can be the last.

| Level | What it settles |
|---|---|
| 1. Idea | The definition, the market check and the flow diagram. For a quick look at many ideas, stop before the diagram |
| 2. Main flow | The screens of the one path that matters, walked through one by one |
| 3. Features and variants | What else goes in, by value and effort: MVP, V2 or V3 |
| 4. Edge cases | What happens with no data, bad input, a limit, or when someone leaves the path |
| 5. Connections | Everything a working-looking screen hides: services, data, permissions |

If the product has an agent, the kit defines it, simulates it in the prototype and shows what happens when it fails.

## Next to other tools

They are good, and several work well before or after this one. As of December 2026:

| Tool | What it is great at | What proto-kit does differently |
|---|---|---|
| [spec-kit](https://github.com/github/spec-kit) | Taking a specification to working code. Its `assess` extension also judges ideas, in documents | Asks you about the screens. It leaves a spec in a format spec-kit can pick up from |
| [BMAD Method](https://github.com/bmad-code-org/BMAD-METHOD) | A full agile team of agents, from planning to verified code | One skill and one conversation. It stops at the prototype |
| [Superpowers](https://github.com/obra/superpowers) | Finding out what you want before building, with mockups when a question is visual | The prototype is the interview, screen by screen, next to a market check and a verdict |
| [Kiro](https://kiro.dev/docs/specs/) | Requirements, design and tasks for a feature, tied to your code | Starts earlier: does the product make sense, and what is it exactly? |
| [Claude Design](https://claude.com/design) | Polished prototypes from a description | Brings the product questions, the market and the edge cases. The looks are simpler |

## Install

You need [Claude Code](https://claude.com/claude-code), git and Python 3, on macOS or Linux. There is nothing else to install.

```
git clone https://github.com/masalopezjorge/proto-kit.git
mkdir -p ~/.claude/skills
ln -sfn "$(pwd)/proto-kit/skill" ~/.claude/skills/proto-kit
```

Then, in Claude Code:

```
/proto-kit an app to practise maths past papers
```

It speaks your language, and writes the files in it too.

### With Codex

I built and used it in Claude Code. The skill is plain Markdown in the open [Agent Skills](https://agentskills.io) format, which [Codex and the ChatGPT desktop app also read](https://learn.chatgpt.com/docs/build-skills). To try it there, link the same folder to `~/.agents/skills/proto-kit` and start it with `$proto-kit` in Codex or `@proto-kit` in the app. I have not tested it yet, so tell me how it goes.

## What you get

A folder for each idea, with its own git history:

| File | What is in it |
|---|---|
| `idea.md` | Your answers, the market check and the verdict |
| `flows.md` | A diagram for each flow, and its steps |
| `spec.md` | The requirements, in spec-kit format, each one tied to a step |
| `decisions.md` | What you changed in the walkthrough, and why |
| `for-the-team.md` | Technical limits, connections, and features by version |
| `agent.md` | What the agent is for, its answers and how it fails, if there is one |
| `prototype/` | The screens. Open `index.html` with a double click |

## What is in this repository

| Path | What it is |
|---|---|
| [`skill/SKILL.md`](skill/SKILL.md) | How the kit runs a session |
| [`skill/categories.md`](skill/categories.md) | The question catalog, level by level. The heart of the kit |
| [`skill/basecoat.md`](skill/basecoat.md) | How to write the screens, with five UX rules |
| [`skill/templates/`](skill/templates) | One template per file it writes |
| [`skill/prototype/`](skill/prototype) | The empty prototype and the flow diagram |
| [`skill/serve.py`](skill/serve.py) | The small server that reloads the browser |
| [`intent.md`](intent.md), [`spec.md`](spec.md), [`NOTES.md`](NOTES.md) | Why it exists, what it does, and where it stands |

## Status

All five levels have been used with a real idea, Method Marks, over several sessions. It ended in "clarify first": its ten connections are simulated, using the papers needs permission from the exam board, and nobody has yet checked how well an AI marks real handwriting.

Those sessions showed seven things to fix in the kit. The fixes to the pages and the server are tested. The changes to how it asks its questions have not been used in a session yet. The skill has not been tested in Codex. Feedback is welcome.

It is for new products and throwaway prototypes. It does not add features to an existing product, and the prototype is not code to build on.

## Credits

I built it with Claude Code. The question catalog comes from my own work in product, looking for the middle ground between product and technology.

- The six criteria of the verdict are adapted from spec-kit's `assess` extension. The format of the spec is spec-kit's.
- The "when X happens, the system does Y" lines are EARS, the format Kiro uses.
- The screens use [Basecoat UI](https://basecoatui.com), included under its [MIT license](skill/prototype/vendor/basecoat-LICENSE.md). Their icons are [Lucide](skill/prototype/vendor/lucide-LICENSE.txt). The diagram uses [Mermaid](https://mermaid.js.org).

## License

[MIT](LICENSE).
